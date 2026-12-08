#!/usr/bin/env python3
"""Test the standalone zone lab in an isolated Firefox profile.
Usage: python3 verify-zone-lab.py FIREFOX GECKODRIVER ZONE_LAB_HTML
Requires Firefox and geckodriver, no Python dependencies. Not native chrome testing.
"""
import json, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, urllib.error
def req(port,method,path,body=None):
    data=None if body is None else json.dumps(body).encode()
    q=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=data,method=method,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(q,timeout=35) as r:return json.load(r)["value"]
    except urllib.error.HTTPError as e:raise RuntimeError(e.read().decode()[:1800]) from e

def main(firefox,driver,lab):
    with tempfile.TemporaryDirectory(prefix="zone-verification-") as tmp:
        with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
        with open(pathlib.Path(tmp)/"driver.log","w") as log:proc=subprocess.Popen([driver,"--port",str(port)],stdout=log,stderr=log)
        sid=None;result={"fixture":{},"errors":[]}
        try:
            for _ in range(60):
                if proc.poll() is not None:raise RuntimeError("Driver stopped")
                try:req(port,"GET","/status");break
                except Exception:time.sleep(.1)
            ses=req(port,"POST","/session",{"capabilities":{"alwaysMatch":{"browserName":"firefox","moz:firefoxOptions":{"binary":firefox,"args":["-headless"],"prefs":{"browser.startup.page":0,"browser.tabs.warnOnClose":False}}}}})
            sid=ses["sessionId"];result["version"]=ses["capabilities"].get("browserVersion")
            def call(m,p,b=None):return req(port,m,"/session/"+sid+p,b)
            def page_async(source):
                # Inject into page realm so module lexical state is available; return via mutation observer.
                script="""const done=arguments[arguments.length-1],root=document.documentElement;
root.removeAttribute('data-qa-result');const obs=new MutationObserver(()=>{const v=root.dataset.qaResult;if(v){obs.disconnect();done(JSON.parse(v))}});
obs.observe(root,{attributes:true,attributeFilter:['data-qa-result']});
const node=document.createElement('script');node.textContent=arguments[0];root.append(node);node.remove();"""
                code="(async()=>{try{const v=await(async()=>{"+source+"})();document.documentElement.dataset.qaResult=JSON.stringify(v)}catch(e){document.documentElement.dataset.qaResult=JSON.stringify({error:String(e)})}})()"
                return call("POST","/execute/async",{"script":script,"args":[code]})
            call("POST","/timeouts",{"script":30000})
            call("POST","/url",{"url":pathlib.Path(lab).resolve().as_uri()})
            for width,height in [(1280,900),(500,840)]:
                call("POST","/window/rect",{"width":width,"height":height})
                result["fixture"][str(width)]=page_async(r"""
const choose=(id,v)=>{$(id).value=v;$(id).dispatchEvent(new Event('input'))};
let cases=0, failures=[];
for(const preset of Object.keys(E.layouts))for(const j of E.junctions)for(const count of [3,6,12])for(const mode of ['light','dark']){
choose('preset',preset);choose('junction',j);choose('count',count);choose('mode',mode);cases++;
const good=$('error').hidden&&document.querySelectorAll('.zone svg').length===3&&document.documentElement.scrollWidth<=innerWidth+1&&Array.from(document.querySelectorAll('.zone svg')).every(s=>s.getBoundingClientRect().width>0);
if(!good)failures.push({preset,j,count,mode});
}
choose('count',3);choose('preset','opposing');const before=engine;choose('mode','dark');const paletteCacheReused=before===engine;
$('states').children[0].click();const selectionWorks=selected===0&&$('states').children[0].getAttribute('aria-pressed')==='true';
choose('output','separate');const separateWorks=lastSvg===E.render(lastFrame,palettes.Index.dark,{batched:false});choose('output','merged');
return {viewport:[innerWidth,innerHeight],cases,failures,paletteCacheReused,selectionWorks,separateWorks};
""")
            result["raster"]=page_async(r"""
async function pixels(svg){const img=new Image();img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);await img.decode();const c=document.createElement('canvas');c.width=720;c.height=116;const cx=c.getContext('2d',{willReadFrequently:true});cx.drawImage(img,0,0);return cx.getImageData(0,0,720,116).data}
let samples=0, maxDiffering=0, maxMean=0, worst=null;
for(const [name,[activeAnchor,inactiveAnchor]] of Object.entries(E.layouts))for(const junction of E.junctions){
const f=E.compile({activeAnchor,inactiveAnchor,junction,width:720,count:3}).frame(1);
const p=palettes.Index.light;const a=await pixels(E.render(f,p,{batched:false})),b=await pixels(E.render(f,p));
let changed=0,sum=0;for(let k=0;k<a.length;k+=4){let max=0;for(let j=0;j<3;j++){let d=Math.abs(a[k+j]-b[k+j]);max=Math.max(max,d);sum+=d}if(max>2)changed++}
const frac=changed/(720*116),mean=sum/(720*116*3);if(frac>maxDiffering){maxDiffering=frac;worst={name,junction,changed,mean}}maxMean=Math.max(maxMean,mean);samples++;
}
return {samples,maxDifferingFraction:maxDiffering,maxMeanAbsoluteChannelDifference:maxMean,worst,note:'Pixel delta after actual SVG image decoding in Firefox; threshold >2 channel values. Antialiasing can differ. Not a paint timing benchmark.'};
""")
        except Exception as e:result["errors"].append(str(e))
        finally:
            if sid:
                try:req(port,"DELETE","/session/"+sid)
                except Exception:pass
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
        print(json.dumps(result))
        return bool(result["errors"] or len(result["fixture"])!=2 or any(v.get("error") or v.get("failures") or not all(v.get(k) for k in ["paletteCacheReused","selectionWorks","separateWorks"]) for v in result["fixture"].values()) or result.get("raster",{}).get("error") or result.get("raster",{}).get("samples")!=35)
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
