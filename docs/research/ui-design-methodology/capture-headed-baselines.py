#!/usr/bin/env python3
"""Ordinary Firefox windows on an isolated X11 display, no remote automation.
Usage: DISPLAY=:97 python3 capture-headed-baselines.py FIREFOX THEMES OUTPUT [names...]
Needs xdotool, libX11 and existing virtual display; uses shared local page fixture.
"""
import ctypes as C, ctypes.util, json, pathlib, struct, subprocess, sys, tempfile, time, shutil, os, threading, http.server, zlib, importlib.util
spec=importlib.util.spec_from_file_location("fixture",pathlib.Path(__file__).with_name("capture-theme-baselines.py"))
fixture=importlib.util.module_from_spec(spec);spec.loader.exec_module(fixture)
def shot(path):
    x=C.CDLL("libX11.so.6")
    class XImage(C.Structure):
        _fields_=[("width",C.c_int),("height",C.c_int),("xoffset",C.c_int),("format",C.c_int),("data",C.c_void_p),("byte_order",C.c_int),("bitmap_unit",C.c_int),("bitmap_bit_order",C.c_int),("bitmap_pad",C.c_int),("depth",C.c_int),("bytes_per_line",C.c_int),("bits_per_pixel",C.c_int),("red_mask",C.c_ulong),("green_mask",C.c_ulong),("blue_mask",C.c_ulong)]
    x.XOpenDisplay.argtypes=[C.c_char_p];x.XOpenDisplay.restype=C.c_void_p
    x.XDefaultRootWindow.argtypes=[C.c_void_p];x.XDefaultRootWindow.restype=C.c_ulong
    x.XGetImage.argtypes=[C.c_void_p,C.c_ulong,C.c_int,C.c_int,C.c_uint,C.c_uint,C.c_ulong,C.c_int];x.XGetImage.restype=C.POINTER(XImage)
    x.XDestroyImage.argtypes=[C.POINTER(XImage)];x.XCloseDisplay.argtypes=[C.c_void_p]
    d=x.XOpenDisplay(None)
    if not d:raise RuntimeError("Display unavailable")
    try:
        w,h=1280,800;img=x.XGetImage(d,x.XDefaultRootWindow(d),0,0,w,h,0xffffffff,2)
        if not img:raise RuntimeError("XGetImage failed")
        try:
            q=img.contents;assert q.bits_per_pixel==32 and q.byte_order==0 and (q.red_mask,q.green_mask,q.blue_mask)==(0xff0000,0xff00,0xff)
            raw=C.string_at(q.data,q.bytes_per_line*h)
            rows=[]
            for y in range(h):
                b=raw[y*q.bytes_per_line:y*q.bytes_per_line+w*4];r=bytearray(w*3);r[0::3]=b[2::4];r[1::3]=b[1::4];r[2::3]=b[0::4];rows.append(b"\0"+r)
            def chunk(t,v):return struct.pack(">I",len(v))+t+v+struct.pack(">I",zlib.crc32(t+v)&0xffffffff)
            path.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"".join(rows),6))+chunk(b"IEND",b""))
        finally:x.XDestroyImage(img)
    finally:x.XCloseDisplay(d)
def xdo(*args,check=True):
    return subprocess.run(["xdotool",*map(str,args)],capture_output=True,text=True,check=check).stdout.strip()
