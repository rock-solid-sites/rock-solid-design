#!/usr/bin/env python3
"""Capture workspace candidates with explicit built-in themes and X11 root screenshots.
Usage: python3 capture-display-baselines.py FIREFOX GECKODRIVER THEME_ROOT OUTPUT [names...]
THEME_ROOT has wavefox/chrome, anti-nova/chrome, custom/chrome. No production profile.
"""
import importlib.util, base64, functools, http.server, io, json, os, pathlib, socket, subprocess, sys, tempfile, threading, time, urllib.request, urllib.error, zipfile, html

spec=importlib.util.spec_from_file_location("headed_capture",pathlib.Path(__file__).with_name("capture-headed-baselines.py"))
headed=importlib.util.module_from_spec(spec);spec.loader.exec_module(headed)
CONFIG={"continuous":{}, "framed":{}, "nova":{}, "wavefox":{"WaveFox.HorizontalTabs.AttachedTabs":True,"WaveFox.HorizontalTabs.AttachedTabs.Shape":3,"WaveFox.Toolbar.Roundings":2},"anti-nova":{},"custom":{}}
PAGES=[("notes","Research notes","R","#4e716a"),("reference","CSS reference","C","#63569d"),("issues","Project issues","P","#a05d35"),("reading","Reading list","L","#3e6597"),("archive","Archive","A","#936674")]
class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        key=self.path.split("?")[0].strip("/").split(".")[0]
        p=next((p for p in PAGES if p[0]==key),PAGES[0])
        if self.path.endswith(".svg"):
            data=f'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><rect width="32" height="32" rx="7" fill="{p[3]}"/><text x="16" y="23" text-anchor="middle" font-size="21" fill="white" font-family="sans-serif">{p[2]}</text></svg>'.encode();mime="image/svg+xml"
        else:
            data=f'''<!doctype html><html><meta charset="utf-8"><title>{p[1]}</title><link rel="icon" href="/{p[0]}.svg"><style>
html{{color-scheme:light dark}}body{{margin:0;background:#f7f8f6;color:#263332;font:15px/1.6 system-ui}}header{{padding:20px 5%;background:#e9eeea;display:flex;justify-content:space-between;border-bottom:1px solid #c9d3cb}}main{{max-width:880px;margin:40px auto;padding:0 30px}}h1{{font-size:36px;line-height:1.15;letter-spacing:-.035em;margin:10px 0}}small{{color:#50625b}}.row{{display:grid;grid-template-columns:150px 1fr;gap:18px;border-top:1px solid #c9d3cb;padding:16px 0}}.row strong{{font-weight:600}}@media(prefers-color-scheme:dark){{body{{background:#1e2524;color:#e9eeea}}header{{background:#29312f;border-color:#465450}}small{{color:#b1c2b9}}.row{{border-color:#465450}}}}
</style><header><strong>Research library</strong><span>Collections &nbsp; References &nbsp; Notes</span></header><main><small>Workspace / {p[1]}</small><h1>{p[1]}</h1><p>Comparative interface research. This local fixture keeps the page content, tab titles, icons and bookmarks constant while browser chrome changes.</p><div class="row"><small>Collection</small><strong>Interface systems</strong></div><div class="row"><small>Reference</small><div>Surface relationships and navigation patterns</div></div><div class="row"><small>Updated</small><div>December 8, 2026</div></div></main></html>'''.encode();mime="text/html; charset=utf-8"
        self.send_response(200);self.send_header("Content-Type",mime);self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
def req(port,method,path,body=None):
    q=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=None if body is None else json.dumps(body).encode(),method=method,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(q,timeout=12) as r:return json.load(r)["value"]
    except urllib.error.HTTPError as e:raise RuntimeError(e.read().decode()[:1000]) from e
