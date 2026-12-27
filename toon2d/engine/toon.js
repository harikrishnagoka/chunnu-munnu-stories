// Bold-outline 2D cartoon kit. Everything is drawn as SVG strings; a pose is plain numbers, so any value can be animated.
const O='#22120e';                                   // outline colour
const n=v=>(+v).toFixed(1);
const P=(d,f='none',w=6,s=O,x='')=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const C=(x,y,r,f,w=6,s=O)=>`<circle cx="${n(x)}" cy="${n(y)}" r="${n(r)}" fill="${f}" stroke="${s}" stroke-width="${w}"/>`;
const EL=(x,y,a,b,f,w=6,rot=0,s=O)=>`<ellipse cx="${n(x)}" cy="${n(y)}" rx="${n(a)}" ry="${n(b)}" fill="${f}" stroke="${s}" stroke-width="${w}" transform="rotate(${rot} ${n(x)} ${n(y)})"/>`;
const R=(x,y,w,h,f,r=0,sw=6,s=O)=>`<rect x="${n(x)}" y="${n(y)}" width="${n(w)}" height="${n(h)}" rx="${r}" fill="${f}" stroke="${s}" stroke-width="${sw}"/>`;
const T=(x,y,s,sz,f='#fff',st=O,sw=10,a='middle',rot=0)=>`<text x="${x}" y="${y}" font-family="LaB,TeB" font-weight="800" font-size="${sz}" text-anchor="${a}" fill="${f}" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke" transform="rotate(${rot} ${x} ${y})">${s}</text>`;
const G=(x,y,s,b,fl=1,rot=0)=>`<g transform="translate(${n(x)} ${n(y)}) scale(${s*fl} ${s}) rotate(${rot})">${b}</g>`;
const limb=(pts,w,col)=>{const d=`M${n(pts[0][0])} ${n(pts[0][1])} Q${n(pts[1][0])} ${n(pts[1][1])} ${n(pts[2][0])} ${n(pts[2][1])}`;return P(d,'none',w+11,O)+P(d,'none',w,col)};
const mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];

const CAST={
 chunnu:{H:1,skin:'#a9663a',dark:'#8d5230',hair:'#1c1412',top:'#ffc21f',topd:'#e79e0c',leg:'#d9c39a',legd:'#bfa678',kind:'kid',style:'spike'},
 munnu:{H:.86,skin:'#b5713f',dark:'#985a31',hair:'#1c1412',top:'#2f8fe0',topd:'#1f6fb8',leg:'#2b3a67',legd:'#1f2b50',kind:'kid',style:'mop',teeth:1},
 chitti:{H:.72,skin:'#9c5c35',dark:'#82492a',hair:'#1c1412',top:'#ef4f8b',topd:'#c9356d',leg:'#ef4f8b',legd:'#c9356d',kind:'girl',style:'tails'},
 ammamma:{H:1.16,skin:'#a5673f',dark:'#895130',hair:'#dcd8d2',top:'#b3202c',topd:'#8f1520',leg:'#1f8a55',legd:'#156a40',kind:'saree',style:'bun',glasses:1},
 bulle:{H:1.36,skin:'#8f5430',dark:'#774324',hair:'#17100e',top:'#7b3fa0',topd:'#5f2d80',leg:'#f3ead6',legd:'#d8cbb0',kind:'man',style:'oil',mus:1,belly:1},
 bosu:{H:1.06,skin:'#96592f',dark:'#7c4726',hair:'#17100e',top:'#ef6b2e',topd:'#c9501a',leg:'#3b6b4a',legd:'#2b5238',kind:'kid',style:'curl',belly:1}
};
const EMO={ // eye open, pupil size, brow angle, brow height, mouth
 happy:[1,1,-6,0,'smile'],laugh:[.0,1,-8,-8,'laugh'],shock:[1.28,.5,-14,-26,'scream'],sad:[.9,1.05,-22,-2,'frown'],angry:[.72,.9,24,10,'grit'],
 sly:[.5,1,12,2,'smirk'],talk:[1,1,-4,-4,'talk'],think:[.85,1,8,-6,'flat'],proud:[.55,1,-4,-8,'smile'],worry:[1.12,.7,-24,-10,'wobble']};

