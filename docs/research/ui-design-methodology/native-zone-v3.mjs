// v0.3 experiment: state-local negative space and direction-preserving shear.
// Existing v0.2 adapter remains independent. Static CSS only.
import {nativeZoneV2,nativeZoneManifest} from "./native-zone-v2.mjs";
import {palettes} from "./zone-engine.mjs";
const base='#TabsToolbar #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([multiselected]):not([movingtab]):not(tab-group .tabbrowser-tab):not(tab-split-view-wrapper .tabbrowser-tab)';
const ordinary='#TabsToolbar:not(:has(tab-group, tab-split-view-wrapper, .tabbrowser-tab[multiselected], .tabbrowser-tab[movingtab]))';
const active=ordinary+' #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab[visuallyselected]';
export function nativeZoneV3({world="Index",topology="opposing",junction=world==="Register"?"parallel":"flare",space="distributed",direction="right",shear=12,pocket=7,radius=4,mode="both"}={}){
 if(!palettes[world]||!["distributed","pocket"].includes(space)||!["left","right"].includes(direction)||!Number.isInteger(shear)||shear<2||shear>14||!Number.isInteger(pocket)||pocket<2||pocket>10||!["both","light","dark"].includes(mode)||space==="pocket"&&topology!=="opposing")throw RangeError("Unsupported v3 parameters");
 const parallel=junction==="parallel",original=nativeZoneV2({world,topology,junction:parallel?"rounded":junction,radius,mode});
 const k="min("+shear+"px, 20%)",end="calc(100% - "+k+")";
 const clip=direction==="right"?"polygon("+k+" 0,100% 0,"+end+" 100%,0 100%)":"polygon(0 0,"+end+" 0,100% 100%,"+k+" 100%)";
 function extra(p){
  const r=[];
  if(parallel)r.push(base+"[visuallyselected] .tab-background, "+base+":not([visuallyselected]) .tab-background { border-radius: 0 !important; clip-path: "+clip+" !important; }");
  if(space==="pocket"){
   // The host remains continuous except in the selected tab's existing stack.
   // Disable this topology when grouped/multiselected/split/moving tabs are present;
   // those combinations retain the previously verified distributed fallback.
   r.push(ordinary+" { background: "+p.upper+" !important; color: "+p.upperText+" !important; --toolbarbutton-icon-fill: "+p.upperText+"; }");
   r.push(active+" .tab-stack { background: linear-gradient(to bottom, "+p.upper+" 0 12px, "+p.zone+" 12px 100%) !important; }");
   r.push(active+" .tab-background { margin-inline: "+pocket+"px !important; }");
  }
  return r.join("\n");
 }
 const f=palettes[world],rules=mode==="both"?extra(f.light)+"\n@media (prefers-color-scheme: dark) {\n"+extra(f.dark)+"\n}":extra(f[mode]);
 return original+"\n/* State-local space and direction-preserving shear. */\n@-moz-document url(\"chrome://browser/content/browser.xhtml\") {\n@media not -moz-pref(\"sidebar.verticalTabs\") {\n@media (forced-colors: none) {\n"+rules+"\n}\n}\n}\n";
}
export {nativeZoneManifest};
