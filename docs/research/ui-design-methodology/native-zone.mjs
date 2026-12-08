// Original native Nova surface adapter, research v0.1. Static CSS, no browser JS.
// Scope: ordinary horizontal tabs. Native groups, split views and multiselection retain their own backgrounds.
import {palettes} from "./zone-engine.mjs";
const choices={opposing:["lower","upper"],reverse:["upper","lower"],classic:["lower","none"]};
const safe=p=>Object.values(p).every(v=>/^#[0-9a-f]{6}$/i.test(v));
export function nativeZoneCSS({world="Index",topology="opposing",radius=6,mode="both"}={}){
 const family=palettes[world],anchors=choices[topology];
 if(!family||!anchors||!Number.isInteger(radius)||radius<0||radius>10||!["both","light","dark"].includes(mode))throw RangeError("Invalid native zone configuration");
 const scope='#TabsToolbar #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([multiselected]):not([movingtab]):not(tab-group .tabbrowser-tab):not(tab-split-view-wrapper .tabbrowser-tab)';
 function rules(p){
  if(!safe(p))throw Error("Invalid palette");
  const styles=anchors.map((anchor,i)=>{
   const sel=scope+(i===0?'[visuallyselected]':':not([visuallyselected])');
   if(anchor==="none")return "";
   const top=anchor==="upper",bg=top?p.upper:p.lower,ink=top?p.upperText:p.lowerText;
   const corner=top?"0 0 "+radius+"px "+radius+"px":radius+"px "+radius+"px 0 0";
   // Preserve native tab-content, labels, icon geometry, focus rules and pointer targets.
   // Equal total block margin (12px) keeps the background's height; it is shifted within its existing 44px stack.
   return sel+" .tab-background { margin-block: "+(top?"0px 12px":"12px 0px")+" !important; border-radius: "+corner+" !important; background-color: "+bg+" !important; background-image: none !important; }\n"+sel+" .tab-content { color: "+ink+" !important; }";
  }).filter(Boolean);
  return ["#TabsToolbar { background-color: "+p.zone+" !important; background-image: linear-gradient(to bottom, "+p.upper+" 0px, "+p.upper+" 12px, "+p.zone+" 12px, "+p.zone+" 100%) !important; }",
    "#navigator-toolbox:has(#tabbrowser-tabs[orient=\"horizontal\"]) > #nav-bar { background-color: "+p.lower+" !important; background-image: none !important; color: "+p.lowerText+" !important; }",...styles].join("\n");
 }
 const css=mode==="both"?rules(family.light)+"\n@media (prefers-color-scheme: dark) {\n"+rules(family.dark)+"\n}":rules(family[mode]);
 return "/* Experimental Firefox 162 Nova, horizontal ordinary tabs only. Unsupported userChrome customization. */\n@-moz-document url(\"chrome://browser/content/browser.xhtml\") {\n@media not -moz-pref(\"sidebar.verticalTabs\") {\n"+css+"\n}\n}\n";
}
export function nativeZoneManifest(world="Index"){
 const f=palettes[world];if(!f)throw RangeError("Unknown palette");
 const theme=p=>({colors:{frame:p.zone,tab_background_text:p.zoneText,tab_selected:p.lower,tab_text:p.lowerText,toolbar:p.lower,toolbar_text:p.lowerText,toolbar_field:p.field,toolbar_field_text:p.fieldText,popup:p.lower,popup_text:p.lowerText,icons:p.lowerText}});
 return {manifest_version:2,name:"Surface topology — "+world,version:"0.1.0",theme:theme(f.light),dark_theme:theme(f.dark)};
}
