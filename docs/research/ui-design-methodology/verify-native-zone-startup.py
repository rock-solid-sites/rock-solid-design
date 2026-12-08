#!/usr/bin/env python3
"""Verify startup-loaded userChrome CSS and native color-mode switching in a disposable profile.
Usage: python3 verify-native-zone-startup.py FIREFOX GECKODRIVER NATIVE_ZONE_MJS
Emits compact JSON with a chrome-only PNG capture of the light fixture.
"""
import base64, io, json, os, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, zipfile

def request(port, method, path, body=None):
    q=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=None if body is None else json.dumps(body).encode(),method=method,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(q,timeout=15) as r:return json.load(r)["value"]

def main(firefox,driver,adapter):
    payload=json.loads(subprocess.check_output(["node","--input-type=module","-e",r"""
import {pathToFileURL} from 'node:url';
const {nativeZoneCSS,nativeZoneManifest}=await import(pathToFileURL(process.argv[1]));
console.log(JSON.stringify({css:nativeZoneCSS(),manifest:nativeZoneManifest()}));
""",str(pathlib.Path(adapter).resolve())],text=True))
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w") as z:z.writestr("chrome/userChrome.css",payload["css"])
    with tempfile.TemporaryDirectory(prefix="zone-startup-") as d:
        root=pathlib.Path(d);xpi=root/"theme.xpi"
        manifest=payload["manifest"];manifest["browser_specific_settings"]={"gecko":{"id":"zone-startup@example.invalid"}}
        with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
        with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
        with (root/"driver.log").open("w") as log:proc=subprocess.Popen([driver,"--port",str(port),"--allow-system-access"],stdout=log,stderr=log,env={**os.environ,"MOZ_REMOTE_ALLOW_SYSTEM_ACCESS":"1"})
        sid=None;out={"modes":{},"errors":[]}
        try:
            for _ in range(60):
                if proc.poll() is not None:raise RuntimeError("Driver stopped")
                try:request(port,"GET","/status");break
                except Exception:time.sleep(.1)
            ses=request(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":["-headless"],"profile":base64.b64encode(buf.getvalue()).decode(),"prefs":{"toolkit.legacyUserProfileCustomizations.stylesheets":True,"browser.startup.page":0,"browser.tabs.warnOnClose":False,"ui.systemUsesDarkTheme":0}}}}})
            sid=ses["sessionId"];out["version"]=ses["capabilities"].get("browserVersion")
            def call(m,p,b=None):return request(port,m,"/session/"+sid+p,b)
            def js(code,args=[]):return call("POST","/execute/sync",{"script":code,"args":args})
            call("POST","/window/rect",{"width":760,"height":540})
            call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True})
            call("POST","/moz/context",{"context":"chrome"})
            js("""const p=Services.scriptSecurityManager.getSystemPrincipal();for(let i=0;i<2;i++)gBrowser.addTab('about:blank',{triggeringPrincipal:p});gBrowser.selectedTab=gBrowser.tabs[1];""")
            read=r"""
const z=document.getElementById('TabsToolbar'),n=document.getElementById('nav-bar'),zr=z.getBoundingClientRect(),nr=n.getBoundingClientRect();
return {dark:matchMedia('(prefers-color-scheme: dark)').matches,host:getComputedStyle(n).backgroundColor,tabs:[...gBrowser.tabs].map(t=>{const b=t.querySelector('.tab-background'),r=b.getBoundingClientRect();return {selected:t.hasAttribute('visuallyselected'),top:Math.abs(r.top-zr.top)<1,bottom:Math.abs(r.bottom-nr.top)<1,fill:getComputedStyle(b).backgroundColor}})};
"""
            for mode,val in [("light",0),("dark",1)]:
                js("Services.prefs.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[val]);time.sleep(.3)
                m=js(read)
                m["anchorsCorrect"]=all(t["bottom"] if t["selected"] else t["top"] for t in m["tabs"])
                m["fillCorrect"]=m["host"]==("rgb(244, 234, 213)" if mode=="light" else "rgb(89, 67, 57)")
                out["modes"][mode]=m
                if mode=="light":
                    out["png"]=js(r"""
const c=document.createElementNS('http://www.w3.org/1999/xhtml','canvas');c.width=innerWidth;c.height=85;const ctx=c.getContext('2d');ctx.drawWindow(window,0,0,c.width,c.height,'white');return c.toDataURL('image/png').split(',')[1];
""")
            js("gBrowser.selectedTab=gBrowser.tabs[0];");time.sleep(.1)
            out["selection"]=js(read)
            out["selectionCorrect"]=all(t["bottom"] if t["selected"] else t["top"] for t in out["selection"]["tabs"]) and out["selection"]["tabs"][0]["selected"]
        except Exception as e:out["errors"].append(str(e))
        finally:
            if sid:
                try:request(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        print(json.dumps(out))
        return bool(out["errors"] or len(out["modes"])!=2 or any(not m["anchorsCorrect"] or not m["fillCorrect"] for m in out["modes"].values()) or not out.get("selectionCorrect"))
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