function mouth(m,x,y,s,op){
 if(op!=null){const h=4+op*(m==='scream'||m==='laugh'?46:34),w=m==='scream'?27:m==='laugh'?38:28,c=m==='laugh'||m==='smile'||m==='talk'?-9:m==='frown'||m==='wobble'?2:-5;return `<g transform="translate(${x} ${y}) scale(${s})">${op<.12?P(`M${-w} ${c} Q0 ${c<0?10:-8} ${w} ${c}`,'none',7):P(`M${-w} ${c} Q0 ${c-7} ${w} ${c} Q${w-3} ${n(h)} 0 ${n(h)} Q${3-w} ${n(h)} ${-w} ${c}Z`,'#6b1116',5)+(h>20?P(`M${-w+8} ${c+1} Q0 ${c-4} ${w-8} ${c+1} L${w-11} ${c+9} Q0 ${c+6} ${11-w} ${c+9}Z`,'#fff',0)+P(`M${-w*.5} ${n(h-5)} Q0 ${n(h*.45)} ${w*.5} ${n(h-5)} Q0 ${n(h+1)} ${-w*.5} ${n(h-5)}Z`,'#ef6a6a',0):'')}</g>`}
 const k=(d,f,w=5)=>P(d,f,w);let b='';
 if(m==='smile')b=k('M-30 -4 Q0 26 32 -8','none',7);
 if(m==='smirk')b=k('M-24 6 Q8 14 30 -10','none',7);
 if(m==='flat')b=k('M-18 4 L20 0','none',7);
 if(m==='frown')b=k('M-26 14 Q0 -12 28 14','none',7);
 if(m==='wobble')b=k('M-32 6 Q-20 -8 -10 6 T12 6 T32 4','none',7);
 if(m==='talk')b=k('M-26 -8 Q0 -14 28 -8 Q24 30 0 30 Q-24 28 -26 -8Z','#6b1116')+P('M-12 24 Q2 10 16 23 Q2 34 -12 24Z','#ef6a6a',0);
 if(m==='laugh')b=k('M-42 -12 Q0 -20 44 -12 Q38 48 0 48 Q-38 46 -42 -12Z','#6b1116')+P('M-35 -9 Q0 -14 37 -9 L34 5 Q0 0 -33 5Z','#fff',0)+P('M-20 40 Q2 18 24 39 Q2 52 -20 40Z','#ef6a6a',0);
 if(m==='scream')b=k('M-28 -10 Q0 -34 30 -10 Q40 58 2 62 Q-36 58 -28 -10Z','#6b1116')+P('M-18 -12 Q2 -22 20 -12 L18 0 Q0 -6 -17 0Z','#fff',0)+P('M-20 50 Q2 24 24 50 Q2 66 -20 50Z','#ef6a6a',0);
 if(m==='grit')b=k('M-34 -8 Q0 -18 34 -8 Q36 18 0 18 Q-36 18 -34 -8Z','#fff')+P('M-34 4 H34 M-18 -12 V16 M0 -14 V18 M18 -12 V16','none',3);
 return `<g transform="translate(${x} ${y}) scale(${s})">${b}</g>`;
}
function hairBack(c){
 if(c.style==='bun')return C(-92,-70,46,c.hair)+P('M-120 -78 Q-92 -100 -64 -80 M-118 -58 Q-92 -44 -66 -56','none',4,'#a9a49c');
 if(c.style==='tails')return [-1,1].map(s=>P(`M${s*92} -30 Q${s*180} -60 ${s*168} 40 Q${s*120} 40 ${s*88} 6Z`,c.hair)+C(s*98,-18,17,'#ffd23c')).join('');
 return '';
}
function hairFront(c){const h=c.hair;
 if(c.style==='spike')return P('M-112 -20 Q-128 -92 -88 -118 L-104 -158 L-56 -138 L-42 -184 L-4 -146 L30 -186 L46 -138 L92 -154 L84 -112 Q124 -88 110 -20 Q104 -78 74 -98 L56 -78 L30 -104 L2 -80 L-24 -104 L-50 -78 L-72 -98 Q-102 -78 -112 -20Z',h);
 if(c.style==='mop')return P('M-114 0 Q-142 -138 0 -148 Q142 -138 114 0 Q112 -56 96 -80 Q80 -62 58 -90 Q40 -66 14 -94 Q-8 -66 -32 -94 Q-52 -66 -74 -88 Q-106 -60 -114 0Z',h)+P('M-6 -146 Q8 -186 38 -180','none',9);
 if(c.style==='tails')return P('M-112 -6 Q-128 -130 0 -136 Q128 -130 112 -6 Q104 -64 40 -78 Q0 -84 -8 -132 Q-6 -84 -46 -74 Q-104 -62 -112 -6Z',h);
 if(c.style==='bun')return P('M-114 -4 Q-126 -132 0 -138 Q126 -132 114 -4 Q100 -74 10 -92 Q-92 -76 -114 -4Z',h)+P('M-84 -82 Q-40 -120 6 -112 M84 -78 Q50 -112 14 -110','none',4,'#a9a49c');
 if(c.style==='oil')return P('M-114 -8 Q-132 -126 -20 -140 Q124 -152 114 -8 Q104 -62 84 -76 Q10 -60 -64 -96 Q-100 -70 -114 -8Z',h)+P('M-50 -112 Q20 -92 82 -100','none',5,'#5b4a44');
 if(c.style==='turban')return [-1,1].map(q=>P(`M${q*100} -40 Q${q*134} -10 ${q*112} 34 L${q*98} -10Z`,c.hair,5)).join('')+P('M-122 -44 Q-140 -150 0 -166 Q140 -150 122 -44 Q0 -100 -122 -44Z',c.tcol||'#e8573f')+P('M-118 -66 Q0 -150 96 -138 M-96 -118 Q20 -150 118 -76 M-60 -150 Q60 -140 120 -56','none',5,'#0004');
 if(c.style==='curl')return [[-96,-50],[-86,-96],[-48,-128],[0,-140],[48,-128],[86,-96],[98,-50]].map(p=>C(p[0],p[1],34,h)).join('')+P('M-96 -56 Q0 -170 96 -56 Q60 -108 0 -110 Q-60 -108 -96 -56Z',h,0);
 return '';
}
function head(c,p){
 let [op,pu,ba,bh,mo]=EMO[p.emo||'happy'];const zz=0,lk=p.look||[0,0],m=p.mouth||mo;let s=hairBack(c);
 s+=C(-114,14,25,c.skin)+C(114,14,25,c.skin)+P('M-120 8 Q-108 14 -118 26 M120 8 Q108 14 118 26','none',4);
 const wide=c.belly?10:0;
 s+=P(`M-112 -20 Q-112 -128 0 -128 Q112 -128 112 -20 Q${120+wide} 70 ${64+wide} 104 Q0 134 ${-64-wide} 104 Q${-120-wide} 70 -112 -20Z`,c.skin);
 s+=P(`M112 -10 Q${120+wide} 70 ${64+wide} 104 Q0 134 ${-60-wide} 106 Q40 112 74 70 Q98 36 100 -20Z`,c.dark,0,O,'opacity=".6"');
 s+=hairFront(c);
 if(p.emo==='shock')s+=[-1,1].map(q=>P(`M${q*146} -78 l${q*34} -22 M${q*156} -40 l${q*40} -4`,'none',8)).join('');
 const ex=45,ey=-6,er=43; // big white eyes that nearly touch
 [-1,1].forEach(q=>{const x=q*ex;
  if(p.blink&&op>=.05)s+=P(`M${x-34} ${ey+4} Q${x} ${ey+30} ${x+34} ${ey+4}`,'none',9);
  else if(op<.05)s+=P(`M${x-32} ${ey+8} Q${x} ${ey-34} ${x+32} ${ey+8}`,'none',9);
  else{const r=er*Math.max(1,op);s+=C(x,ey,r,'#fff',6);s+=C(x+lk[0]*18-q*5,ey+lk[1]*18,13.5*pu,'#150c0a',0)+C(x+lk[0]*18-q*5+4,ey+lk[1]*18-5,4*pu,'#fff',0);
   if(op<.95){const cut=ey-r+2*r*(1-op)*.92;s+=`<clipPath id="k${p.id}${q}"><rect x="${x-60}" y="${ey-70}" width="120" height="${cut-ey+70}"/></clipPath><g clip-path="url(#k${p.id}${q})">${C(x,ey,r,c.dark,6)}</g>`+P(`M${n(x-Math.sqrt(Math.max(0,r*r-(cut-ey)**2)))} ${n(cut)} H${n(x+Math.sqrt(Math.max(0,r*r-(cut-ey)**2)))}`,'none',7)}
  }
  const by=ey-56+bh;s+=`<g transform="translate(${x} ${by}) rotate(${-q*ba})">${P('M-29 4 Q0 -14 29 4','none',c.kind==='kid'||c.kind==='man'?13:9,c.brow||(c.style==='bun'||c.style==='turban'?'#8f8a83':O))}</g>`;
 });
 if(c.glasses)s+=[-1,1].map(q=>C(q*ex,ey,49,'none',7,'#c8871c')).join('')+P(`M-94 ${ey} L-112 0 M94 ${ey} L112 0`,'none',6,'#c8871c');
 s+=P('M-13 40 Q-18 58 2 58 Q20 58 14 40','#0000',6)+P('M-10 46 Q0 60 12 46',c.dark,0);
 if(c.kind==='girl'||c.kind==='saree')s+=C(0,-68,c.kind==='saree'?10:7,'#d3202e',3);
 if(c.kind==='saree')s+=[-1,1].map(q=>C(q*116,42,9,'#ffd23c',4)).join('')+P('M-88 34 Q-80 44 -84 56 M88 34 Q80 44 84 56','none',4,c.dark);
 const my=c.mus?88:82;if(c.mus&&(m==='smile'||m==='smirk'||m==='flat'))s+=mouth(m,2,94,.7,p.open);else s+=mouth(m,2,my,c.mus?.72:.86,p.open);
 if(c.teeth&&m==='smile'&&p.open==null)s+=P('M-8 90 h20 v12 h-20Z M2 90 v12','#fff',4);
 if(c.mus)s+=P('M0 64 Q-28 52 -52 70 Q-82 84 -96 52 Q-104 92 -58 96 Q-20 96 0 78 Q20 96 58 96 Q104 92 96 52 Q82 84 52 70 Q28 52 0 64Z',c.mcol||'#17100e',4);
 if(p.tear)s+=[-1,1].map(q=>P(`M${q*70} 34 q-14 24 0 32 q14 -8 0 -32Z`,'#7fd4ff',4)).join('');
 if(p.sweat)s+=P('M92 -94 q-16 28 0 38 q18 -10 0 -38Z','#9fe0ff',4);
 return s;
}
function hand(x,y,c,k,a=0){ // k: open fist point
 let f='';if(k==='open')f=[-52,-20,12].map(d=>P(`M0 0 L0 -36`,'none',22,O,`transform="rotate(${d})"`)).join('')+P('M0 4 L30 -4','none',21,O)+[-52,-20,12].map(d=>P(`M0 0 L0 -36`,'none',12,c.skin,`transform="rotate(${d})"`)).join('')+P('M0 4 L30 -4','none',11,c.skin);
 if(k==='point')f=P('M0 0 L0 -50','none',22)+P('M0 0 L0 -50','none',12,c.skin);
 return `<g transform="translate(${n(x)} ${n(y)}) rotate(${a})">${k==='open'||k==='point'?C(0,0,20,c.skin,6)+f+C(0,2,16,c.skin,0):C(0,0,22,c.skin,6)+P('M-8 -10 Q4 -4 -4 6','none',4)}</g>`;
}
// p: {emo,look,l:[hx,hy],r:[hx,hy],le,re (elbow bend),lh,rh,lean,tilt,hy,sit,walk}
let uid=0;
function person(id,p={}){
 const c=CAST[id];p={id:'c'+(uid++),l:[-78,-150],r:[78,-150],lh:'fist',rh:'fist',...p};const kid=c.kind==='kid'||c.kind==='girl',HB=kid?-205:-300,HD=HB-120;let s='',body='';
 const sh=kid?58:74,sy=HB+34,w=p.walk||0;
 const foot=(x,y)=>P(`M${x-26} ${y} Q${x-26} ${y-26} ${x} ${y-26} Q${x+40} ${y-24} ${x+42} ${y}Z`,kid?'#c7372f':'#6d3b1f');
 if(!p.noshadow)s+=`<ellipse cx="0" cy="2" rx="${kid?100:130}" ry="16" fill="#000" opacity=".22"/>`;
 const hip=kid?-92:-120;
 if(c.kind==='kid'||c.kind==='girl'){[-1,1].forEach(q=>{const fx=q*30+q*w*36;s+=limb([[q*28,hip+6],[q*30+w*10,hip/2],[fx,-16]],20,c.skin)+foot(fx-6,0)});
  if(c.kind==='kid')s+=P(`M-58 ${hip-22} L58 ${hip-22} L62 ${hip+38} L6 ${hip+40} L0 ${hip+14} L-6 ${hip+40} L-62 ${hip+38}Z`,c.leg)+P(`M-58 ${hip+26} H-8 M8 ${hip+26} H58`,'none',4,c.legd);
  const b=c.belly?20:0;
  body=c.kind==='girl'?P(`M-44 ${HB+4} Q0 ${HB-8} 44 ${HB+4} L88 ${hip+52} Q0 ${hip+76} -88 ${hip+52}Z`,c.top)+P(`M-78 ${hip+38} Q0 ${hip+60} 78 ${hip+38}`,'none',8,'#ffd23c')
   :P(`M-54 ${HB+6} Q0 ${HB-8} 54 ${HB+6} Q${74+b} ${hip-50} ${66+b} ${hip-8} Q0 ${hip+8} ${-66-b} ${hip-8} Q${-74-b} ${hip-50} -54 ${HB+6}Z`,c.top)+P(`M54 ${HB+6} Q${74+b} ${hip-50} ${66+b} ${hip-8} Q40 ${hip} 24 ${hip} Q50 ${hip-60} 54 ${HB+6}Z`,c.topd,0);
  if(id==='chunnu')body+=P(`M0 ${hip-78} L24 ${hip-52} L0 ${hip-22} L-24 ${hip-52}Z`,'#e4342b',5)+P(`M0 ${hip-78} V${hip-22} M-24 ${hip-52} H24`,'none',3);
  if(id==='munnu')body+=C(0,hip-50,21,'#fff',5)+C(-7,hip-53,3.5,O,0)+C(7,hip-53,3.5,O,0)+P(`M-9 ${hip-44} q9 9 18 0`,'none',4);
  if(id==='bosu')body+=P(`M-72 ${hip-60} H72 M-78 ${hip-32} H78`,'none',11,'#ffe08a','style="stroke-linecap:butt"');
 }else if(c.kind==='saree'){
  s+=foot(-34,0)+foot(28,0);
  body=P(`M-64 ${HB+8} Q0 ${HB-10} 64 ${HB+8} L78 -150 L96 -18 Q0 6 -96 -18 L-78 -150Z`,c.leg)+P(`M-94 -36 Q0 -12 94 -36 L96 -18 Q0 6 -96 -18Z`,'#e0332f',5)+P('M-20 -140 Q-30 -80 -26 -34 M10 -140 Q8 -80 12 -30 M42 -140 Q52 -80 50 -34','none',4,c.legd)
   +P(`M-64 ${HB+8} Q-30 ${HB-4} -6 ${HB} L-60 -190 L-78 -180Z`,c.top)+P(`M64 ${HB+4} Q40 ${HB-8} 18 ${HB-4} L-80 -168 L-78 -128 Q0 -120 74 -176Z`,c.leg)+P(`M22 ${HB-2} L-79 -164`,'none',13)+P(`M22 ${HB-2} L-79 -164`,'none',7,'#ffcf3d');
 }else{ // man with lungi
  s+=foot(-40,0)+foot(34,0);
  body=P(`M-88 -140 L88 -140 L92 -22 Q0 -4 -92 -22Z`,c.leg)+P('M-10 -120 Q14 -70 6 -20 M40 -120 Q50 -70 46 -22','none',4,c.legd)+P('M-91 -40 Q0 -22 91 -40','none',9,'#c23a2b')
   +P(`M-74 ${HB+8} Q0 ${HB-12} 74 ${HB+8} Q130 -190 100 -128 Q0 -96 -100 -128 Q-130 -190 -74 ${HB+8}Z`,c.top)+P(`M74 ${HB+8} Q130 -190 100 -128 Q60 -114 40 -112 Q84 -190 74 ${HB+8}Z`,c.topd,0)+P(`M0 ${HB+4} V-112`,'none',5)+[0,1,2].map(i=>C(12,HB+50+i*44,5,'#ffd23c',3)).join('')
   +P(`M-58 ${HB} Q-90 -220 -72 -150 L-40 -156 Q-52 -230 -26 ${HB-2}Z`,c.towel||'#e4342b',5);
 }
 const arm=(q,h,e,hk,ha)=>{const a=[q*sh,sy],b=h,dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,el=[(a[0]+b[0])/2-q*dy/L*(e??40)*-1,(a[1]+b[1])/2+Math.abs(dx/L)*(e??40)*.9+10];const m1=mix(a,el,.55),q1=mix(mix(a,el,.42),mix(el,b,.42),.42);return limb([a,el,b],22,c.skin)+limb([a,mix(a,el,.42),q1],34,c.top)+hand(b[0],b[1],c,hk,ha||0)};
 const back=p.backArm;let la=arm(-1,p.l,p.le,p.lh,p.la),ra=arm(1,p.r,p.re,p.rh,p.ra);
 if(p.sit)s='';
 const hd=G(p.hx||0,HD+(p.hy||0)+(kid?14:6),kid?1.02:.98,head(c,p),1,p.tilt||0);
 const neck=P(`M-20 ${HB+12} V${HB-30} H20 V${HB+12}Z`,c.skin,6);
 return `<g transform="rotate(${p.lean||0})">${s}${neck}${body}${p.armsBack?la+ra:''}${hd}${p.armsBack?'':la+ra}${p.over||''}</g>`;
}
const put=(id,x,y,s,p,fl=1)=>G(x,y,s*CAST[id].H,person(id,p),fl);