def run(ff,themes,out,names):
    out.mkdir(parents=True,exist_ok=True);server=http.server.ThreadingHTTPServer(("127.0.0.1",0),fixture.Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    urls=[f"http://127.0.0.1:{server.server_port}/{p[0]}" for p in fixture.PAGES];result={}
    try:
      for name in names:
        result[name]={}
        for mode in ["light","dark"]:
          rec={"captures":[],"errors":[]};result[name][mode]=rec
          with tempfile.TemporaryDirectory(prefix="headed-theme-") as temp:
            root=pathlib.Path(temp)
            if name!="nova":shutil.copytree(themes/name/"chrome",root/"chrome")
            prefs={"toolkit.legacyUserProfileCustomizations.stylesheets":True,"browser.startup.page":0,"browser.startup.homepage":urls[0],"browser.tabs.warnOnClose":False,"browser.toolbars.bookmarks.visibility":"always","browser.newtabpage.enabled":False,"browser.uidensity":0,"browser.compactmode.show":True,"sidebar.verticalTabs":False,"browser.aboutwelcome.enabled":False,"browser.shell.checkDefaultBrowser":False,"browser.startup.homepage_override.mstone":"ignore","browser.startup.firstrunSkipsHomepage":True,"datareporting.policy.dataSubmissionEnabled":False,"browser.places.importBookmarksHTML":True,"extensions.activeThemeID":"firefox-compact-"+mode+"@mozilla.org","ui.systemUsesDarkTheme":int(mode=="dark"),**fixture.CONFIG[name]}
            (root/"user.js").write_text("\n".join("user_pref("+json.dumps(k)+", "+json.dumps(v)+");" for k,v in prefs.items())+"\n")
            (root/"bookmarks.html").write_text('<!DOCTYPE NETSCAPE-Bookmark-file-1><META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8"><TITLE>Bookmarks</TITLE><H1>Bookmarks</H1><DL><p><DT><H3 PERSONAL_TOOLBAR_FOLDER="true">Bookmarks Toolbar</H3><DL><p>'+''.join(f'<DT><A HREF="{url}">{label}</A>' for url,label in zip(urls,["Research","Reference","Issues","Reading","Archive"]))+'</DL><p></DL><p>')
            log=root/"firefox.log"
            with log.open("w") as l:proc=subprocess.Popen([ff,"--no-remote","--profile",str(root),"--new-window",urls[0]],stdout=l,stderr=l,env={k:v for k,v in os.environ.items() if k not in ["MOZ_HEADLESS","MOZ_REMOTE_ALLOW_SYSTEM_ACCESS"]})
            try:
                window=None
                for _ in range(80):
                    if proc.poll() is not None:raise RuntimeError(log.read_text()[-500:])
                    wins=xdo("search","--onlyvisible","--class","firefox",check=False).splitlines()
                    if wins:window=wins[-1];break
                    time.sleep(.1)
                if not window:raise RuntimeError("No Firefox window")
                xdo("windowmove",window,0,0);xdo("windowsize",window,1280,800);xdo("windowfocus",window)
                # Allow homepage tabs, favicons, bookmarks and layout to settle.
                time.sleep(1.5)
                for url in urls[1:]:
                    xdo("key","--clearmodifiers","ctrl+t");time.sleep(.1);xdo("type","--clearmodifiers","--delay","0",url);xdo("key","Return");time.sleep(.25)
                time.sleep(.5);xdo("key","--clearmodifiers","alt+2");time.sleep(.3)
                if "CSS reference" not in xdo("getwindowname",window):
                    xdo("mousemove",330,{"nova":22,"wavefox":16,"anti-nova":22,"custom":71}[name]);xdo("click",1);time.sleep(.4)
                xdo("mousemove",1160,780)
                title=xdo("getwindowname",window);rec["title"]=title
                if "CSS reference" not in title:raise RuntimeError("Incorrect selected page: "+title)
                def capture(label):
                    p=out/(name+"-"+mode+("-"+label if label!="normal" else "")+".png");shot(p);rec["captures"].append(p.name)
                capture("normal")
                if mode=="dark":
                    # Real X11 pointer action; popup appears as separate native window.
                    xdo("mousemove",1260,{"nova":65,"wavefox":52,"anti-nova":65,"custom":29}[name]);xdo("click",1);time.sleep(.4);capture("menu");xdo("key","Escape")
                    xdo("key","ctrl+b");time.sleep(1.1);xdo("mousemove",1160,780);capture("sidebar");xdo("key","ctrl+b")
            except Exception as e:rec["errors"].append(str(e))
            finally:
                proc.terminate()
                try:proc.wait(timeout=5)
                except subprocess.TimeoutExpired:proc.kill();proc.wait()
            (out/"headed-results.json").write_text(json.dumps(result,indent=2)+"\n")
    finally:server.shutdown()
    return result
if __name__=="__main__":
    ff,root,out,*names=sys.argv[1:]
    print(json.dumps(run(ff,pathlib.Path(root),pathlib.Path(out),names or list(fixture.CONFIG))))
