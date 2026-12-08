export const createZoneEngine=function zoneEngine(){
const anchors=["upper","lower","none","both"], junctions=["square","rounded","flare","step","slope"];
const layouts={opposing:["lower","upper"],reverse:["upper","lower"],classic:["lower","none"],hanging:["upper","none"],rail:["lower","lower"],bridge:["both","upper"],floating:["none","none"]};
const n=x=>String(Math.round(x*100)/100);
const xy=(x,y)=>n(x)+" "+n(y);
const L=(x,y)=>"L"+xy(x,y);
const Q=(a,b,c,d)=>"Q"+xy(a,b)+" "+xy(c,d);
function geometry({width=720,count=3,depth=36,gap=12,radius=8,junction="flare",activeAnchor="lower",inactiveAnchor="upper"}={}){
 if(!Number.isFinite(width)||width<200||width>4096||!Number.isInteger(count)||count<1||count>100||!Number.isFinite(depth)||depth<24||depth>40||!Number.isFinite(gap)||gap<2||!Number.isFinite(radius)||radius<0||!anchors.includes(activeAnchor)||!anchors.includes(inactiveAnchor)||!junctions.includes(junction))throw RangeError("Unsupported zone parameters");
 const start=8,end=width-44,slot=(end-start)/count,tw=slot-gap;
 if(tw<24)throw RangeError("Insufficient width for tab targets: use overflow instead");
 const r=Math.min(radius,depth/3,tw/4,(gap-1)/2);
 const upper=22,lower=70;
 const tabs=Array.from({length:count},(_,i)=>({x:start+i*slot+gap/2,w:tw}));
 return {width,count,depth,gap,radius:r,junction,activeAnchor,inactiveAnchor,upper,lower,tabs};
}
function profile(g,t,anchor){
 const dir=anchor==="upper"?1:-1, y=anchor==="upper"?g.upper:g.lower, d=g.depth*dir,r=g.radius,x=t.x,w=t.w,z=y+d;
 let left=x,right=x+w,edge;
 switch(g.junction){
 case "square":edge=L(x,z)+L(x+w,z)+L(x+w,y);break;
 case "rounded":edge=L(x,z-dir*r)+Q(x,z,x+r,z)+L(x+w-r,z)+Q(x+w,z,x+w,z-dir*r)+L(x+w,y);break;
 case "flare":left=x-r;right=x+w+r;edge=Q(x,y,x,y+dir*r)+L(x,z-dir*r)+Q(x,z,x+r,z)+L(x+w-r,z)+Q(x+w,z,x+w,z-dir*r)+L(x+w,y+dir*r)+Q(x+w,y,x+w+r,y);break;
 case "step":left=x-r;right=x+w+r;edge=L(x-r,y+dir*r)+L(x,y+dir*r)+L(x,z)+L(x+w,z)+L(x+w,y+dir*r)+L(x+w+r,y+dir*r)+L(x+w+r,y);break;
 case "slope":edge=L(x+r,z)+L(x+w-r,z)+L(x+w,y);break;
 }
 return {left,right,y,edge,closed:"M"+xy(left,y)+edge+"Z"};
}
function free(g,t,anchor){const y=anchor==="both"?g.upper:(g.upper+g.lower-g.depth)/2;const h=anchor==="both"?g.lower-g.upper:g.depth;return "M"+xy(t.x,y)+L(t.x+t.w,y)+L(t.x+t.w,y+h)+L(t.x,y+h)+"Z"}
function contour(g,profiles,anchor){const y=anchor==="upper"?g.upper:g.lower;const far=anchor==="upper"?0:116;let edge="M"+xy(0,y);for(const p of profiles)edge+=L(p.left,y)+p.edge;edge+=L(g.width,y);return {edge,fill:edge+L(g.width,far)+L(0,far)+"Z"}}
function compile(config){
 const g=geometry(config);
 const pre=g.tabs.map(()=>Object.create(null));
 const cache=new Map();
 function frame(selected){
  if(!Number.isInteger(selected)||selected<0||selected>=g.count)throw RangeError("Invalid selected tab");
  if(cache.has(selected))return cache.get(selected);
  const upper=[],lower=[],loose=[];
  const states=g.tabs.map((t,i)=>{const anchor=i===selected?g.activeAnchor:g.inactiveAnchor;const p=pre[i][anchor]??(pre[i][anchor]=(anchor==="upper"||anchor==="lower")?profile(g,t,anchor):free(g,t,anchor));if(anchor==="upper")upper.push(p);else if(anchor==="lower")lower.push(p);else loose.push({d:p,active:i===selected});return anchor});
  const result={g,selected,states,upper:contour(g,upper,"upper"),lower:contour(g,lower,"lower"),loose,parts:{upper,lower}};
  // Bounded by 16 states and visible tab count; never includes palette or user-provided text.
  if(cache.size>=16)cache.delete(cache.keys().next().value);
  cache.set(selected,result);return result;
 }
 return {g,frame,cache};
}
function uncached(config,selected){const g=geometry(config);const upper=[],lower=[],loose=[];const states=g.tabs.map((t,i)=>{const anchor=i===selected?g.activeAnchor:g.inactiveAnchor;if(anchor==="upper")upper.push(profile(g,t,"upper"));else if(anchor==="lower")lower.push(profile(g,t,"lower"));else loose.push({d:free(g,t,anchor),active:i===selected});return anchor});return {g,selected,states,upper:contour(g,upper,"upper"),lower:contour(g,lower,"lower"),loose,parts:{upper,lower}}}
function esc(t){return String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&apos;"}[c]))}
function luminance(hex){const v=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]}
function contrast(a,b){const l=luminance(a),r=luminance(b);return (Math.max(l,r)+.05)/(Math.min(l,r)+.05)}
function marker(p,anchor){const fill=anchor==="upper"?p.upper:anchor==="lower"?p.lower:p.selected;return contrast(p.mark,fill)>=3?p.mark:contrast("#111111",fill)>=3?"#111111":"#ffffff"}
function render(frame,p,{batched=true,labels=true}={}){
 const {g,states,selected,upper,lower,loose,parts}=frame;
 const path=(d,fill,extra="")=>'<path d="'+d+'" fill="'+fill+'"'+extra+'/>';
 const trace=(d)=>path(d,"none",' stroke="'+p.seam+'" stroke-width="1.2" stroke-linejoin="round"');
 const upperFill=batched?path(upper.fill,p.upper):'<rect width="'+g.width+'" height="'+g.upper+'" fill="'+p.upper+'"/>'+parts.upper.map(q=>path(q.closed,p.upper)).join("");
 const lowerFill=batched?path(lower.fill,p.lower):'<rect y="'+g.lower+'" width="'+g.width+'" height="'+(116-g.lower)+'" fill="'+p.lower+'"/>'+parts.lower.map(q=>path(q.closed,p.lower)).join("");
 const shapeMarkup=upperFill+lowerFill+trace(upper.edge)+trace(lower.edge)+loose.map(x=>path(x.d,x.active?p.selected:p.loose)).join("");
 const markY=states[selected]==="upper"?g.upper+g.depth-4:states[selected]==="lower"?g.lower-g.depth+4:g.upper+7;
 const t=g.tabs[selected];
 const indicator=path("M"+xy(t.x+6,markY)+L(t.x+t.w-6,markY),"none",' stroke="'+marker(p,states[selected])+'" stroke-width="2.5" stroke-linecap="round"');
 const labelMarkup=labels?g.tabs.map((v,i)=>{const anchor=states[i];const fill=anchor==="upper"?p.upperText:anchor==="lower"?p.lowerText:i===selected?p.selectedText:p.looseText;const yy=anchor==="upper"?g.upper+g.depth/2:anchor==="lower"?g.lower-g.depth/2:(g.upper+g.lower)/2;const label=["Research","References","Notes","Archive","Sources","Drafts"][i%6];return '<text x="'+n(v.x+v.w/2)+'" y="'+n(yy+4)+'" fill="'+fill+'" text-anchor="middle" font-size="'+(g.count>8?9:12)+'" font-weight="'+(i===selected?650:400)+'">'+esc(v.w<65?label.slice(0,1):label)+'</text>'}).join(""):"";
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+g.width+' 116" width="'+g.width+'" height="116" font-family="system-ui,sans-serif"><rect width="'+g.width+'" height="116" fill="'+p.zone+'"/>'+shapeMarkup+indicator+labelMarkup+'<path d="M'+n(g.width-22)+' 39v14m-7-7h14" stroke="'+p.zoneText+'" stroke-width="1.5" fill="none"/><rect x="96" y="79" width="'+(g.width-145)+'" height="28" rx="5" fill="'+p.field+'"/><text x="108" y="97" font-size="12" fill="'+p.fieldText+'">example.com/research</text><path d="M23 85l-8 8 8 8m-8-8h20m14 0h19m-7-8 8 8-8 8" fill="none" stroke="'+p.lowerText+'" stroke-width="1.7"/><path d="M'+n(g.width-30)+' 85h15m-15 8h15m-15 8h15" fill="none" stroke="'+p.lowerText+'" stroke-width="1.5"/></svg>';
}
return {geometry,profile,compile,uncached,render,layouts,anchors,junctions,contrast,marker};
};
export const palettes={
  "Index": {
    "light": {
      "upper": "#30231e",
      "lower": "#f4ead5",
      "zone": "#c1ac91",
      "selected": "#fff8e9",
      "loose": "#e3d6bb",
      "upperText": "#fff8e9",
      "lowerText": "#30231e",
      "selectedText": "#30231e",
      "looseText": "#30231e",
      "zoneText": "#30231e",
      "field": "#fffdf5",
      "fieldText": "#30231e",
      "seam": "#8c304a",
      "mark": "#8c304a"
    },
    "dark": {
      "upper": "#2b2120",
      "lower": "#594339",
      "zone": "#8a6759",
      "selected": "#594339",
      "loose": "#44332d",
      "upperText": "#f8e6c9",
      "lowerText": "#f8e6c9",
      "selectedText": "#f8e6c9",
      "looseText": "#f8e6c9",
      "zoneText": "#ffffff",
      "field": "#211b19",
      "fieldText": "#f8e6c9",
      "seam": "#ffb5c5",
      "mark": "#ffb5c5"
    }
  },
  "Switchboard": {
    "light": {
      "upper": "#273943",
      "lower": "#e1e6e6",
      "zone": "#a6b8bc",
      "selected": "#eef1ed",
      "loose": "#c7cfd0",
      "upperText": "#f9fbfa",
      "lowerText": "#202d34",
      "selectedText": "#202d34",
      "looseText": "#202d34",
      "zoneText": "#202d34",
      "field": "#f9fbfa",
      "fieldText": "#202d34",
      "seam": "#8a4400",
      "mark": "#8a4400"
    },
    "dark": {
      "upper": "#11181c",
      "lower": "#3d5059",
      "zone": "#72838b",
      "selected": "#3d5059",
      "loose": "#26343a",
      "upperText": "#eaf3f4",
      "lowerText": "#eaf3f4",
      "selectedText": "#eaf3f4",
      "looseText": "#eaf3f4",
      "zoneText": "#11181c",
      "field": "#121b20",
      "fieldText": "#eaf3f4",
      "seam": "#ffc46a",
      "mark": "#ffc46a"
    }
  },
  "Register": {
    "light": {
      "upper": "#1f315a",
      "lower": "#f6e9cf",
      "zone": "#bdc7d3",
      "selected": "#a43b2b",
      "loose": "#1f315a",
      "upperText": "#fff8e9",
      "lowerText": "#202c42",
      "selectedText": "#ffffff",
      "looseText": "#ffffff",
      "zoneText": "#1f315a",
      "field": "#fff8e9",
      "fieldText": "#202c42",
      "seam": "#a43b2b",
      "mark": "#a43b2b"
    },
    "dark": {
      "upper": "#111d36",
      "lower": "#26314b",
      "zone": "#7c8da4",
      "selected": "#ae422d",
      "loose": "#26314b",
      "upperText": "#f8eedb",
      "lowerText": "#f8eedb",
      "selectedText": "#ffffff",
      "looseText": "#f8eedb",
      "zoneText": "#111d36",
      "field": "#10192c",
      "fieldText": "#f8eedb",
      "seam": "#fff0bd",
      "mark": "#fff0bd"
    }
  }
};
