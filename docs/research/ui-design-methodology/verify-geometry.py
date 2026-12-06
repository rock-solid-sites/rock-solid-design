#!/usr/bin/env python3
"""Native geometry smoke test against disposable Firefox. Requires Node and geckodriver.
Usage: python3 verify-geometry.py FIREFOX GECKODRIVER LAB_HTML NOVA_ADAPTER
No user profile touched. Tests user-origin sheets via Firefox's style-sheet service.
Not a screenshot, visual acceptance, startup userChrome, or full accessibility test.
"""
import json, os, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, urllib.error, zipfile

def req(port, method, path, body=None):
    data=None if body is None else json.dumps(body).encode()
    request=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=data,method=method,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(request,timeout=12) as res:return json.load(res)["value"]
    except urllib.error.HTTPError as err:raise RuntimeError(err.read().decode()[:1400]) from err

def main(firefox,driver,lab,adapter):
    with tempfile.TemporaryDirectory(prefix="nova-geometry-") as tmp:
        root=pathlib.Path(tmp)
        data=json.loads(subprocess.check_output(["node","--input-type=module","-e",r"""
import fs from 'node:fs';import {pathToFileURL} from 'node:url';
const {novaCSS}=await import(pathToFileURL(process.argv[2]));
const s=fs.readFileSync(process.argv[1],'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const E=new Function(s.slice(0,s.indexOf(';const $='))+';return E;')();
console.log(JSON.stringify(Object.keys(E.grammars).map(id=>{const g=E.build(id,17,'light','normal',0);return {id,css:novaCSS(g),manifest:E.manifest(g),radius:g.geometry.radius}})));
""",str(pathlib.Path(lab).resolve()),str(pathlib.Path(adapter).resolve())],text=True))
        with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
        with (root/"driver.log").open("w") as log:proc=subprocess.Popen([driver,"--port",str(port),"--allow-system-access"],stdout=log,stderr=log,env={**os.environ,"MOZ_REMOTE_ALLOW_SYSTEM_ACCESS":"1"})
        result={"version":None,"cases":[],"errors":[]};sid=None
        try:
            for i in range(60):
                if proc.poll() is not None:raise RuntimeError("driver stopped")
                try:req(port,"GET","/status");break
                except Exception:time.sleep(.1)
            ses=req(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":["-headless"],"prefs":{"browser.nova.enabled":True,"browser.startup.page":0,"browser.tabs.warnOnClose":False}}}}})
            sid=ses["sessionId"];result["version"]=ses["capabilities"].get("browserVersion")
            def call(m,p,b=None):return req(port,m,"/session/"+sid+p,b)
            def js(code,args=[]):return call("POST","/execute/sync",{"script":code,"args":args})
            call("POST","/url",{"url":"about:blank"})
            call("POST","/window/rect",{"width":1280,"height":900})
            call("POST","/moz/context",{"context":"chrome"})
            measure=r"""
const selected=gBrowser.selectedTab;
const bg=selected.querySelector('.tab-background');
const label=selected.querySelector('.tab-label');
const url=document.getElementById('urlbar');
const inspect=e=>{if(!e)return null;const cs=getComputedStyle(e),r=e.getBoundingClientRect();return {tag:e.localName,radius:cs.borderTopLeftRadius,radiusBottom:cs.borderBottomLeftRadius,shadow:cs.boxShadow,clip:cs.clipPath,font:cs.fontFamily,width:r.width,height:r.height};};
return {selected: selected.getAttribute('selected'),tab:inspect(selected),background:inspect(bg),label:inspect(label),url:inspect(url),urlbarBackground:inspect(document.getElementById('urlbar-background')),close:inspect(selected.querySelector('.tab-close-button')),sidebar:!!document.getElementById('sidebar-main'),tabsOrientation:document.getElementById('tabbrowser-tabs')?.getAttribute('orient')};
"""
            result["baseline"]=js(measure)
            for item in data:
                case={"id":item["id"],"modes":{}}
                result["cases"].append(case)
                manifest=item["manifest"]
                addon="grammar-"+item["id"]+"@example.invalid"
                manifest["browser_specific_settings"]={"gecko":{"id":addon}}
                xpi=root/(item["id"]+".xpi")
                with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
                call("POST","/moz/context",{"context":"content"})
                call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True})
                call("POST","/moz/context",{"context":"chrome"})
                js(r"""
const s=Components.classes['@mozilla.org/content/style-sheet-service;1'].getService(Components.interfaces.nsIStyleSheetService);
const io=Components.classes['@mozilla.org/network/io-service;1'].getService(Components.interfaces.nsIIOService);
const uri=io.newURI('data:text/css;charset=utf-8,'+encodeURIComponent(arguments[0]));
s.loadAndRegisterSheet(uri,s.USER_SHEET);
""",[item["css"]])
                try:
                    for mode,val in [("light",0),("dark",1)]:
                        js("const p=globalThis.Services?.prefs || window.Services?.prefs || Components.classes['@mozilla.org/preferences-service;1'].getService(Components.interfaces.nsIPrefBranch);p.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[val])
                        time.sleep(.15)
                        q=js(measure); b=q["background"];u=q["url"]
                        case["modes"][mode]=q
                        q["checks"]={"tabRadius":bool(b and b["radius"]==str(item["radius"])+"px"),"addressRadius":bool(u and u["radius"]==str(item["radius"])+"px"),"tabTarget":bool(q["tab"] and q["tab"]["height"]>=24 and q["tab"]["width"]>=24),"shape":bool(b and (("polygon" in b["clip"]) if item["id"]=="shingle" else b["clip"]=="none")),"selectionMark":bool(b and b["shadow"]!="none")}
                finally:
                    js(r"""
const s=Components.classes['@mozilla.org/content/style-sheet-service;1'].getService(Components.interfaces.nsIStyleSheetService);
const io=Components.classes['@mozilla.org/network/io-service;1'].getService(Components.interfaces.nsIIOService);
const uri=io.newURI('data:text/css;charset=utf-8,'+encodeURIComponent(arguments[0]));
if(s.sheetRegistered(uri,s.USER_SHEET))s.unregisterSheet(uri,s.USER_SHEET);
""",[item["css"]])
                    call("POST","/moz/context",{"context":"content"})
                    call("POST","/moz/addon/uninstall",{"id":addon})
                    call("POST","/moz/context",{"context":"chrome"})
        except Exception as e:result["errors"].append(str(e))
        finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        result["failedChecks"]=[{"grammar":c["id"],"mode":m,"check":k} for c in result["cases"] for m,v in c["modes"].items() for k,ok in v["checks"].items() if not ok]
        print(json.dumps(result))
        return bool(result["errors"] or result["failedChecks"] or len(result["cases"])!=6)
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
