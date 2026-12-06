#!/usr/bin/env python3
"""Bounded native Firefox and fixture smoke test. Python standard library only.
Requires an existing Firefox executable, geckodriver with --allow-system-access,
and Node (to extract the lab's actual manifest generator). Linux headless;
not a substitute for a Windows visual/keyboard acceptance test.
Usage: python3 verify-firefox.py /path/to/firefox /path/to/geckodriver /path/to/lab-v02.html
"""
import json, os, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, zipfile
from contextlib import contextmanager

def request(port, method, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=data, method=method, headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as res:
            return json.load(res)["value"]
    except urllib.error.HTTPError as err:
        raise RuntimeError(f"{method} {path}: {err.read().decode()[:800]}") from err

def run(firefox, driver, lab):
    lab = pathlib.Path(lab).resolve()
    with tempfile.TemporaryDirectory(prefix="grammar-native-") as temp:
        root = pathlib.Path(temp)
        manifest = json.loads(subprocess.check_output(["node","-e",r"""
const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const E=new Function(s.slice(0,s.indexOf(';const $='))+';return E;')();
process.stdout.write(JSON.stringify(E.manifest(E.build('editorial',17,'light','normal',0))));
""",str(lab)],text=True))
        manifest["browser_specific_settings"]={"gecko":{"id":"grammar-smoke-test@example.invalid"}}
        xpi=root/"theme.xpi"
        with zipfile.ZipFile(xpi,"w") as z:z.writestr("manifest.json",json.dumps(manifest))
        with socket.socket() as s:
            s.bind(("127.0.0.1",0)); port=s.getsockname()[1]
        log=root/"driver.log"
        with log.open("w") as out:
            proc=subprocess.Popen([driver,"--port",str(port),"--allow-system-access"],stdout=out,stderr=out,env={**os.environ,"MOZ_REMOTE_ALLOW_SYSTEM_ACCESS":"1"})
        sid=None
        result={"fixture":{},"native":{},"errors":[]}
        try:
            for i in range(60):
                if proc.poll() is not None: raise RuntimeError(log.read_text()[-1800:])
                try:request(port,"GET","/status");break
                except Exception:time.sleep(.1)
            ses=request(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":["-headless"],"prefs":{"browser.nova.enabled":True,"browser.startup.page":0,"browser.tabs.warnOnClose":False}}}}})
            sid=ses["sessionId"]; base="/session/"+sid
            result["version"]=ses["capabilities"].get("browserVersion")
            def call(method,path,body=None):return request(port,method,base+path,body)
            def js(source):return call("POST","/execute/sync",{"script":source,"args":[]})
            def context(name):return call("POST","/moz/context",{"context":name})
            def page_js(source):
                return js("const node=document.createElement('script');node.textContent="+json.dumps("document.documentElement.dataset.qaResult=JSON.stringify((()=>{"+source+"})())")+";document.documentElement.append(node);node.remove();return JSON.parse(document.documentElement.dataset.qaResult);")
            call("POST","/url",{"url":lab.as_uri()})
            for width,height in [(1280,900),(420,840)]:
                call("POST","/window/rect",{"width":width,"height":height})
                result["fixture"][str(width)]=page_js(r"""
let count=0, failures=[];
const choose=(id,v)=>{const x=document.getElementById(id);x.value=v;x.dispatchEvent(new Event('input'))};
const check=(p,why)=>{if(!p)failures.push({id:current.id,mode:current.mode,density:current.density,orientation:$('orientation').value,state:$('state').value,why})};
for(const id of Object.keys(E.grammars))for(const m of ['light','dark'])for(const d of ['compact','normal','spacious'])for(const o of ['horizontal','vertical'])for(const st of ['normal','focus','downloads','menu','groups']){
choose('family',id);choose('mode',m);choose('density',d);choose('orientation',o);choose('state',st);count++;
const sp=$('spec').getBoundingClientRect(),row=$(o==='vertical'?'sideTabs':'topTabs'),tabs=[...row.querySelectorAll('.tab')],p=$('panel').getBoundingClientRect(),body=document.querySelector('.windowbody').getBoundingClientRect();
check(tabs.length===3&&tabs.filter(x=>x.getAttribute('aria-selected')==='true').length===1,'tab state');
check(tabs.every(x=>{let b=x.getBoundingClientRect();return b.width>=24&&b.height>=24&&b.left>=sp.left-1&&b.right<=sp.right+1}),'tab bounds/target');
check($('address').getBoundingClientRect().width>=24,'address target');
check($('panel').hidden||p.top>=body.top&&p.bottom<=body.bottom+1&&p.right<=body.right+1,'panel clipping');
check(E.checks(current).every(x=>x.pass),'contrast model');
check(document.documentElement.scrollWidth<=innerWidth+1,'horizontal page overflow');
}
choose('orientation','horizontal');choose('state','normal');const before=selected;
$('top-tab-'+selected).dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}));
const arrowNavigation=selected===(before+1)%3,focusMoved=document.activeElement.id==='top-tab-'+selected;
choose('state','focus');return {viewport:[innerWidth,innerHeight],cases:count,failures:failures.length,samples:failures.slice(0,12),arrowNavigation,focusMoved,urlFocus:document.activeElement===$('address')};
""")
            installed=call("POST","/moz/addon/install",{"path":str(xpi),"temporary":True})
            result["native"]["installedAddonId"]=installed
            context("chrome")
            # Read actual chrome DOM and computed values; no profile changes outside this temporary session.
            for mode,pref in [("light",1),("dark",0)]:
                result["native"][mode]=js("""
const services=globalThis.Services || window.Services || Components.classes['@mozilla.org/preferences-service;1'].getService(Components.interfaces.nsIPrefBranch); const prefs=services.prefs || services;
prefs.setIntPref('layout.css.prefers-color-scheme.content-override',"""+str(pref)+""");
prefs.setIntPref('ui.systemUsesDarkTheme',"""+("0" if mode=="light" else "1")+""");
return {window:document.documentURI,nova:prefs.getBoolPref('browser.nova.enabled',false)};
""")
                time.sleep(.4)
                result["native"][mode]["computed"]=js("""
const ids=['navigator-toolbox','nav-bar','urlbar-background','TabsToolbar','sidebar-main'];
const root=getComputedStyle(document.documentElement);const vars=["--lwt-accent-color","--lwt-text-color","--toolbar-bgcolor","--toolbar-color","--toolbar-field-background-color","--toolbar-field-color","--tab-selected-bgcolor","--tab-selected-textcolor"];return {elements:Object.fromEntries(ids.map(id=>{const e=document.getElementById(id);return [id,e?{background:getComputedStyle(e).backgroundColor,color:getComputedStyle(e).color,display:getComputedStyle(e).display}:null]})),variables:Object.fromEntries(vars.map(k=>[k,root.getPropertyValue(k).trim()])),prefersDark:window.matchMedia("(prefers-color-scheme: dark)").matches,themeId:(globalThis.Services || window.Services)?.prefs?.getStringPref("extensions.activeThemeID","") || null};
""")
            # A computed value is evidence, not an assertion that every native property maps exactly.
            result["native"]["expectedColors"]={"light":manifest["theme"]["colors"],"dark":manifest["dark_theme"]["colors"]}
        except Exception as e:
            result["errors"].append(str(e))
        finally:
            if sid:
                try:request(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        print(json.dumps(result,indent=2))
        return bool(result["errors"] or any(v["failures"] or not all(v[k] for k in ["arrowNavigation","focusMoved","urlFocus"]) for v in result["fixture"].values()))
if __name__=="__main__":
    sys.exit(run(*sys.argv[1:]))
