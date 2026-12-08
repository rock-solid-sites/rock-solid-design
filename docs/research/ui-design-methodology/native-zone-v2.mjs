// Native zone v0.2: scoped, static paint-only surfaces. Preserves v0.1 for comparison.
import {palettes,createZoneEngine} from "./zone-engine.mjs";
import {nativeZoneManifest} from "./native-zone.mjs";
const E=createZoneEngine();
const topologies={opposing:["lower","upper"],reverse:["upper","lower"]};
const defaults={Index:"flare",Switchboard:"step",Register:"slope"};
const shapes=["rounded","flare","step","slope"];
const scope='#TabsToolbar #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([multiselected]):not([movingtab]):not(tab-group .tabbrowser-tab):not(tab-split-view-wrapper .tabbrowser-tab)';
// All profiles fit the existing background's paint envelope; no negative margins,
// no pseudo-element hit targets. Concave junctions are inward from that envelope.
function shape(anchor,junction,r){
 const y=anchor==="upper"?"0px":"100%",q=anchor==="upper"?"100%":"0px", sign=anchor==="upper"?"+":"-";
 const near="calc("+y+" "+sign+" "+r+"px)",far="calc("+q+" "+(sign==="+"?"-":"+")+" "+r+"px)";
 const R="calc(100% - "+r+"px)",R2="calc(100% - "+2*r+"px)";
 if(junction==="step")return "polygon(0 "+y+",100% "+y+",100% "+near+","+R+" "+near+","+R+" "+q+","+r+"px "+q+","+r+"px "+near+",0 "+near+")";
 if(junction==="slope")return "polygon(0 "+y+",100% "+y+","+R+" "+q+","+r+"px "+q+")";
 if(junction==="flare")return "shape(from 0 "+y+", line to 100% "+y+", curve to "+R+" "+near+" with "+R+" "+y+", line to "+R+" "+far+", curve to "+R2+" "+q+" with "+R+" "+q+", line to "+2*r+"px "+q+", curve to "+r+"px "+far+" with "+r+"px "+q+", line to "+r+"px "+near+", curve to 0 "+y+" with "+r+"px "+y+", close)";
 return "none";
}
function mark(p,bg){return E.contrast(p.mark,bg)>=3?p.mark:E.contrast("#111111",bg)>=3?"#111111":"#ffffff"}
export function nativeZoneV2({world="Index",topology="opposing",junction=defaults[world],radius=4,mode="both",seam=true}={}){
 const family=palettes[world],anchors=topologies[topology];
 if(!family||!anchors||!shapes.includes(junction)||!Number.isInteger(radius)||radius<2||radius>6||!["both","light","dark"].includes(mode)||typeof seam!=="boolean")throw RangeError("Invalid native zone v2 parameters");
 const block=p=>{
  if(!Object.values(p).every(v=>/^#[0-9a-f]{6}$/i.test(v)))throw Error("Invalid palette");
  const common="#TabsToolbar { background: linear-gradient(to bottom, "+p.upper+" 0 12px, "+p.zone+" 12px 100%) !important; }\n"+
   "#navigator-toolbox:has(#tabbrowser-tabs[orient=\"horizontal\"]) > #nav-bar { background: "+p.lower+" !important; color: "+p.lowerText+" !important; "+(seam?"border-block-start-color: "+p.lower+" !important;":"")+" }";
  return [common,...anchors.map((anchor,i)=>{
   const sel=scope+(i===0?"[visuallyselected]":":not([visuallyselected])"),up=anchor==="upper",bg=up?p.upper:p.lower,ink=up?p.upperText:p.lowerText,accent=mark(p,bg);
   const corners=up?"0 0 "+radius+"px "+radius+"px":radius+"px "+radius+"px 0 0";
   const borderMark=i===0&&seam?"box-shadow: inset 0 "+(up?"-2px":"2px")+" "+accent+" !important;":"";
   const geom=shape(anchor,junction,radius);
   return sel+" .tab-background { margin-block: "+(up?"0px 12px":"12px 0px")+" !important; background: "+bg+" !important; border-radius: "+(junction==="rounded"?corners:"0")+" !important; clip-path: "+geom+" !important; "+borderMark+" }\n"+
    sel+" .tab-content { color: "+ink+" !important; }\n"+
    sel+":hover .tab-background { background-color: color-mix(in srgb, "+bg+" 88%, "+ink+") !important; }\n"+
    sel+":focus-visible .tab-content { outline: 2px solid #ffffff !important; outline-offset: -3px !important; box-shadow: inset 0 0 0 4px #111111 !important; border-radius: 3px !important; }";
  })].join("\n");
 };
 const rules=mode==="both"?block(family.light)+"\n@media (prefers-color-scheme: dark) {\n"+block(family.dark)+"\n}":block(family[mode]);
 return "/* Experimental Nova 162; horizontal ordinary tabs; static CSS. Focus outline is on unclipped content. */\n@-moz-document url(\"chrome://browser/content/browser.xhtml\") {\n@media not -moz-pref(\"sidebar.verticalTabs\") {\n@media (forced-colors: none) {\n"+rules+"\n}\n}\n}\n";
}
export {nativeZoneManifest};
