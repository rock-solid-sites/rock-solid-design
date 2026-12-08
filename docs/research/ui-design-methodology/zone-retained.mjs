export const createRetainedZone=function createRetainedZone(E,mount){
 const ns="http://www.w3.org/2000/svg",doc=mount.ownerDocument;
 const make=(name,attrs={},parent)=>{const e=doc.createElementNS(ns,name);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(parent)parent.append(e);return e};
 const set=(e,k,v)=>{v=String(v);if(e.getAttribute(k)!==v)e.setAttribute(k,v)};
 const ink=role=>`var(--z-${role})`;
 const n=x=>String(Math.round(x*100)/100), xy=(x,y)=>n(x)+" "+n(y);
 const names=["Research","References","Notes","Archive","Sources","Drafts"];
 let svg,base,upper,lower,uTrace,lTrace,loose,indicator,labels,plus,field,fieldText,nav,menu,prevFrame,prevPalette;
 function init(f){
  svg=make("svg",{xmlns:ns,viewBox:`0 0 ${f.g.width} 116`,width:f.g.width,height:116,"font-family":"system-ui,sans-serif"});
  base=make("rect",{width:f.g.width,height:116,fill:ink("zone")},svg);
  upper=make("path",{fill:ink("upper")},svg);lower=make("path",{fill:ink("lower")},svg);
  const trace={fill:"none",stroke:ink("seam"),"stroke-width":"1.2","stroke-linejoin":"round"};
  uTrace=make("path",trace,svg);lTrace=make("path",trace,svg);
  loose=f.loose.map(()=>make("path",{},svg));
  indicator=make("path",{fill:"none",stroke:ink("marker"),"stroke-width":"2.5","stroke-linecap":"round"},svg);
  labels=f.g.tabs.map(()=>make("text",{"text-anchor":"middle"},svg));
  plus=make("path",{stroke:ink("zoneText"),"stroke-width":"1.5",fill:"none"},svg);
  field=make("rect",{x:96,y:79,height:28,rx:5,fill:ink("field")},svg);
  fieldText=make("text",{x:108,y:97,"font-size":12,fill:ink("fieldText")},svg);fieldText.textContent="example.com/research";
  nav=make("path",{d:"M23 85l-8 8 8 8m-8-8h20m14 0h19m-7-8 8 8-8 8",fill:"none",stroke:ink("lowerText"),"stroke-width":"1.7"},svg);
  menu=make("path",{fill:"none",stroke:ink("lowerText"),"stroke-width":"1.5"},svg);
  mount.replaceChildren(svg);prevFrame=prevPalette=null;
 }
 function update(f,p){
  const {g,states,selected}=f;
  if(!svg||svg.parentNode!==mount||labels.length!==g.count||loose.length!==f.loose.length)init(f);
  const newGeometry=prevFrame?.g!==g;
  if(prevFrame!==f){
   set(upper,"d",f.upper.fill);set(lower,"d",f.lower.fill);set(uTrace,"d",f.upper.edge);set(lTrace,"d",f.lower.edge);
   f.loose.forEach((v,i)=>{set(loose[i],"d",v.d);set(loose[i],"fill",ink(v.active?"selected":"loose"))});
   const anchor=states[selected],y=anchor==="upper"?g.upper+g.depth-4:anchor==="lower"?g.lower-g.depth+4:g.upper+7;
   const t=g.tabs[selected];set(indicator,"d","M"+xy(t.x+6,y)+"L"+xy(t.x+t.w-6,y));
   const dirty=newGeometry?g.tabs.map((_,i)=>i):[...new Set([prevFrame.selected,selected])];
   for(const i of dirty){const v=g.tabs[i],a=states[i],label=labels[i];
    const role=a==="upper"?"upperText":a==="lower"?"lowerText":i===selected?"selectedText":"looseText";
    const yy=a==="upper"?g.upper+g.depth/2:a==="lower"?g.lower-g.depth/2:(g.upper+g.lower)/2;
    set(label,"x",n(v.x+v.w/2));set(label,"y",n(yy+4));set(label,"fill",ink(role));set(label,"font-size",g.count>8?9:12);set(label,"font-weight",i===selected?650:400);
    const text=v.w<65?names[i%6].slice(0,1):names[i%6];if(label.textContent!==text)label.textContent=text;
   }
   if(newGeometry){set(svg,"viewBox",`0 0 ${g.width} 116`);set(svg,"width",g.width);set(base,"width",g.width);set(plus,"d","M"+n(g.width-22)+" 39v14m-7-7h14");set(field,"width",g.width-145);set(menu,"d","M"+n(g.width-30)+" 85h15m-15 8h15m-15 8h15")}
  }
  if(prevPalette!==p){for(const [k,v] of Object.entries(p))if(svg.style.getPropertyValue("--z-"+k)!==v)svg.style.setProperty("--z-"+k,v)}
  if(prevFrame!==f||prevPalette!==p){const v=E.marker(p,states[selected]);if(svg.style.getPropertyValue("--z-marker")!==v)svg.style.setProperty("--z-marker",v)}
  prevFrame=f;prevPalette=p;return svg;
 }
 return {update};
};
