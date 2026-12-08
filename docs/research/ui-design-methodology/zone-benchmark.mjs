import {createZoneEngine,palettes} from './zone-engine.mjs';
import assert from 'node:assert/strict';
import {performance} from 'node:perf_hooks';
import {gzipSync} from 'node:zlib';
import {writeFileSync} from 'node:fs';
const E=createZoneEngine();
const palette=palettes.Index.light;
function verify(f){
 const {g,states,selected,parts,upper,lower}=f;
 if(states.length!==g.count||states[selected]!==g.activeAnchor)return false;
 for(const anchor of ['upper','lower']){
   const list=parts[anchor];
   if(!list.every((p,i)=>p.left>=0&&p.right<=g.width&&p.left<p.right&&(!i||list[i-1].right<p.left)&&p.y===(anchor==='upper'?g.upper:g.lower)))return false;
 }
 return upper.edge.startsWith('M0 '+g.upper)&&upper.edge.endsWith('L'+g.width+' '+g.upper)&&lower.edge.startsWith('M0 '+g.lower)&&lower.edge.endsWith('L'+g.width+' '+g.lower);
}
const red=E.compile({}).frame(1);assert.equal(verify({...red,upper:{...red.upper,edge:'M0 0'}}),false);
const invalid=[{count:0},{width:200,count:50},{radius:-1},{activeAnchor:'bogus'},{junction:'bogus'},{depth:48}];for(const g of invalid)assert.throws(()=>E.compile(g));
let cases=0,renderCases=0,contrastChecks=0;
const configs=[];
for(const [activeAnchor,inactiveAnchor] of Object.values(E.layouts))for(const junction of E.junctions)for(const width of [360,720,1440])for(const count of [1,3,8]){
 if((width-52)/count-12<24)continue;
 const c={width,count,activeAnchor,inactiveAnchor,junction,radius:10,gap:12,depth:36};configs.push(c);const compiled=E.compile(c);
 for(let selected=0;selected<count;selected++){
  const actual=compiled.frame(selected),expected=E.uncached(c,selected);
  assert.deepEqual(actual,expected);assert(verify(actual));assert.strictEqual(compiled.frame(selected),actual);
  for(const family of Object.values(palettes))for(const p of Object.values(family)){
   for(const [fg,bg] of [['upperText','upper'],['lowerText','lower'],['looseText','loose'],['selectedText','selected'],['zoneText','zone'],['fieldText','field']]){assert(E.contrast(p[fg],p[bg])>=4.5,fg+'/'+bg);contrastChecks++}
   const anchor=actual.states[selected],fill=anchor==='upper'?p.upper:anchor==='lower'?p.lower:p.selected;
   assert(E.contrast(E.marker(p,anchor),fill)>=3);contrastChecks++;
   const svg=E.render(actual,p);assert(!/NaN|Infinity|undefined/.test(svg));assert.equal(svg,E.render(expected,p));renderCases++;
  }
  cases++;
 }
}
const many=E.compile({width:4096,count:80});for(let i=0;i<80;i++)many.frame(i);assert(many.cache.size<=16);
const median=a=>a.sort((x,y)=>x-y)[Math.floor(a.length/2)];
function trial(fn,n=3000){let checksum=0;for(let i=0;i<500;i++)checksum+=fn(i);const times=[];for(let round=0;round<7;round++){const start=performance.now();for(let i=0;i<n;i++)checksum+=fn(i);times.push(performance.now()-start)}return {ms:+median(times).toFixed(3),iterations:n,checksum}}
const benches=[];
for(const [width,count] of [[720,3],[1440,12],[3840,48]]){
 const c={width,count,activeAnchor:'lower',inactiveAnchor:'upper',junction:'flare',gap:12};const pre=E.compile(c);
 // A tab-switching working set of four states; identical selection sequence for both paths.
 const states=Math.min(count,4);for(let i=0;i<states;i++)pre.frame(i);
 const direct=trial(i=>E.uncached(c,i%states).upper.fill.length);
 const cached=trial(i=>pre.frame(i%states).upper.fill.length);
 assert.equal(direct.checksum,cached.checksum);
 const fullDirect=trial(i=>E.render(E.uncached(c,i%states),palette).length);
 const fullCached=trial(i=>E.render(pre.frame(i%states),palette).length);
 assert.equal(fullDirect.checksum,fullCached.checksum);
 const cold=trial(i=>E.compile(c).frame(i%states).upper.fill.length,1000);
 const f=pre.frame(1%count),individual=E.render(f,palette,{batched:false}),merged=E.render(f,palette);
 const countNodes=s=>(s.match(/<(?:path|rect|text)\b/g)||[]).length;
 benches.push({count,width,direct,cached,fullDirect,fullCached,cold,individual:{bytes:Buffer.byteLength(individual),gzip:gzipSync(individual).length,elements:countNodes(individual)},merged:{bytes:Buffer.byteLength(merged),gzip:gzipSync(merged).length,elements:countNodes(merged)}});
 if(process.argv[2]){writeFileSync(process.argv[2]+'/individual-'+count+'.svg',individual);writeFileSync(process.argv[2]+'/merged-'+count+'.svg',merged)}
}
console.log(JSON.stringify({node:process.version,platform:process.platform,arch:process.arch,cases,renderCases,contrastChecks,invalidInputs:invalid.length,negativeSeamTest:true,cacheLimit:16,benchmarks:benches,note:'7 timed rounds per measurement; median, 500 warmup iterations; CPU construction/serialization only, not browser paint; outputs are same geometry but raster equivalence must be tested separately.'},null,2));