// ---- props
const kite=(x,y,s,a,b,rot=0,face,tail=1)=>G(x,y,s,(!tail?'':P('M0 40 q-18 40 6 70 q20 28 -4 62','none',5)+[70,112,150].map((k,i)=>P(`M${i%2?6:-2} ${k} l-22 -12 v24Z M${i%2?6:-2} ${k} l22 -12 v24Z`,i%2?a:b,4)).join(''))+P('M0 -78 L62 -8 L0 58 L-62 -8Z',a)+P('M0 -78 L62 -8 L0 -8Z',b,0)+P('M0 58 L-62 -8 L0 -8Z',b,0)+P('M0 -78 V58 M-62 -8 Q0 -46 62 -8','none',4)+P('M0 -78 L62 -8 L0 58 L-62 -8Z','none',6)+(face?C(-17,-12,12,'#fff',4)+C(17,-12,12,'#fff',4)+C(-15,-10,4,O,0)+C(15,-10,4,O,0)+P('M-14 14 q14 14 28 0','none',4):''),1,rot);
const reel=(x,y,s,col='#ff4d6d')=>G(x,y,s,R(-9,-84,18,168,'#c98a4b',6)+R(-38,-46,76,92,col,10)+P('M-36 -28 H36 M-36 -12 H36 M-36 4 H36 M-36 20 H36','none',4,'#0003')+EL(0,-48,44,12,'#e0a463')+EL(0,48,44,12,'#e0a463'));
const pot=(x,y,s)=>G(x,y,s,P('M-40 0 Q-52 -52 -28 -62 H28 Q52 -52 40 0Z','#c4582c')+P('M-34 -62 H34','none',12)+P('M0 -64 Q-50 -120 -70 -84 M0 -64 Q-6 -140 10 -150 M0 -64 Q48 -126 72 -86','none',16)+P('M0 -64 Q-50 -120 -70 -84 M0 -64 Q-6 -140 10 -150 M0 -64 Q48 -126 72 -86','none',8,'#46a94a'));
const piggy=(x,y,s)=>G(x,y,s,P('M-56 0 Q-86 -70 0 -84 Q86 -70 56 0Z','#c4582c')+P('M-18 -66 H18','none',8)+P('M-52 -26 Q0 -8 52 -26','none',5,'#ffd9a0'));
// ---- sets, 1920x1080, ground line about y=800
const palm=(x,y,s,sw=0)=>G(x,y,s,P('M-14 0 Q6 -190 -20 -400 L12 -404 Q36 -190 20 0Z','#a5713f')+[60,120,180,240,300,350].map(k=>P(`M-8 -${k} q14 8 28 -2`,'none',4)).join('')+[[-190,-370],[-150,-470],[-30,-530],[110,-490],[170,-390],[90,-330],[-110,-320]].map((e,i)=>P(`M-4 -402 Q${e[0]*.6} ${e[1]-60} ${e[0]} ${e[1]+20} Q${e[0]*.45} ${e[1]+20} -4 -402Z`,i%2?'#3a9a45':'#4fb84f')).join('')+C(-14,-386,15,'#7a4a22',5)+C(14,-382,15,'#7a4a22',5));
const cloud=(x,y,s,f='#fff')=>G(x,y,s,P('M-120 0 Q-150 -46 -92 -56 Q-80 -110 -20 -92 Q20 -134 66 -88 Q130 -90 122 -40 Q152 0 110 0Z',f,0));
const tree=(x,y,s)=>G(x,y,s,P('M-20 0 Q-6 -90 -24 -160 H24 Q8 -90 22 0Z','#8a5a30')+P('M-150 -170 Q-190 -270 -100 -290 Q-70 -380 20 -350 Q120 -370 130 -280 Q200 -240 140 -170 Q70 -120 0 -150 Q-90 -120 -150 -170Z','#4aa548')+P('M-90 -230 q30 -30 60 0 M10 -290 q30 -26 58 4 M40 -200 q26 -22 50 2','none',5,'#2f7a35'));
const tiles=(x,y,w,h,ov=40,c1='#d8562f',c2='#b8401f')=>{let s=P(`M${x+ov*1.4} ${y} H${x+w-ov*1.4} L${x+w+ov} ${y+h} H${x-ov}Z`,c1);const N=Math.round(w/52);for(let r=1;r<4;r++)s+=P(`M${x+ov*1.4-(ov*2.4)*r/4} ${y+h*r/4} H${x+w-ov*1.4+(ov*2.4)*r/4}`,'none',4,c2);for(let i=1;i<N;i++){const a=x+ov*1.4+(w-ov*2.8)*i/N,b=x-ov+(w+ov*2)*i/N;s+=P(`M${n(a)} ${y} L${n(b)} ${y+h}`,'none',4,c2)}for(let i=0;i<N;i++){const b=x-ov+(w+ov*2)*i/N,u=(w+ov*2)/N;s+=P(`M${n(b)} ${y+h} q${n(u/2)} 20 ${n(u)} 0`,c1,5)}return s};
const muggu=(x,y,w,c='#fff')=>{let s='';for(let i=0;i<w/60;i++)s+=P(`M${x+i*60} ${y} l30 -16 l30 16 l-30 16Z`,'none',4,c)+C(x+i*60+30,y,4,c,0);return s};
const garland=(x,y,w,d=26)=>{let s=P(`M${x} ${y} Q${x+w/2} ${y+d*2} ${x+w} ${y}`,'none',5,'#2c6b2f');for(let i=0;i<=w/24;i++){const t=i*24/w;if(t>1)break;const yy=y+4*d*t*(1-t);s+=C(x+t*w,yy+4,11,i%2?'#ffb11f':'#ff7a1a',3)}return s};
const buntings=(x,y,w,d=34)=>{const cs=['#ff4d4d','#ffd23c','#36b37e','#3aa0ff','#c05cff'];let s=P(`M${x} ${y} Q${x+w/2} ${y+d*2} ${x+w} ${y}`,'none',4);const N=Math.round(w/62);for(let i=0;i<N;i++){const t=(i+.5)/N,yy=y+4*d*t*(1-t);s+=P(`M${n(x+t*w-20)} ${n(yy)} h40 l-20 40Z`,cs[i%5],4)}return s};
function house(x,y,w,col='#f6c667',door='#7b3f1d'){let s=R(x,y-300,w,300,col)+P(`M${x} ${y-54} H${x+w} V${y} H${x}Z`,'#b63a28')+muggu(x+16,y-27,w-60);
 s+=R(x+w*.40,y-236,w*.2,236,'#4f2611')+R(x+w*.40+14,y-222,w*.2-28,222,door)+P(`M${x+w*.5} ${y-222} V${y}`,'none',5)+garland(x+w*.38,y-244,w*.24,14);
 [.08,.72].forEach(k=>{s+=R(x+w*k,y-226,w*.19,124,'#3f7f8c')+P([1,2,3,4].map(i=>`M${x+w*k+w*.19*i/5} ${y-226} v124`).join(' '),'none',7,'#e9d7a8')+R(x+w*k-8,y-234,w*.19+16,14,'#8a4a1f')});
 return s+tiles(x-20,y-420,w+40,130)}
