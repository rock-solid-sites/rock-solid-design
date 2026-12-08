#!/usr/bin/env python3
"""Native zone v2 geometry, state and capture test in an isolated Firefox 162 profile.
Usage: python3 verify-native-zone-v2.py FIREFOX GECKODRIVER NATIVE_ZONE_MJS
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
import {pathToFileURL} from 'node:url';const {nativeZoneV2,nativeZoneManifest}=await import(pathToFileURL(process.argv[1]));
const out=[];for(const [world,junction] of [['Index','flare'],['Switchboard','step'],['Register','slope']])for(const topology of ['opposing','reverse'])for(const mode of ['light','dark'])for(const j of [junction,'rounded'])out.push({world,topology,mode,junction:j,css:nativeZoneV2({world,topology,mode,junction:j}),manifest:nativeZoneManifest(world)});console.log(JSON.stringify(out));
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
const inspect=t=>{const b=t.querySelector('.tab-background'),c=t.querySelector('.tab-content'),s=getComputedStyle(b),cs=getComputedStyle(c),r=t.querySelector('.tab-close-button');return {selected:t.hasAttribute('visuallyselected'),pinned:t.pinned,grouped:!!t.closest('tab-group'),target:box(t),content:box(c),background:box(b),margin:s.marginBlock,radius:[s.borderTopLeftRadius,s.borderBottomLeftRadius],fill:s.backgroundColor,clip:s.clipPath,shadow:s.boxShadow,ink:cs.color,close:box(r),focusVisible:t.matches(':focus-visible'),hover:t.matches(':hover'),focusOutline:cs.outlineStyle,focusWidth:cs.outlineWidth,focusColor:cs.outlineColor,focusShadow:cs.boxShadow}};
const toolbar=document.getElementById('TabsToolbar'),nav=document.getElementById('nav-bar'),tabs=document.getElementById('tabbrowser-tabs');
return {zone:box(toolbar),nav:box(nav),navFill:getComputedStyle(nav).backgroundColor,orient:tabs.getAttribute('orient'),overflow:document.getElementById('tabbrowser-arrowscrollbox').hasAttribute('overflowing'),tabs:[...gBrowser.tabs].map(inspect)};
"""
            def pointer(x,y):
                call("POST","/actions",{"actions":[{"type":"pointer","id":"zone-mouse","parameters":{"pointerType":"mouse"},"actions":[{"type":"pointerMove","duration":0,"origin":"viewport","x":int(x),"y":int(y)}]}]})
            def hover_tab(index):
                x,y,w,h=js("const r=gBrowser.tabs[arguments[0]].getBoundingClientRect();return [r.x,r.y,r.width,r.height];",[index]);pointer(x+w/2,y+h/2)
            def leave_tab():pointer(500,65)
            focus="""const t=gBrowser.tabs[arguments[0]];Services.focus.setFocus(t,Components.interfaces.nsIFocusManager.FLAG_BYKEY);"""
            capture=r"""
const c=document.createElementNS('http://www.w3.org/1999/xhtml','canvas');c.width=innerWidth;c.height=85;const ctx=c.getContext('2d');ctx.drawWindow(window,0,0,c.width,c.height,'white');return c.toDataURL('image/png').split(',')[1];
"""
            def check(before,after,item):
                flags=[]
                for x,y in zip(before["tabs"],after["tabs"]):
                    upper=(not y["selected"]) if item["topology"]=="opposing" else y["selected"]
                    expected="none" if item["junction"]=="rounded" else "shape(" if item["junction"]=="flare" else "polygon("
                    flags.append({"target":x["target"]==y["target"],"content":x["content"]==y["content"],"close":x["close"]==y["close"],"height":x["background"][3]==y["background"][3],"anchor":abs(y["background"][1]-after["zone"][1])<=1 if upper else abs(y["background"][1]+y["background"][3]-after["nav"][1])<=1,"shape":y["clip"]==expected if expected=="none" else y["clip"].startswith(expected),"marker":not y["selected"] or y["shadow"]!="none"})
                return flags
            result["captures"]={}
            active_world=None
            for item in items:
                if item["world"]!=active_world:
                    active_world=item["world"]
                    manifest=item["manifest"];manifest["browser_specific_settings"]={"gecko":{"id":"zone-v2-"+active_world.lower()+"@example.invalid"}}
                    xpi=root/(active_world+".xpi")
                    with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
                    context("content");call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True});context("chrome")
                js("Services.prefs.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[int(item["mode"]=="dark")]);leave_tab();time.sleep(.1)
                b=js(measure);js(sheet,[item["css"],True])
                try:
                    a=js(measure);flags=check(b,a,item)
                    hover_tab(0);time.sleep(.04);h=js(measure)
                    leave_tab();js(focus,[1]);f=js(measure)
                    extra={"hoverMatched":h["tabs"][0]["hover"],"hoverChanged":h["tabs"][0]["fill"]!=a["tabs"][0]["fill"],"focusMatched":f["tabs"][1]["focusVisible"],"focusOutline":f["tabs"][1]["focusOutline"]=="solid" and f["tabs"][1]["focusWidth"]=="2px" and f["tabs"][1]["focusColor"]=="rgb(255, 255, 255)" and "rgb(17, 17, 17)" in f["tabs"][1]["focusShadow"]}
                    result["cases"].append({k:item[k] for k in ["world","topology","mode","junction"]}|{"checks":flags,"states":extra,"clips":[t["clip"] for t in a["tabs"]]})
                    if os.environ.get("ZONE_CAPTURE","1")=="1" and item["topology"]=="opposing" and item["junction"]!="rounded":
                        # Move focus away from tab for visual specimen; capture actual native window.
                        js("gURLBar.focus();");leave_tab();time.sleep(.05)
                        result["captures"][item["world"]+"-"+item["mode"]]=js(capture)
                finally:js(sheet,[item["css"],False])
            # Re-run with no sheet as an injected negative control: geometry and clip assertions must detect absence.
            test=items[0];b=js(measure);result["negativeFailures"]=sum(not ok for t in check(b,b,test) for ok in t.values())
            js("gBrowser.pinTab(gBrowser.tabs[0]);const p=Services.scriptSecurityManager.getSystemPrincipal();for(let i=0;i<24;i++)gBrowser.addTab('about:blank',{triggeringPrincipal:p});")
            call("POST","/window/rect",{"width":600,"height":840});time.sleep(.2)
            b=js(measure);js(sheet,[test["css"],True]);a=js(measure);js(sheet,[test["css"],False])
            flags=check(b,a,test)
            result["stress"]["crowdedPinned"]={"count":len(a["tabs"]),"overflow":a["overflow"],"checks":sum(len(t) for t in flags),"failed":[[i,k] for i,t in enumerate(flags) for k,v in t.items() if not v]}
            js("gBrowser.addTabGroup([gBrowser.tabs[2],gBrowser.tabs[3]],{label:'Fixture group'});");time.sleep(.1)
            b=js(measure);js(sheet,[test["css"],True]);a=js(measure);js(sheet,[test["css"],False])
            result["stress"]["groupFallback"]={"grouped":sum(t["grouped"] for t in a["tabs"]),"unchanged":all(x["background"]==y["background"] and x["clip"]==y["clip"] for x,y in zip(b["tabs"],a["tabs"]) if y["grouped"])}
            js("Services.prefs.setBoolPref('sidebar.verticalTabs',true);");time.sleep(.5)
            b=js(measure);js(sheet,[test["css"],True]);a=js(measure);js(sheet,[test["css"],False])
            result["stress"]["verticalFallback"]={"orient":a["orient"],"unchanged":b==a}
        except Exception as e:result["errors"].append(str(e))
        finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        result["failedChecks"]=[{"case":i,"tab":j,"check":k} for i,c in enumerate(result["cases"]) for j,t in enumerate(c["checks"]) for k,ok in t.items() if not ok]
        result["stateFailures"]=[{"case":i,"check":k} for i,c in enumerate(result["cases"]) for k,ok in c["states"].items() if not ok]
        print(json.dumps(result))
        st=result["stress"];return bool(result["errors"] or len(result["cases"])!=24 or result["failedChecks"] or result["stateFailures"] or not result.get("negativeFailures") or st.get("crowdedPinned",{}).get("failed") or not st.get("crowdedPinned",{}).get("overflow") or not st.get("groupFallback",{}).get("unchanged") or st.get("verticalFallback",{}).get("orient")!="vertical" or not st.get("verticalFallback",{}).get("unchanged"))
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
