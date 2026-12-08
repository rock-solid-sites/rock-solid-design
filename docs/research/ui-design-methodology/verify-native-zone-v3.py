#!/usr/bin/env python3
"""Native zone v3 geometry, state and capture test in an isolated Firefox 162 profile.
Usage: python3 verify-native-zone-v3.py FIREFOX GECKODRIVER NATIVE_ZONE_MJS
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
import {pathToFileURL} from 'node:url';import {palettes} from './zone-engine.mjs';
const {nativeZoneV3,nativeZoneManifest}=await import(pathToFileURL(process.argv[1]));
const out=[];for(const [world,junction,space,direction] of [['Index','flare','distributed','right'],['Index','flare','pocket','right'],['Register','slope','distributed','right'],['Register','parallel','distributed','right'],['Register','parallel','distributed','left'],['Register','parallel','pocket','right']])for(const mode of ['light','dark'])out.push({world,junction,space,direction,mode,palette:palettes[world][mode],css:nativeZoneV3({world,junction,space,direction,mode}),manifest:nativeZoneManifest(world)});console.log(JSON.stringify(out));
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
const toolbar=document.getElementById('TabsToolbar'),nav=document.getElementById('nav-bar');
return {zone:box(toolbar),nav:box(nav),zoneFill:getComputedStyle(toolbar).backgroundColor,tabs:[...gBrowser.tabs].map(t=>{const b=t.querySelector('.tab-background'),c=t.querySelector('.tab-content'),stack=t.querySelector('.tab-stack'),r=t.querySelector('.tab-close-button'),s=getComputedStyle(b);return {selected:t.hasAttribute('visuallyselected'),target:box(t),content:box(c),close:box(r),background:box(b),stack:box(stack),stackImage:getComputedStyle(stack).backgroundImage,clip:s.clipPath,fill:s.backgroundColor,hover:t.matches(':hover')}})};
"""
            capture=r"""
const c=document.createElementNS('http://www.w3.org/1999/xhtml','canvas');c.width=760;c.height=85;const ctx=c.getContext('2d');ctx.drawWindow(window,0,0,c.width,c.height,'white');return c.toDataURL('image/png').split(',')[1];
"""
            pixel=r"""
const c=document.createElementNS('http://www.w3.org/1999/xhtml','canvas');c.width=innerWidth;c.height=85;const ctx=c.getContext('2d');ctx.drawWindow(window,0,0,c.width,c.height,'white');
const px=(x,y)=>Array.from(ctx.getImageData(Math.floor(x),Math.floor(y),1,1).data).slice(0,3);
const a=[...gBrowser.tabs].map(t=>{const r=t.querySelector('.tab-stack').getBoundingClientRect();return {selected:t.hasAttribute('visuallyselected'),edge:px(r.x+3,38),center:px(r.x+r.width*.75,38),host:px(r.x+3,2)}});
return {tabs:a,far:px(810,38)};
"""
            result["captures"]={}
            active_world=None
            for item in items:
                if item["world"]!=active_world:
                    active_world=item["world"]
                    manifest=item["manifest"];manifest["browser_specific_settings"]={"gecko":{"id":"zone-v3-"+active_world.lower()+"@example.invalid"}}
                    xpi=root/(active_world+".xpi")
                    with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
                    context("content");call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True});context("chrome")
                js("Services.prefs.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[int(item["mode"]=="dark")])
                checks=[];samples=[]
                for index in [0,1,2]:
                    js("gBrowser.selectedTab=gBrowser.tabs[arguments[0]];gBrowser.selectedBrowser.focus();",[index]);time.sleep(.06)
                    before=js(measure);js(sheet,[item["css"],True])
                    try:
                        after=js(measure);p=js(pixel)
                        bounds=all(all(x[k]==y[k] for k in ["target","content","close"]) and x["background"][3]==y["background"][3] for x,y in zip(before["tabs"],after["tabs"]))
                        anchors=all(abs(t["background"][1]+t["background"][3]-after["nav"][1])<1 if t["selected"] else abs(t["background"][1]-after["zone"][1])<1 for t in after["tabs"])
                        pocket=item["space"]=="pocket"
                        active=after["tabs"][index]
                        gap=all((t["stackImage"]!="none")== (pocket and t["selected"]) for t in after["tabs"])
                        insets=abs(active["background"][2]-(active["stack"][2]-14 if pocket else before["tabs"][index]["background"][2]))<=1
                        # The selected paint envelope is inset 7px on each side of its actual stack.
                        parallel=item["junction"]!="parallel" or len(set(t["clip"] for t in after["tabs"]))==1 and after["tabs"][0]["clip"].startswith("polygon(")
                        rgb=lambda h:[int(h[k:k+2],16) for k in (1,3,5)]
                        near=lambda a,b:max(abs(x-y) for x,y in zip(a,b))<=2
                        colors=item["palette"]
                        pixelCheck=not pocket or (near(p["far"],rgb(colors["upper"])) and all(near(t["edge"],rgb(colors["zone"])) and near(t["center"],rgb(colors["lower"])) if t["selected"] else near(t["center"],rgb(colors["upper"])) and near(t["edge"],rgb(colors["upper"])) for t in p["tabs"]))
                        checks.append({"bounds":bounds,"anchors":anchors,"pocketMoves":gap,"paintWidth":insets,"parallel":parallel,"pixelPocket":pixelCheck})
                        samples.append(p)
                        if os.environ.get("ZONE_CAPTURE","1")=="1" and index==1 and item["mode"]=="light":
                            key="-".join(item[k] for k in ["world","junction","space","direction"])
                            result["captures"][key]=js(capture)
                    finally:js(sheet,[item["css"],False])
                result["cases"].append({k:item[k] for k in ["world","junction","space","direction","mode"]}|{"checks":checks,"samples":samples})
            # Negative control: removing the sheet cannot satisfy the pocket or parallel checks.
            result["negative"]=js("return [...gBrowser.tabs].every(t=>getComputedStyle(t.querySelector('.tab-stack')).backgroundImage==='none') && [...gBrowser.tabs].some(t=>getComputedStyle(t.querySelector('.tab-background')).clipPath==='none')")
        except Exception as e:result["errors"].append(str(e))
        finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        result["failedChecks"]=[{"case":i,"selection":j,"check":k} for i,c in enumerate(result["cases"]) for j,v in enumerate(c["checks"]) for k,ok in v.items() if not ok]
        print(json.dumps(result))
        return bool(result["errors"] or len(result["cases"])!=12 or result["failedChecks"] or not result.get("negative"))
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
