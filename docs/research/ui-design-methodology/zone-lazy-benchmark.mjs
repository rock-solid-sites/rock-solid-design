import assert from 'node:assert/strict';
import {performance} from 'node:perf_hooks';
import {pathToFileURL} from 'node:url';
import {createZoneEngine as lazy} from './zone-engine.mjs';
// Download eager baseline from commit 511f5b6c8deeebadf58fe5167fc4377707900b5c,
// save locally as eager.mjs, then node zone-lazy-benchmark.mjs ./eager.mjs.
const {createZoneEngine:eager}=await import(pathToFileURL(process.argv[2]||'./eager.mjs'));
const E=eager(),L=lazy();let equivalent=0;
for(const [activeAnchor,inactiveAnchor] of Object.values(E.layouts))for(const junction of E.junctions)for(const [width,count] of [[360,3],[720,8],[1440,12],[3840,48]]){
const c={width,count,activeAnchor,inactiveAnchor,junction};const a=E.compile(c),b=L.compile(c);for(let i=0;i<count;i++){assert.deepEqual(a.frame(i),b.frame(i));equivalent++}
}
function bench(c,states,n=1000){const samples=[[],[]];let checksum=[0,0];for(let warm=0;warm<2;warm++)for(const eng of [E,L])for(let i=0;i<100;i++){const x=eng.compile(c);for(let j=0;j<states;j++)x.frame(j)}
for(let r=0;r<7;r++)for(const k of (r%2?[1,0]:[0,1])){const eng=[E,L][k],t=performance.now();for(let i=0;i<n;i++){const x=eng.compile(c);for(let j=0;j<states;j++)checksum[k]+=x.frame(j).upper.fill.length}samples[k].push(performance.now()-t)}
assert.equal(checksum[0],checksum[1]);return samples.map(s=>+s.sort((a,b)=>a-b)[3].toFixed(3))}
const results=[];for(const [width,count] of [[720,3],[1440,12],[3840,48]])for(const states of [1,Math.min(4,count)]){const c={width,count,activeAnchor:'lower',inactiveAnchor:'upper',junction:'flare'};const [eagerMs,lazyMs]=bench(c,states);results.push({count,states,eagerMs,lazyMs,speedup:+(eagerMs/lazyMs).toFixed(2)})}
console.log(JSON.stringify({node:process.version,equivalent,iterationsPerRound:1000,rounds:7,results},null,2))
