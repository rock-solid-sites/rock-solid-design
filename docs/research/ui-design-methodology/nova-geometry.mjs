// v0.3 experimental native geometry adapter for Nova. No dependencies.
// Input: lab v0.2 grammar object. Output: optional userChrome CSS.
// Does not reposition tabs, hide controls, change hit areas or style websites.
// Native orientation and focus behavior are intentionally preserved.
export function novaCSS(g){
  const ids=["join","island","rail","shingle","editorial","enamel"];
  if(!ids.includes(g.id)||!Number.isFinite(g.geometry.radius)||g.geometry.radius<0||g.geometry.radius>24) throw Error("Invalid grammar");
  const r=g.geometry.radius;
  const radius=g.id==="join"?r+"px "+r+"px 0 0":r+"px";
  const shape={
    join:"border-block-end: 0 !important; border-radius: "+radius+" !important;",
    island:"border-radius: "+radius+" !important;",
    rail:"border-radius: 0 !important;",
    shingle:"border-radius: 0 !important; clip-path: polygon(0 100%, 8px 0, calc(100% - 8px) 0, 100% 100%) !important;",
    editorial:"border-radius: 0 !important;",
    enamel:"border-radius: "+radius+" !important;"
  }[g.id];
  // Do not alter focus outlines, group indicators, close buttons or tab hit regions.
  // Only normal selected backgrounds are given the additional decorative state mark.
  const mark={
    join:"inset 0 3px currentColor",
    island:"inset 0 0 0 2px currentColor",
    rail:"inset 0 -3px currentColor",
    shingle:"inset 0 3px currentColor",
    editorial:"inset 0 -2px currentColor",
    enamel:"inset 0 1px rgb(255 255 255 / .5), inset 0 -3px rgb(0 0 0 / .35)"
  }[g.id];
  const editor=g.id==="editorial"?"font-family: Georgia, serif !important;":"";
  return [
    "/* Experimental Nova geometry, not a supported Mozilla theme API. Use in a separate profile first. */",
    "@-moz-document url(\"chrome://browser/content/browser.xhtml\") {",
    "  .tabbrowser-tab .tab-background { "+shape+" }",
    "  .tabbrowser-tab[selected]:not([multiselected]) .tab-background { box-shadow: "+mark+" !important; }",
    "  .tabbrowser-tab .tab-label { "+editor+" }",
    "  #urlbar, #urlbar-background, #searchbar { border-radius: "+r+"px !important; }",
    "}",
    ""
  ].join("\n");
}