def run(firefox,driver,themes,out,names):
    out.mkdir(parents=True,exist_ok=True)
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    urls=[f"http://127.0.0.1:{server.server_port}/{p[0]}" for p in PAGES]
    result={}
    try:
      for name in names:
        report={"captures":[],"errors":[],"measurements":{}};result[name]=report
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,"w",zipfile.ZIP_DEFLATED) as z:
            if name!="nova":
                chrome=themes/name/"chrome"
                if not (chrome/"userChrome.css").exists():raise RuntimeError(f"Missing {chrome}")
                for f in chrome.rglob("*"):
                    if f.is_file():z.write(f,"chrome/"+str(f.relative_to(chrome)))
        with tempfile.TemporaryDirectory(prefix="theme-baseline-") as temp:
          with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
          with open(pathlib.Path(temp)/"driver.log","w") as log:proc=subprocess.Popen([driver,"--port",str(port),"--allow-system-access"],stdout=log,stderr=log,env={**os.environ,"MOZ_REMOTE_ALLOW_SYSTEM_ACCESS":"1"})
          sid=None
          try:
            for _ in range(60):
                if proc.poll() is not None:raise RuntimeError("driver stopped")
                try:req(port,"GET","/status");break
                except Exception:time.sleep(.1)
            prefs={"toolkit.legacyUserProfileCustomizations.stylesheets":True,"browser.startup.page":0,"browser.tabs.warnOnClose":False,"browser.toolbars.bookmarks.visibility":"always","browser.newtabpage.enabled":False,"ui.systemUsesDarkTheme":0,"browser.uidensity":0,"browser.compactmode.show":True,"sidebar.verticalTabs":False,**CONFIG[name]}
            ses=req(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":[],"profile":base64.b64encode(buf.getvalue()).decode(),"prefs":prefs}}}})
            sid=ses["sessionId"];report["version"]=ses["capabilities"].get("browserVersion")
            def call(m,p,b=None):return req(port,m,"/session/"+sid+p,b)
            def js(code,args=[]):return call("POST","/execute/sync",{"script":code,"args":args})
            def asyncjs(code,args=[]):return call("POST","/execute/async",{"script":code,"args":args})
            call("POST","/window/rect",{"x":0,"y":0,"width":1280,"height":800})
            call("POST","/url",{"url":urls[0]});call("POST","/moz/context",{"context":"chrome"})
            js("""const p=Services.scriptSecurityManager.getSystemPrincipal();for(const u of arguments[0])gBrowser.addTab(u,{triggeringPrincipal:p});gBrowser.selectedTab=gBrowser.tabs[1];""",[urls[1:]])
            try:
                asyncjs("""const done=arguments[arguments.length-1];(async()=>{const P=ChromeUtils.importESModule('resource://gre/modules/PlacesUtils.sys.mjs').PlacesUtils;for(const [i,url] of arguments[0].entries())await P.bookmarks.insert({parentGuid:P.bookmarks.toolbarGuid,url,title:['Research','Reference','Issues','Reading','Archive'][i]});return true})().then(done,e=>done(String(e)));""",[urls])
            except Exception as e:report["errors"].append("bookmarks: "+str(e))
            for _ in range(30):
                tabs=js("return [...gBrowser.tabs].map(t=>({label:t.label,image:t.image||null}));")
                if len(tabs)==5 and all(t["label"] in [p[1] for p in PAGES] for t in tabs):break
                time.sleep(.1)
            report["tabs"]=tabs
            js("gBrowser.selectedBrowser.focus();")
            measure="""const box=e=>{if(!e)return null;const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]};const t=gBrowser.selectedTab,b=t.querySelector('.tab-background'),n=document.getElementById('nav-bar');return {dark:matchMedia('(prefers-color-scheme: dark)').matches,density:Services.prefs.getIntPref('browser.uidensity'),window:[innerWidth,innerHeight],tab:box(t),background:box(b),nav:box(n),bookmarks:box(document.getElementById('PersonalToolbar')),browser:box(document.getElementById('browser')),page:box(gBrowser.selectedBrowser),pageRadius:getComputedStyle(gBrowser.selectedBrowser.closest('.browserContainer')).borderRadius,close:box(t.querySelector('.tab-close-button')),content:box(t.querySelector('.tab-content')),inactiveLabel:getComputedStyle(gBrowser.tabs[0].querySelector(".tab-label")).color,toolbarColor:getComputedStyle(n).backgroundColor,tabColor:getComputedStyle(b).backgroundColor,clip:getComputedStyle(b).clipPath,sidebar:SidebarController.isOpen,menu:document.getElementById('appMenu-popup')?.state};"""
            def capture(label):
                time.sleep(.55)
                m=js(measure);report["measurements"][label]=m
                # WebDriver chrome screenshot retains the actual browser viewport (not an SVG simulation).
                p=out/(name+"-"+label+".png");headed.shot(p)
                report["captures"].append(p.name)
            def setmode(mode,val):
                js("Services.prefs.setIntPref('ui.systemUsesDarkTheme',arguments[0]);",[val])
                return asyncjs("""const done=arguments[arguments.length-1],id='firefox-compact-'+arguments[0]+'@mozilla.org';(async()=>{const {AddonManager}=ChromeUtils.importESModule('resource://gre/modules/AddonManager.sys.mjs');const a=await AddonManager.getAddonByID(id);if(!a)throw Error(id+' missing');await a.enable();return a.id})().then(done,e=>done(String(e)));""",[mode])
            for mode,val in [("light",0),("dark",1)]:
                report["measurements"][mode+"Theme"]=setmode(mode,val);time.sleep(.45);capture(mode)
            setmode("light",0);js("Services.prefs.setIntPref('browser.uidensity',1);");time.sleep(.3);capture("compact")
            js("Services.prefs.setIntPref('browser.uidensity',0);")
            try:
                asyncjs("const done=arguments[arguments.length-1];Promise.resolve(PanelUI.show()).then(()=>done(true),e=>done(String(e)));");capture("menu")
                js("PanelUI.hide();")
            except Exception as e:report["errors"].append("menu: "+str(e))
            try:
                asyncjs("const done=arguments[arguments.length-1];Promise.resolve(SidebarController.show('viewBookmarksSidebar')).then(()=>done(true),e=>done(String(e)));");capture("sidebar")
            except Exception as e:report["errors"].append("sidebar: "+str(e))
          except Exception as e:report["errors"].append(str(e))
          finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        (out/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    finally:server.shutdown()
    return result
if __name__=="__main__":
    ff,gd,root,out,*names=sys.argv[1:]
    print(json.dumps(run(ff,gd,pathlib.Path(root),pathlib.Path(out),names or list(CONFIG))))