function stall(x,y,w,o){ // kite stall
 let s=R(x+16,y-430,22,430,'#8a4a1f')+R(x+w-38,y-430,22,430,'#8a4a1f')+R(x+34,y-420,w-68,270,o.back||'#ffe7b3');
 s+=(o.kites||[]).map(k=>kite(x+w*k[0],y-290+k[1],.82,k[2],k[3],k[4]||0,k[5])).join('');
 s+=o.inside||'';
 const cs=o.stripes||['#ff4d4d','#fff6e2'],N=9,u=(w+60)/N;for(let i=0;i<N;i++)s+=P(`M${n(x+u*.1+i*(w-u*.2)/N)} ${y-520} h${n((w-u*.2)/N)} L${n(x-30+(i+1)*u)} ${y-420} q${n(-u/2)} 34 ${n(-u)} 0Z`,cs[i%2]);
 s+=R(x,y-170,w,170,o.c||'#2aa198')+R(x-14,y-188,w+28,30,'#a9602c',6)+[0,1,2,3,4].map(i=>P(`M${x+w*(i+.5)/5} ${y-130} l34 42 l-34 42 l-34 -42Z`,'#ffd23c',5)+C(x+w*(i+.5)/5,y-88,11,'#e4342b',4)).join('');
 return s}
