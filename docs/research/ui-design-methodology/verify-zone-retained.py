#!/usr/bin/env python3
"""Test retained SVG equivalence and cost in an isolated Firefox profile.
Usage: python3 verify-zone-retained.py FIREFOX GECKODRIVER ZONE_LAB_HTML
Requires Firefox and geckodriver, no Python dependencies. Not native chrome testing.
"""
import json, pathlib, socket, subprocess, sys, tempfile, time, urllib.request, urllib.error
def req(port,method,path,body=None):
    data=None if body is None else json.dumps(body).encode()
    q=urllib.request.Request(f"http://127.0.0.1:{port}{path}",data=data,method=method,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(q,timeout=65) as r:return json.load(r)["value"]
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
            call("POST","/timeouts",{"script":60000})
            call("POST","/url",{"url":pathlib.Path(lab).resolve().as_uri()})
            for width,height in [(1280,900),(500,840)]:
                call("POST","/window/rect",{"width":width,"height":height})
                result["fixture"][str(width)]=page_async(r"""
const choose=(id,v)=>{$(id).value=v;$(id).dispatchEvent(new Event('input'))};
let cases=0,failures=[];
choose('output','retained');
for(const preset of Object.keys(E.layouts))for(const j of E.junctions)for(const count of [3,6,12])for(const mode of ['light','dark']){
choose('preset',preset);choose('junction',j);choose('count',count);choose('mode',mode);
choose('panelState',cases%2?'sidebar':'menu');cases++;
const good=$('error').hidden&&document.querySelectorAll('.zone svg').length===3&&document.documentElement.scrollWidth<=innerWidth+1&&Array.from(document.querySelectorAll('.zone svg')).every(s=>s.getBoundingClientRect().width>0)&&document.querySelectorAll(cases%2===0?'.spec-sidebar:not([hidden])':'.spec-popup:not([hidden])').length===3;
if(!good)failures.push({preset,j,count,mode,error:$('error').textContent});
}
choose('count',3);choose('preset','opposing');choose('mode','light');const before=engine,root=document.querySelector('.zone svg'),child=root.firstElementChild;
choose('mode','dark');const stablePalette=before===engine&&root===document.querySelector('.zone svg')&&child===root.firstElementChild;
$('states').children[0].click();const stableSelection=selected===0&&root===document.querySelector('.zone svg')&&child===root.firstElementChild;
choose('output','merged');choose('output','retained');const switchBackWorks=$('error').hidden&&document.querySelector('.zone svg')!==root;
return {viewport:[innerWidth,innerHeight],cases,failures,stablePalette,stableSelection,switchBackWorks};
""")
            result["raster"]=page_async(r"""
async function pixels(svg){const img=new Image();img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);await img.decode();const c=document.createElement('canvas');c.width=720;c.height=116;const cx=c.getContext('2d',{willReadFrequently:true});cx.drawImage(img,0,0);return cx.getImageData(0,0,720,116).data}
function diff(a,b){let changed=0,sum=0;for(let k=0;k<a.length;k+=4){let max=0;for(let j=0;j<3;j++){let d=Math.abs(a[k+j]-b[k+j]);max=Math.max(max,d);sum+=d}if(max>2)changed++}return {fraction:changed/(720*116),mean:sum/(720*116*3)}}
const mount=document.createElement('div'),r=createRetainedZone(E,mount);let samples=0,maxFraction=0,maxMean=0,worst=null;
for(const [name,[activeAnchor,inactiveAnchor]] of Object.entries(E.layouts))for(const junction of E.junctions){
const gen=E.compile({activeAnchor,inactiveAnchor,junction,width:720,count:3});
for(const [index,mode] of [[1,'light'],[1,'dark'],[2,'dark']]){
const f=gen.frame(index),p=palettes.Index[mode];
const a=await pixels(E.render(f,p)),b=await pixels(r.update(f,p).outerHTML),v=diff(a,b);
if(v.fraction>maxFraction){maxFraction=v.fraction;worst={name,junction,index,mode,...v}}maxMean=Math.max(maxMean,v.mean);samples++;
}}
const f=E.compile({}).frame(1),p=palettes.Index.light,svg=r.update(f,p),baseline=await pixels(E.render(f,p));
svg.children[1].setAttribute('d','M0 0H720V116H0Z');const negative=diff(baseline,await pixels(svg.outerHTML)).fraction;
return {samples,maxFraction,maxMean,worst,negativeControlFraction:negative};
""")
            result["benchmark"]=page_async(r"""
const mount=document.createElement('div');mount.style.cssText='position:absolute;left:0;top:0;width:1200px;background:white;z-index:9999';document.body.append(mount);
const median=a=>a.sort((x,y)=>x-y)[Math.floor(a.length/2)],results=[];
for(const [width,count] of [[720,3],[1440,12],[3840,48]]){
 const gen=E.compile({width,count,activeAnchor:'lower',inactiveAnchor:'upper',junction:'flare'}),frames=[gen.frame(0),gen.frame(1)],ps=[palettes.Index.light,palettes.Index.dark];
 for(const workload of ['palette','selection'])for(const flush of [false,true]){
 const times=[[],[]],mutations=[null,null],iterations=150,rounds=5;
 for(let round=-1;round<rounds;round++)for(const kind of (round%2===0?[0,1]:[1,0])){
 mount.replaceChildren();const r=createRetainedZone(E,mount);
 const write=i=>{const f=frames[workload==='selection'?i%2:0],p=ps[workload==='palette'?i%2:0];if(kind===0)mount.innerHTML=E.render(f,p);else r.update(f,p);if(flush){const node=mount.querySelector('text');node.getBBox();getComputedStyle(node).fill}};
 write(1);const start=performance.now();for(let i=0;i<iterations;i++)write(i);const elapsed=performance.now()-start;
 if(round>=0)times[kind].push(elapsed);
 if(round===0){const observer=new MutationObserver(()=>{});observer.observe(mount,{subtree:true,childList:true,attributes:true});for(let i=0;i<iterations;i++)write(i);const records=observer.takeRecords();observer.disconnect();mutations[kind]={attributes:records.filter(v=>v.type==='attributes').length,added:records.reduce((n,v)=>n+v.addedNodes.length,0),removed:records.reduce((n,v)=>n+v.removedNodes.length,0)};}
 }
 const a=median(times[0]),b=median(times[1]);results.push({count,workload,flush,iterations,rounds,replaceMs:a,retainedMs:b,speedup:b?a/b:null,replaceMutations:mutations[0],retainedMutations:mutations[1]});
 }}
mount.remove();return {results,note:'Synchronous main-thread update cost, with optional forced SVG geometry and style reads; neither mode establishes paint/composite latency. Alternating timed order; 1 warmup round, 5 measured rounds.'};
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
        return bool(result["errors"] or len(result["fixture"])!=2 or any(v.get("error") or v.get("failures") or not all(v.get(k) for k in ["stablePalette","stableSelection","switchBackWorks"]) for v in result["fixture"].values()) or result.get("raster",{}).get("error") or result.get("raster",{}).get("samples")!=105 or result.get("raster",{}).get("maxFraction",1)>0.0001 or result.get("raster",{}).get("negativeControlFraction",0)<0.01 or result.get("benchmark",{}).get("error") or len(result.get("benchmark",{}).get("results",[]))!=12)
if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
