#!/usr/bin/env python3
"""Native zone smoke test in an isolated Firefox 162 profile.
Usage: python3 verify-native-zone.py FIREFOX GECKODRIVER NATIVE_ZONE_MJS
Uses temporary USER_SHEET registration, not startup profile installation.
"""
import json, os, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, urllib.error, zipfile
def req(port,method,path,body=None):
    q=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=None if body is None else json.dumps(body).encode(),method=method,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(q,timeout=15) as r:return json.load(r)["value"]
    except urllib.error.HTTPError as err:raise RuntimeError(err.read().decode()[:1400]) from err
def main(firefox,driver,adapter):
    adapter=str(pathlib.Path(adapter).resolve())
    items=json.loads(subprocess.check_output(["node","--input-type=module","-e",r"""
import {pathToFileURL} from 'node:url';const {nativeZoneCSS,nativeZoneManifest}=await import(pathToFileURL(process.argv[1]));
const out=[];for(const world of ['Index','Switchboard','Register'])for(const topology of ['opposing','reverse','classic'])for(const mode of ['light','dark'])out.push({world,topology,mode,css:nativeZoneCSS({world,topology,mode}),manifest:nativeZoneManifest(world)});console.log(JSON.stringify(out));
""",adapter],text=True))
    with tempfile.TemporaryDirectory(prefix="native-zone-") as tmp:
        root=pathlib.Path(tmp)
        with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
        with (root/"driver.log").open("w") as log:proc=subprocess.Popen([driver,"--port",str(port),"--allow-system-access"],stdout=log,stderr=log,env={**os.environ,"MOZ_REMOTE_ALLOW_SYSTEM_ACCESS":"1"})
        result={"cases":[],"stress":{},"errors":[]};sid=None
        try:
            for _ in range(60):
                if proc.poll() is not None:raise RuntimeError("Driver stopped")
                try:req(port,"GET","/status");break
                except Exception:time.sleep(.1)
            ses=req(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":["-headless"],"prefs":{"browser.startup.page":0,"browser.tabs.warnOnClose":False}}}}})
            sid=ses["sessionId"];result["version"]=ses["capabilities"].get("browserVersion")
            def call(m,p,b=None):return req(port,m,"/session/"+sid+p,b)
            def js(code,args=[]):return call("POST","/execute/sync",{"script":code,"args":args})
            def context(v):return call("POST","/moz/context",{"context":v})
            call("POST","/window/rect",{"width":1280,"height":900});context("chrome")
            js("""const p=Services.scriptSecurityManager.getSystemPrincipal();for(let i=0;i<2;i++)gBrowser.addTab('about:blank',{triggeringPrincipal:p});gBrowser.selectedTab=gBrowser.tabs[1];""")
            sheet=r"""
const s=Components.classes['@mozilla.org/content/style-sheet-service;1'].getService(Components.interfaces.nsIStyleSheetService);
const io=Components.classes['@mozilla.org/network/io-service;1'].getService(Components.interfaces.nsIIOService);
const uri=io.newURI('data:text/css;charset=utf-8,'+encodeURIComponent(arguments[0]));
if(arguments[1])s.loadAndRegisterSheet(uri,s.USER_SHEET);else if(s.sheetRegistered(uri,s.USER_SHEET))s.unregisterSheet(uri,s.USER_SHEET);
"""
            measure=r"""
const box=e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]};
const inspect=t=>{const b=t.querySelector('.tab-background'),c=t.querySelector('.tab-content'),s=getComputedStyle(b),r=t.querySelector('.tab-close-button');return {selected:t.hasAttribute('visuallyselected'),pinned:t.pinned,grouped:!!t.closest('tab-group'),target:box(t),content:box(c),background:box(b),margin:s.marginBlock,radius:[s.borderTopLeftRadius,s.borderBottomLeftRadius],fill:s.backgroundColor,ink:getComputedStyle(c).color,close:box(r),outline:s.outlineStyle}};
const toolbar=document.getElementById('TabsToolbar'),nav=document.getElementById('nav-bar'),tabs=document.getElementById('tabbrowser-tabs');
return {zone:box(toolbar),nav:box(nav),navFill:getComputedStyle(nav).backgroundColor,zoneImage:getComputedStyle(toolbar).backgroundImage,orient:tabs.getAttribute('orient'),overflow:document.getElementById('tabbrowser-arrowscrollbox').hasAttribute('overflowing'),tabs:[...gBrowser.tabs].map(inspect)};
"""
            def check(b,a,topology):
                flags=[]
                for x,y in zip(b["tabs"],a["tabs"]):
                    anchor=("lower" if y["selected"] else "upper") if topology=="opposing" else ("upper" if y["selected"] else "lower") if topology=="reverse" else ("lower" if y["selected"] else "none")
                    flags.append({"targetUnchanged":x["target"]==y["target"],"contentUnchanged":x["content"]==y["content"],"closeUnchanged":x["close"]==y["close"],"backgroundHeightUnchanged":x["background"][3]==y["background"][3],"anchor": (abs(y["background"][1]-a["zone"][1])<=1 if anchor=="upper" else abs(y["background"][1]+y["background"][3]-a["nav"][1])<=1 if anchor=="lower" else x["background"]==y["background"])})
                return flags
            for item in items:
                # Install the companion native palette once per world, then test static mode-specific CSS.
                if item["topology"]=="opposing" and item["mode"]=="light":
                    manifest=item["manifest"];manifest["browser_specific_settings"]={"gecko":{"id":"zone-"+item["world"].lower()+"@example.invalid"}}
                    xpi=root/(item["world"]+".xpi")
                    with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
                    context("content");call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True});context("chrome")
                js("Services.prefs.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[int(item["mode"]=="dark")]);time.sleep(.1)
                b=js(measure);js(sheet,[item["css"],True])
                try:
                    a=js(measure);flags=check(b,a,item["topology"])
                    result["cases"].append({k:item[k] for k in ["world","topology","mode"]}|{"checks":flags,"native":a})
                    if item["world"]=="Index" and item["topology"]=="opposing" and item["mode"]=="light":
                        # Read actual chrome pixels, not computed values alone. Sample away from labels and edges.
                        result["pixels"]=js(r"""
const c=document.createElementNS('http://www.w3.org/1999/xhtml','canvas');c.width=innerWidth;c.height=85;const ctx=c.getContext('2d');ctx.drawWindow(window,0,0,c.width,c.height,'white');const pixel=(x,y)=>Array.from(ctx.getImageData(Math.floor(x),Math.floor(y),1,1).data);
return {tabs:[...gBrowser.tabs].map(t=>{const b=t.querySelector('.tab-background').getBoundingClientRect();const x=b.x+b.width*.75,y=t.hasAttribute('visuallyselected')?b.bottom-2:b.top+2;return {selected:t.hasAttribute('visuallyselected'),inside:pixel(x,y),host:pixel(x,t.hasAttribute('visuallyselected')?45:1)}}),nav:pixel(500,45),zone:pixel(800,25)};
""")
                finally:js(sheet,[item["css"],False])
            # Stress with one static sheet. Native group/split/multiselect backgrounds are intentionally excluded.
            item=items[0];context("chrome")
            js("gBrowser.pinTab(gBrowser.tabs[0]);")
            js("const p=Services.scriptSecurityManager.getSystemPrincipal();for(let i=0;i<24;i++)gBrowser.addTab('about:blank',{triggeringPrincipal:p});")
            call("POST","/window/rect",{"width":600,"height":840});time.sleep(.2)
            b=js(measure);js(sheet,[item["css"],True]);a=js(measure);js(sheet,[item["css"],False])
            result["stress"]["crowdedPinned"]={"count":len(a["tabs"]),"overflow":a["overflow"],"checks":check(b,a,"opposing")}
            js("gBrowser.addTabGroup([gBrowser.tabs[2],gBrowser.tabs[3]],{label:'Fixture group'});");time.sleep(.1)
            b=js(measure);js(sheet,[item["css"],True]);a=js(measure);js(sheet,[item["css"],False])
            result["stress"]["groupFallback"]={"grouped":sum(t["grouped"] for t in a["tabs"]),"unchanged":all(x["background"]==y["background"] and x["margin"]==y["margin"] and x["radius"]==y["radius"] for x,y in zip(b["tabs"],a["tabs"]) if y["grouped"])}
            js("Services.prefs.setBoolPref('sidebar.verticalTabs',true);");time.sleep(.5)
            b=js(measure);js(sheet,[item["css"],True]);a=js(measure);js(sheet,[item["css"],False])
            result["stress"]["verticalFallback"]={"orient":a["orient"],"unchanged":b==a}
        except Exception as e:result["errors"].append(str(e))
        finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        result["failedChecks"]=[{"world":c["world"],"topology":c["topology"],"mode":c["mode"],"tab":i,"check":k} for c in result["cases"] for i,t in enumerate(c["checks"]) for k,ok in t.items() if not ok]
        # Raw measured cases retained even on failure; distinguish stress fallback from full styling coverage.
        print(json.dumps(result))
        stress=result["stress"];return bool(result["errors"] or len(result["cases"])!=18 or result["failedChecks"] or not all(all(x.values()) for x in stress.get("crowdedPinned",{}).get("checks",[])) or not stress.get("groupFallback",{}).get("grouped") or not stress.get("groupFallback",{}).get("unchanged") or stress.get("verticalFallback",{}).get("orient")!="vertical" or not stress.get("verticalFallback",{}).get("unchanged"))
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