const sign=(x,y,w,h,l1,l2,c='#c81f2b',s1=64,s2=0)=>R(x-w/2,y,w,h,'#ffc93c',16,7)+R(x-w/2+12,y+12,w-24,h-24,c,10,5)+(l2?T(x,y+h*.4,l1,s1,'#fff')+T(x,y+h*.84,l2,s2||s1,'#ffe14a'):T(x,y+h*.5+s1*.3,l1,s1,'#fff'));
function sky(night){return `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1">${night?'<stop offset="0" stop-color="#1c1b4b"/><stop offset="1" stop-color="#5b4a9c"/>':'<stop offset="0" stop-color="#3fb4ec"/><stop offset="1" stop-color="#d9f4f2"/>'}</linearGradient><radialGradient id="lamp"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient><radialGradient id="vg" cx=".5" cy=".48" r=".75"><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2a0f00" stop-opacity=".38"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#sk)"/>`}
function hills(){return P('M0 640 Q220 500 480 610 Q760 470 1060 600 Q1360 480 1600 600 Q1780 540 1920 590 V860 H0Z','#9fd6a0',0)+P('M0 700 Q300 610 640 690 Q1000 610 1330 700 Q1640 620 1920 690 V860 H0Z','#6fbd6c',0)}
const ground=(c='#e7b36c',d='#cf9650')=>P('M-60 800 Q960 780 1980 800 V1260 H-60Z',c,6)+[[120,860,90],[520,1010,130],[980,880,80],[1420,1020,150],[1740,880,90],[300,940,60],[1180,960,70]].map(e=>P(`M${e[0]} ${e[1]} h${e[2]}`,'none',6,d)).join('');
const kites=l=>l.map(k=>kite(...k)).join('');
const SETS={
 street(){return sky()+cloud(300,170,1.2)+cloud(1080,120,.9)+cloud(1650,220,1.1)+hills()+tree(80,800,1.0)+palm(1840,800,1.05)+house(620,800,640)+palm(500,800,.9)
  +kites([[820,150,.6,'#ff4d4d','#ffd23c',14],[1180,220,.5,'#36b37e','#fff',-16],[450,250,.5,'#c05cff','#ffd23c',10]])+ground()+buntings(-20,40,980)+buntings(930,40,1010)},
 night(){return sky(1)+C(1560,190,70,'#fff6cf',0)+C(1530,175,64,'#312c6b',0)+[[200,120],[420,220],[700,90],[980,180],[1250,110],[1790,330],[90,330],[1360,300]].map((s,i)=>C(s[0],s[1],i%2?4:6,'#fff',0)).join('')
  +`<g style="filter:brightness(.62) saturate(.9)">${hills()+palm(1800,800,1.1)+tree(120,800,1.1)+ground('#a8794f','#8a6040')}</g>`},
 burst(a='#ff5a3c',b='#ffb12e'){let s=sky()+`<rect width="1920" height="1080" fill="${b}"/>`;for(let i=0;i<18;i++){const x=i*20*Math.PI/180,y=(i*20+10)*Math.PI/180;s+=P(`M960 560 L${n(960+2900*Math.cos(x))} ${n(560+2900*Math.sin(x))} L${n(960+2900*Math.cos(y))} ${n(560+2900*Math.sin(y))}Z`,a,0)}return s}
};
const frame=(b,cam=[960,540,1],vg=1)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"><g transform="translate(960 540) scale(${cam[2]}) translate(${-cam[0]} ${-cam[1]})">${b}</g>${vg?'<rect width="1920" height="1080" fill="url(#vg)"/>':''}</svg>`;
