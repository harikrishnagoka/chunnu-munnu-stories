// Cast, animals, props and places for the magic-object stories, in the same bold-outline style as toon.js.
const man=(o)=>({H:1,skin:'#a5673f',dark:'#895130',hair:'#17100e',top:'#f4efe2',topd:'#d6cfbd',leg:'#f3ead6',legd:'#d8cbb0',kind:'man',style:'oil',mus:1,brow:O,...o});
Object.assign(CAST,{
 chinni:{H:.84,skin:'#b5713f',dark:'#985a31',hair:'#1c1412',top:'#ef4f8b',topd:'#c9356d',leg:'#ef4f8b',legd:'#c9356d',kind:'girl',style:'tails'},
 ramu:{H:.94,skin:'#8f5430',dark:'#774324',hair:'#17100e',top:'#54b36a',topd:'#3b9150',leg:'#7a6a50',legd:'#5f523d',kind:'kid',style:'curl'},
 amma:{H:1.08,skin:'#b5713f',dark:'#985a31',hair:'#1c1412',top:'#e2a51e',topd:'#b98412',leg:'#c8325c',legd:'#9c2246',kind:'saree',style:'bun',brow:O},
 devi:{H:1.14,skin:'#d08f5e',dark:'#b27547',hair:'#1c1412',top:'#1fa3b5',topd:'#157f8e',leg:'#46c9dc',legd:'#2ba5b8',kind:'saree',style:'bun',brow:O,crown:1},
 trader:man({H:1.1,skin:'#a9683f',dark:'#8c5231',top:'#7b2a8f',topd:'#5e1f6e',style:'turban',tcol:'#f0a21c',belly:1,towel:'#ffcf3d'}),
 thief:man({H:1.02,skin:'#94592f',dark:'#7a4724',top:'#3b3f4a',topd:'#2a2d38',leg:'#59607a',legd:'#454b62',style:'turban',tcol:'#6a4aa0',towel:'#6a4aa0',mask:1}),
 sage:man({H:1.08,hair:'#f1efe9',top:'#ee7a1a',topd:'#c95f0c',leg:'#ee7a1a',legd:'#c95f0c',style:'topknot',mcol:'#f1efe9',brow:'#cfcac0',beard:150,towel:'#c94a12',tilak:1}),
 king:man({H:1.16,skin:'#b06f41',dark:'#935732',top:'#a3202c',topd:'#7c1520',leg:'#e8b22a',legd:'#c08f17',belly:1,crown:1,towel:'#e8b22a'}),
 poor:man({H:1.0,skin:'#94592f',dark:'#7a4724',hair:'#e2dfda',top:'#9a8a72',topd:'#7d6e58',leg:'#b5a68c',legd:'#978870',style:'bald',mcol:'#e2dfda',brow:'#c9c4bb',beard:60,towel:'#7d6e58',patch:1}),
 teacher:man({H:1.08,top:'#8fc3e8',topd:'#6aa3cc',leg:'#4a4f63',legd:'#373b4c',glasses:1,towel:'#8fc3e8'}),
 guard:man({H:1.14,skin:'#94592f',dark:'#7a4724',top:'#d9822b',topd:'#b3661a',style:'turban',tcol:'#2f6f4a',belly:1,towel:'#5a3a1c'}),
 cook:man({H:1.08,top:'#fdfdfa',topd:'#d5dbe0',leg:'#dfe8f2',legd:'#b9c6d6',style:'cap',belly:1,towel:'#2a66b0'}),
 nanna:man({H:1.08})});
{const hf=hairFront,hd=head;
 hairFront=function(c){const h=c.hair;
  if(c.style==='topknot')return C(0,-168,34,h)+P('M-26 -146 H26','none',9,'#c94a12')+P('M-116 10 Q-130 -132 0 -142 Q130 -132 116 10 Q104 -66 60 -86 Q0 -104 -60 -86 Q-104 -66 -116 10Z',h);
  if(c.style==='bald')return [-1,1].map(q=>P(`M${q*96} -72 Q${q*146} -50 ${q*122} 22 Q${q*108} 6 ${q*106} -30Z`,h,5)).join('')+P('M-50 -112 Q-20 -124 10 -118','none',6,'#ffffff55');
  if(c.style==='cap')return P('M-112 -62 Q-176 -178 -72 -186 Q-40 -236 20 -200 Q110 -230 120 -160 Q160 -110 112 -62Z','#fdfdfa')+P('M-116 -78 Q0 -112 116 -78 L112 -44 Q0 -80 -112 -44Z','#e4ebf2');
  return hf(c)};
 head=function(c,p){let s=hd(c,p);
  if(c.mask)s+='';
  if(c.tilak)s+=P('M-10 -104 V-66 M10 -104 V-66','none',7,'#fff')+P('M0 -104 V-64','none',7,'#d3202e');
  if(c.beard){const b=c.beard,o=p.open||0;s+=P(`M-104 30 Q-92 78 -46 ${100+o*20} Q0 ${116+o*30} 46 ${100+o*20} Q92 78 104 30 Q124 ${90+b*.4} ${30} ${106+b} Q0 ${120+b} -30 ${106+b} Q-124 ${90+b*.4} -104 30Z`,c.hair)+P(`M-30 ${128+b*.2} Q-26 ${120+b*.6} -14 ${110+b*.8} M30 ${128+b*.2} Q26 ${120+b*.6} 14 ${110+b*.8}`,'none',4,'#c9c4bb')}
  if(c.crown)s+=P('M-104 -84 L-118 -178 L-66 -136 L-40 -214 L0 -148 L40 -214 L66 -136 L118 -178 L104 -84 Q0 -122 -104 -84Z','#ffcf3d')+P('M-104 -84 Q0 -122 104 -84 L102 -66 Q0 -102 -102 -66Z','#e8a31e',5)+C(0,-126,13,'#e4342b',4)+C(-64,-114,9,'#2f8fe0',4)+C(64,-114,9,'#2f8fe0',4);
  return s}}
// ---- animals. facing right, feet at y=0. p:{emo,open,walk,blink,look}
function eyes2(x,y,r,gap,p,c){let [op,pu,ba,bh]=EMO[p.emo||'happy'];const lk=p.look||[0,0];let s='';[-1,1].forEach(q=>{const X=x+q*gap;
  if(p.blink||op<.05)s+=P(`M${X-r*.8} ${y+4} Q${X} ${y+(op<.05?-r:r*.7)} ${X+r*.8} ${y+4}`,'none',7);
  else{s+=C(X,y,r*Math.max(1,op),'#fff',5)+C(X+lk[0]*r*.4,y+lk[1]*r*.4,r*.33*pu,'#150c0a',0)+C(X+lk[0]*r*.4+3,y-4,r*.11,'#fff',0);if(op<.8)s+=P(`M${X-r} ${y-1} A${r} ${r} 0 0 1 ${X+r} ${y-1}Z`,c,5)}
  if(['angry','sad','worry','shock'].includes(p.emo))s+=`<g transform="translate(${X} ${y-r-12+bh*.3}) rotate(${-q*ba})">${P(`M${-r*.7} 2 Q0 -8 ${r*.7} 2`,'none',8)}</g>`});return s}
const BEAST={
 cow:{b:'#fdf7ea',d:'#d8c9ad',spot:'#8a4f28',L:300,h:150,leg:120,hr:80,horn:1,ear:'#e9b9a0',mz:'#f2b8a4',bell:1},
 calf:{b:'#c98a56',d:'#a86d3c',spot:'#f6e3c6',L:190,h:105,leg:90,hr:66,ear:'#e9b9a0',mz:'#f7d9bf',bell:1},
 goat:{b:'#efe6d6',d:'#cbbfa9',spot:'#6b4a2f',L:180,h:100,leg:92,hr:60,horn:2,ear:'#e9b9a0',mz:'#fff6e8',goatee:1},
 dog:{b:'#d8924a',d:'#b5732f',spot:'#fff1da',L:150,h:84,leg:66,hr:66,flop:'#8a4f28',mz:'#fff1da',tailup:1},
 donkey:{b:'#9aa0a8',d:'#777d86',spot:null,L:230,h:125,leg:120,hr:76,long:'#e9b9c0',mz:'#e9e4da',mane:'#4a4d55',teeth:1},
 lion:{b:'#f0b03c',d:'#cc8a1c',spot:null,L:270,h:140,leg:104,hr:92,lion:'#a8541c',mz:'#ffe7b8',tuft:1}};
function beast(k,p={}){const c=BEAST[k],w=p.walk||0,top=-c.leg-c.h,L=c.L,x0=-L/2;let s=`<ellipse cx="0" cy="2" rx="${L*.62}" ry="15" fill="#000" opacity=".22"/>`;
 const leg=(x,o,col)=>limb([[x,-c.leg-10],[x+o*8,-c.leg*.5],[x+o*30,-12]],c.leg*.2+6,col)+P(`M${x+o*30-18} 0 q0 -22 20 -22 q22 0 22 22Z`,'#5a3a28',5);
 s+=leg(x0+L*.2,-w,c.d)+leg(x0+L*.8,w,c.d);
 s+=c.tailup?P(`M${x0+6} ${top+36} q-60 -20 -46 -80`,'none',26)+P(`M${x0+6} ${top+36} q-60 -20 -46 -80`,'none',14,c.b):P(`M${x0+6} ${top+30} q-52 20 -44 ${c.h*.8}`,'none',18)+P(`M${x0+6} ${top+30} q-52 20 -44 ${c.h*.8}`,'none',8,c.b)+C(x0-38,top+34+c.h*.8,16,c.lion||c.mane||'#4a2c18',5);
 s+=P(`M${x0} ${top+c.h*.55} Q${x0-6} ${top} ${x0+L*.2} ${top+4} H${x0+L*.8} Q${x0+L+8} ${top} ${x0+L} ${top+c.h*.6} Q${x0+L} ${top+c.h+8} ${x0+L*.8} ${top+c.h} H${x0+L*.2} Q${x0} ${top+c.h+8} ${x0} ${top+c.h*.55}Z`,c.b);
 if(c.spot)s+=P(`M${x0+L*.22} ${top+8} q${L*.16} -4 ${L*.14} ${c.h*.34} q-${L*.12} ${c.h*.24} -${L*.2} 0Z`,c.spot,0)+EL(x0+L*.62,top+c.h*.62,L*.1,c.h*.18,c.spot,0);
 s+=leg(x0+L*.1,w,c.b)+leg(x0+L*.9,-w,c.b);
 const hx=x0+L+c.hr*.35,hy=top-c.hr*.35+(p.hy||0),r=c.hr;let h='';
 if(c.lion)h+=[...Array(13)].map((_,i)=>C(Math.cos(i*.483)*r*1.12,Math.sin(i*.483)*r*1.12,r*.42,c.lion)).join('')+C(0,0,r*1.14,c.lion,0);
 if(c.mane)h+=P(`M-${r*.7} ${r*.9} Q-${r*1.4} -${r*.2} -${r*.3} -${r*1.25} L${r*.2} -${r*.9} Q-${r*.4} 0 -${r*.4} ${r*.9}Z`,c.mane);
 if(c.long)h+=[-1,1].map(q=>EL(q*r*.5,-r*1.45,r*.24,r*.72,c.b,6,q*12)+EL(q*r*.5,-r*1.42,r*.11,r*.5,c.long,0,q*12)).join('');
 else if(c.flop)h+='';else h+=[-1,1].map(q=>EL(q*r*1.12,-r*.3,r*.42,r*.22,c.lion?c.b:c.b,6,q*-18)+EL(q*r*1.12,-r*.3,r*.24,r*.1,c.ear||'#e9b9a0',0,q*-18)).join('');
 if(c.horn)h+=[-1,1].map(q=>P(`M${q*r*.5} -${r*.8} Q${q*r*(c.horn===1?1.1:.7)} -${r*1.1} ${q*r*(c.horn===1?.8:.95)} -${r*1.65} Q${q*r*.5} -${r*1.35} ${q*r*.2} -${r*.9}Z`,'#e6d3a8')).join('');
 h+=P(`M-${r} -${r*.2} Q-${r} -${r} 0 -${r} Q${r} -${r} ${r} -${r*.2} Q${r*1.02} ${r*.9} 0 ${r*1.05} Q-${r*1.02} ${r*.9} -${r} -${r*.2}Z`,c.b);
 if(c.flop)h+=[-1,1].map(q=>P(`M${q*r*.7} -${r*.85} Q${q*r*1.6} -${r*.8} ${q*r*1.3} ${r*.5} Q${q*r*.9} ${r*.5} ${q*r*.85} -${r*.3}Z`,c.flop)).join('');
 h+=EL(0,r*.58,r*.66,r*.46,c.mz,5)+(c.lion||c.flop?P(`M-16 ${r*.32} h32 l-16 18Z`,'#3a2018',4):C(-r*.24,r*.42,5,O,0)+C(r*.24,r*.42,5,O,0));
 h+=eyes2(0,-r*.22,r*.36,r*.4,p,c.d)+mouth(EMO[p.emo||'happy'][4],0,r*.72,r/150,p.open);
 if(c.teeth&&p.open==null)h+=R(-13,r*.74,13,20,'#fff',3,4)+R(0,r*.74,13,20,'#fff',3,4);
 if(c.goatee)h+=P(`M-14 ${r*1.0} Q0 ${r*1.75} 14 ${r*1.0}Z`,'#fff',5);
 if(p.tear)h+=[-1,1].map(q=>P(`M${q*r*.62} ${r*.1} q-10 18 0 24 q10 -6 0 -24Z`,'#7fd4ff',4)).join('');
 s+=(c.bell?P(`M${hx-r*.8} ${hy+r*1.02} Q${hx} ${hy+r*1.4} ${hx+r*.6} ${hy+r}`,'none',12,'#c81f2b')+C(hx,hy+r*1.36,14,'#ffcf3d',5):'');
 return s+G(hx,hy,1,h,1,p.tilt||0)}
const FOWL={parrot:{b:'#46c26b',d:'#2f9e52',bk:'#e4342b',s:.8,ring:'#e4342b',tail:1},crow:{b:'#5b5674',d:'#454059',bk:'#8f8aa6',s:.85},hen:{b:'#fff3e0',d:'#e3c9a2',bk:'#ffb12e',s:1,comb:1},duck:{b:'#ffe14a',d:'#e7bd22',bk:'#ff8a1e',s:.95,flat:1},sparrow:{b:'#b9875a',d:'#8f6238',bk:'#6b4a2f',s:.62,ch:'#f6e3c6'},owl:{b:'#9a6b42',d:'#76502f',bk:'#ffb12e',s:1,owl:1,ch:'#f0d9b0'}};
function fowl(k,p={},t=0){const c=FOWL[k],f=p.fly?Math.sin(t*20):0;let s=p.fly?'':`<ellipse cx="0" cy="2" rx="70" ry="10" fill="#000" opacity=".2"/>`;
 s+=[-1,1].map(q=>P(`M${q*20} -44 L${q*20+(p.walk||0)*q*16} -4 m-14 4 l14 -8 l14 8`,'none',8,'#d9822b')).join('');
 s+=c.tail?P('M-54 -84 L-150 -30 L-128 -62 L-160 -62 L-60 -120Z',c.d):P('M-58 -84 L-128 -118 L-116 -84 L-134 -66 L-60 -56Z',c.d);
 s+=EL(0,-98,74,66,c.b)+(c.ch?EL(14,-84,44,44,c.ch,0):'')+C(18,-184,60,c.b)+R(-34,-168,92,34,c.b,0,0);
 if(c.owl)s+=[-1,1].map(q=>P(`M${18+q*30} -232 L${18+q*58} -272 L${18+q*56} -210Z`,c.b)).join('')+C(-6,-188,30,c.ch,0)+C(42,-188,30,c.ch,0);
 if(c.comb)s+=[0,1,2].map(i=>C(-6+i*24,-248+Math.abs(i-1)*8,16,'#e4342b',5)).join('')+EL(46,-142,10,18,'#e4342b',4);
 if(c.ring)s+=P('M-34 -150 Q16 -124 66 -150','none',9,c.ring);
 s+=eyes2(18,-190,c.owl?27:22,c.owl?25:22,p,c.d);const o=(p.open||0)*26;
 s+=c.flat?P(`M14 -164 Q70 -178 92 -156 Q60 -146 14 -152Z`,c.bk,5)+(o>3?P(`M18 -152 Q56 -146 78 ${-150+o} Q40 ${-140+o} 18 -148Z`,c.bk,5):''):P(`M4 -166 Q22 -176 40 -166 L${c.owl?22:58} -146Z`,c.bk,5)+(o>3?P(`M10 -156 L${c.owl?22:46} ${-146+o} L36 -156Z`,c.bk,5):'');
 s+=p.fly?P(`M-10 -120 Q-60 ${-130-100*f} -120 ${-120-110*f} Q-70 -70 0 -84Z`,c.d):P('M-34 -128 Q-78 -92 -54 -46 Q-6 -52 14 -92 Q0 -128 -34 -128Z',c.d);
 if(p.tear)s+=P('M56 -168 q-8 16 0 20 q9 -5 0 -20Z','#7fd4ff',3);
 return G(0,0,c.s,s)}
const CRIT=k=>BEAST[k]?'beast':FOWL[k]?'fowl':'person';
const HT=k=>BEAST[k]?BEAST[k].leg+BEAST[k].h+BEAST[k].hr*1.3:FOWL[k]?250*FOWL[k].s:(['kid','girl'].includes(CAST[k].kind)?480:CAST[k].kind==='saree'?570:590)*CAST[k].H;
// ---- props: base at (0,0), pixel size for scale 1
const gold='#ffcf3d',goldd='#e8a31e';
const laddu=(x,y,r=26)=>C(x,y,r,'#f7a325',5)+C(x-7,y-6,3,'#c9730f',0)+C(x+8,y+3,3,'#c9730f',0)+C(x-1,y+11,3,'#fff1b0',0);
const chestOf=(a,b,j)=>R(-150,-120,300,120,a,8)+P('M-150 -116 Q-150 -210 0 -210 Q150 -210 150 -116Z',b)+[-100,100].map(x=>R(x-14,-196,28,194,gold,4,5)).join('')+R(-30,-142,60,56,gold,8)+C(0,-116,11,j,4);
const PR={
 pot:()=>P('M-58 0 Q-128 -44 -118 -104 Q-104 -168 -58 -178 L-78 -208 H78 L58 -178 Q104 -168 118 -104 Q128 -44 58 0Z','#c4582c')+EL(0,-208,80,17,'#6b2a14')+P('M-116 -104 Q0 -66 116 -104','none',9,'#ffe08a')+[-80,-40,0,40,80].map(x=>C(x,-130+Math.abs(x)*-.12,9,'#ffe08a',3)).join(''),
 bigpot:()=>G(0,0,2.55,PR.pot()),
 mango:()=>P('M-34 -8 Q-48 -56 -4 -66 Q46 -70 42 -28 Q36 6 0 6 Q-24 6 -34 -8Z','#ffb21f')+P('M8 -58 Q34 -46 30 -18','none',7,'#ff7a3a')+P('M0 -66 q4 -16 0 -24','none',7,'#6b4a2f')+P('M2 -82 q34 -22 48 2 q-30 16 -48 -2Z','#4aa548',5),
 coin:()=>C(0,-26,28,gold)+C(0,-26,18,'none',4,goldd)+T(0,-15,'₹',30,goldd,gold,0),
 coins:()=>[[-110,0],[-66,0],[-22,0],[22,0],[66,0],[110,0],[-88,-26],[-44,-26],[0,-26],[44,-26],[88,-26],[-60,-52],[-20,-52],[24,-52],[62,-52],[-36,-78],[4,-78],[40,-78],[-10,-102],[18,-104]].map(q=>EL(q[0],q[1]-12,30,18,gold,5)+EL(q[0],q[1]-14,18,9,'none',3,0,goldd)).join(''),
 sack:()=>P('M-96 0 Q-128 -110 -52 -168 H52 Q128 -110 96 0Z','#d9b27a')+P('M-52 -168 Q-84 -214 -40 -206 Q0 -226 40 -206 Q84 -214 52 -168Z','#c99c5e')+P('M-56 -168 H56','none',12,'#8a4a1f')+T(0,-60,'బియ్యం',44,'#8a4a1f','#d9b27a',0),
 lamp:(t)=>P('M-84 -44 Q-70 0 0 0 Q66 0 78 -34 L112 -58 Q60 -64 0 -60 Q-60 -62 -84 -44Z',gold)+P('M-84 -44 Q-128 -60 -110 -20 Q-96 -6 -70 -18','none',9)+P(`M96 -62 Q66 -100 ${100+Math.sin(t*17)*6} ${-150-Math.sin(t*23)*10} Q134 -100 104 -62Z`,'#ff9d1e')+P('M99 -66 Q84 -92 101 -116 Q116 -90 104 -66Z','#fff1a0',0),
 flute:()=>P('M-120 0 L120 0','none',26)+P('M-120 0 L120 0','none',15,'#e0a94a')+[-50,-20,10,40,70].map(x=>C(x,0,5,O,0)).join('')+P('M-100 -8 V8 M98 -8 V8','none',7,'#c81f2b'),
 mirror:(t)=>R(-13,-92,26,92,gold,8)+EL(0,-204,96,122,gold)+EL(0,-204,72,98,'#bfe9f7',5)+P('M-40 -240 L10 -286 M-44 -196 L42 -272','none',9,'#ffffffcc')+[...Array(10)].map((_,i)=>C(Math.sin(i*.628)*96,-204-Math.cos(i*.628)*122,10,i%2?'#e4342b':'#2f8fe0',4)).join(''),
 seedpot:()=>P('M-60 -84 H60 L44 0 H-44Z','#c4582c')+R(-70,-104,140,26,'#d96a38',6)+EL(0,-104,58,9,'#4a2c18',4),
 plant:()=>PR.seedpot()+P('M0 -104 Q10 -170 0 -240','none',20)+P('M0 -104 Q10 -170 0 -240','none',9,'#4aa548')+P('M4 -150 q-60 -40 -78 4 q44 26 78 -4Z M4 -180 q64 -40 80 6 q-46 24 -80 -6Z','#5cc24e',5)+[0,1,2,3,4,5,6].map(i=>C(Math.cos(i*.9)*32,-262+Math.sin(i*.9)*32,20,'#ff5a8a',5)).join('')+C(0,-262,18,gold,5),
 seed:()=>EL(0,-14,20,13,'#8a5a30',5,-20)+P('M-8 -18 q8 -6 14 0','none',3,'#fff8'),
 chalk:()=>R(-11,-78,22,78,'#fff',7,5)+P('M-3 -68 V-14','none',4,'#cfe0ee'),
 bell:()=>P('M-12 -196 q12 -26 24 0','none',12)+P('M-108 -20 Q-74 -46 -70 -116 Q-62 -184 0 -188 Q62 -184 70 -116 Q74 -46 108 -20 Q0 6 -108 -20Z',gold)+P('M-90 -34 Q0 -8 90 -34','none',6,goldd)+P('M-34 -160 Q-50 -120 -48 -72','none',10,'#fff3b0')+C(0,2,20,'#8a4a1f'),
 blanket:()=>quiltOf(-105,-110,210,110,4,2),
 quilt:()=>quiltOf(-430,-300,860,300,8,3),
 basket:()=>P('M-100 -86 H100 L74 0 H-74Z','#c98a4b')+P('M-96 -58 H96 M-88 -30 H88 M-60 -84 L-48 -4 M-20 -84 L-16 -4 M20 -84 L16 -4 M60 -84 L48 -4','none',5,'#9a6330')+R(-108,-98,216,20,'#b5763a',8),
 boat:()=>P('M-560 -170 Q-430 -118 0 -112 Q430 -118 560 -170 Q500 0 300 10 H-300 Q-500 0 -560 -170Z','#a5642f',8)+P('M-545 -128 Q0 -50 545 -128 M-505 -78 Q0 -10 505 -78','none',6,'#7a4522')+P('M-560 -170 Q-430 -118 0 -112 Q430 -118 560 -170','none',26)+P('M-560 -170 Q-430 -118 0 -112 Q430 -118 560 -170','none',14,gold)+C(-440,-90,24,'#fff')+C(-436,-90,9,O,0)+[-240,0,240].map(x=>P(`M${x} -66 l26 24 l-26 24 l-26 -24Z`,'#e4342b',5)).join(''),
 ladle:()=>P('M0 -30 V-230','none',24)+P('M0 -30 V-230','none',12,gold)+C(0,-244,16,'none',9,goldd)+P('M-44 -46 H44 Q40 4 0 4 Q-40 4 -44 -46Z',gold),
 clock:(t,o={})=>{const a=o.frozen?-.6:t*1.1;return [-1,1].map(q=>C(q*62,-218,34,gold)+P(`M${q*70} -18 L${q*92} 6`,'none',16)).join('')+C(0,-120,112,'#c8443a')+C(0,-120,88,'#fffbe8',5)+[...Array(12)].map((_,i)=>P(`M${n(Math.sin(i*.5236)*74)} ${n(-120-Math.cos(i*.5236)*74)} L${n(Math.sin(i*.5236)*82)} ${n(-120-Math.cos(i*.5236)*82)}`,'none',5)).join('')+P(`M0 -120 L${n(Math.sin(a)*64)} ${n(-120-Math.cos(a)*64)}`,'none',9)+P(`M0 -120 L${n(Math.sin(a/12+2)*42)} ${n(-120-Math.cos(a/12+2)*42)}`,'none',11,'#c81f2b')+C(0,-120,9,O,0)},
 shoes:()=>[-1,1].map(q=>G(q*42-4,0,1,P('M-34 0 Q-40 -44 -8 -44 Q8 -30 34 -28 Q62 -26 58 -58 Q76 -50 66 -18 Q58 0 40 0Z','#d3202e')+P('M-30 -10 H52','none',6,gold)+C(2,-24,7,gold,3))).join(''),
 laddus:()=>P('M-112 -16 Q0 14 112 -16 L92 8 Q0 24 -92 8Z','#cfd6dc')+[-78,-39,0,39,78].map(x=>laddu(x,-30)).join('')+[-58,-20,20,58].map(x=>laddu(x,-66)).join('')+[-36,0,36].map(x=>laddu(x,-100)).join('')+laddu(0,-134),
 plate:()=>EL(0,-8,100,18,'#cfd6dc')+EL(0,-11,70,10,'#eef3f7',4),
 roti:()=>EL(0,-14,60,20,'#e9c88f')+[-26,0,24].map((x,i)=>EL(x,-16+i*3-3,9,4,'#a8743a',0)).join(''),
 chest:()=>chestOf('#8a4a24','#a5602f','#d3202e'),goldchest:()=>chestOf('#e8a81e','#ffc62e','#b5232f'),silverchest:()=>chestOf('#aab4c0','#d3dbe4','#2f6fb8'),
 oldbox:()=>R(-82,-100,164,100,'#7a5638',5)+P('M-82 -68 H82 M-82 -34 H82 M-48 -98 V-2 M50 -98 V-2','none',5,'#4a3322')+R(-90,-116,180,24,'#8a6342',5)+P('M-70 -116 l20 22 l-8 10','none',5,'#4a3322'),
 box:()=>R(-70,-90,140,90,'#8e44ad',6)+R(-78,-104,156,24,gold,6)+P('M0 -104 V0','none',14,gold),
 axe:()=>P('M0 0 L0 -210','none',28)+P('M0 0 L0 -210','none',16,'#a5642f')+P('M-6 -208 Q70 -240 96 -186 Q92 -140 62 -120 Q50 -156 -6 -162Z','#cfd6dc'),
 firewood:()=>[[-36,-22],[0,-22],[36,-22],[-18,-54],[18,-54]].map(q=>P(`M${q[0]-90} ${q[1]+6} L${q[0]+90} ${q[1]-6}`,'none',38)+P(`M${q[0]-90} ${q[1]+6} L${q[0]+90} ${q[1]-6}`,'none',27,'#a5713f')+C(q[0]+92,q[1]-6,15,'#e2b777',5)).join('')+P('M-14 -86 Q-34 -40 -16 6','none',12,gold),
 broom:()=>P('M0 -60 L0 -260','none',22)+P('M0 -60 L0 -260','none',12,'#c98a4b')+P('M-14 -80 L-54 4 H54 L14 -80Z','#e6c56a')+P('M-26 -8 L-6 -70 M0 0 V-70 M26 -8 L6 -70','none',5,'#a98a2f'),
 cot:()=>[-300,270].map(x=>R(x,-150,30,150,'#7a4424',5)).join('')+R(-320,-140,640,34,'#a5642f',10)+P('M-306 -140 H306','none',9,'#f0dcb0')+EL(-230,-158,70,26,'#fff'),
 key:()=>P('M0 -92 V0 M0 -8 H34 M0 -34 H26','none',26)+P('M0 -92 V0 M0 -8 H34 M0 -34 H26','none',14,gold)+C(0,-126,38,gold)+C(0,-126,17,'#e4342b',5),
 stove:(t)=>P('M-130 0 V-100 Q-130 -124 -104 -124 H104 Q130 -124 130 -100 V0Z','#b5633a')+P('M-60 0 Q-60 -84 0 -84 Q60 -84 60 0Z','#3a1a10')+G(0,0,.62,PR.fire(t))+P('M-110 -124 q20 -26 44 0 M66 -124 q20 -26 44 0','#8a4526'),
 fire:(t)=>[[-52,-6],[52,-6]].map((q,i)=>P(`M-${76} ${i?-22:-4} L76 ${i?-4:-22}`,'none',30)+P(`M-76 ${i?-22:-4} L76 ${i?-4:-22}`,'none',19,'#8a5a30')).join('')+P(`M-66 -18 Q-92 -86 -40 -128 Q-34 -92 -14 ${-176-Math.sin(t*13)*18} Q30 -120 34 -${146+Math.sin(t*17)*12} Q92 -78 62 -18 Q0 4 -66 -18Z`,'#ff7a1a')+P(`M-32 -18 Q-42 -64 -6 ${-104-Math.sin(t*19)*12} Q42 -62 30 -18 Q0 -8 -32 -18Z`,'#ffe14a',0),
 stone:()=>P('M-168 0 Q-196 -76 -110 -118 Q-30 -168 66 -128 Q178 -106 170 0Z','#9a968e',7)+P('M-108 -76 q34 -30 70 -30 M40 -92 q36 4 56 30','none',7,'#c2beb6')+P('M-160 -6 Q0 -34 164 -6','none',6,'#77736b'),
 magictree:(t)=>P('M-170 0 Q-96 -30 -104 -300 Q-110 -520 -250 -640 L-196 -668 Q-90 -600 -40 -700 H46 Q92 -600 200 -676 L250 -640 Q112 -520 106 -300 Q98 -30 176 0 Q90 -26 40 0 Q0 -22 -44 0 Q-90 -26 -170 0Z','#9a6a3c',8)+P('M-70 -120 q12 -70 4 -130 M66 -100 q-10 -60 0 -120 M-40 -560 q10 40 4 80 M50 -540 q-10 40 -2 70','none',7,'#77502b')+P('M-470 -640 Q-560 -800 -390 -880 Q-360 -1040 -170 -1000 Q0 -1110 170 -1000 Q360 -1040 400 -870 Q560 -800 470 -640 Q340 -540 200 -620 Q60 -560 -40 -630 Q-220 -540 -470 -640Z','#4fb548',8)+[[-300,-760],[-120,-880],[110,-900],[300,-780],[0,-730]].map(q=>P(`M${q[0]-50} ${q[1]} q48 -46 100 0`,'none',7,'#2f8a37')).join('')+[[-370,-700],[-210,-790],[-20,-820],[190,-760],[370,-700],[80,-680],[-120,-690]].map((q,i)=>C(q[0],q[1]+Math.sin(t*2+i)*5,25,i%2?gold:'#ff6a5a',5)).join(''),
 treeface:(t,o={})=>{const e=o.open||0;return eyes2(0,-128,44,56,{emo:o.emo||'happy',blink:t%3.7<.12},'#77502b')+[-1,1].map(q=>P(`M${q*92} -196 Q${q*56} -218 ${q*22} -194`,'none',16,'#5b3a1e')).join('')+EL(0,-66,30,24,'#b5834e')+mouth('smile',0,-22,1.25,e>.05?e:null)+[-1,1].map(q=>EL(q*108,-60,22,14,'#e8906a88',0)).join('')},
 kite:(t)=>kite(0,-8,1.25,'#ff4d4d',gold,Math.sin(t*2.6)*7,1),
 moon:()=>C(0,-60,66,'#fff6cf')+C(-20,-74,10,'#e6d79a',0)+C(20,-46,14,'#e6d79a',0),
 bitter:()=>[-46,0,46].map((x,i)=>P(`M${x-60} ${-10-i*6} Q${x} ${-64-i*6} ${x+66} ${-26-i*6} Q${x+20} ${10-i*6} ${x-60} ${-10-i*6}Z`,'#5f9a2e',6)+P(`M${x-34} ${-20-i*6} q30 -20 70 -8`,'none',5,'#8fc750')).join(''),
 payasam:(t)=>P(`M-350 0 Q-400 -40 -260 -52 Q-180 ${-84-Math.sin(t*3)*6} -90 -58 Q0 ${-92+Math.sin(t*3)*6} 100 -58 Q200 ${-80-Math.sin(t*3+1)*6} 270 -50 Q400 -36 350 2 Q0 34 -350 0Z`,'#fff3d6')+[-230,-120,-20,90,190,270].map((x,i)=>EL(x,-28+(i%2)*14,15,9,i%3?'#e8a83c':'#7a3f1c',3,i*40)).join('')};
function quiltOf(x,y,w,h,a,b){const cs=['#d8382f',gold,'#2f6fa8','#3f8f5a','#e8794a','#8e44ad'];let s=R(x,y,w,h,'#fff',10,8);for(let j=0;j<b;j++)for(let i=0;i<a;i++)s+=R(x+w*i/a,y+h*j/b,w/a,h/b,cs[(i*2+j*3)%6],4,4)+C(x+w*(i+.5)/a,y+h*(j+.5)/b,Math.min(w/a,h/b)*.2,'#ffffffcc',0);return s}
// ---- places
const well=(x,y,s)=>G(x,y,s,R(-90,-90,180,90,'#b9b2a6',10)+P('M-90 -50 H90 M-40 -88 V-52 M30 -88 V-52 M-10 -48 V-4 M60 -48 V-4','none',5,'#8f897d')+EL(0,-90,92,20,'#3d4a5a')+R(-84,-260,16,174,'#8a4a1f')+R(68,-260,16,174,'#8a4a1f')+P('M-120 -250 L0 -330 L120 -250Z','#d8562f'));
const bush=(x,y,s,c='#4aa548')=>G(x,y,s,P('M-110 0 Q-150 -70 -70 -84 Q-40 -140 20 -106 Q90 -130 100 -66 Q150 -40 110 0Z',c)+P('M-50 -50 q20 -20 40 0 M20 -60 q22 -18 42 4','none',5,'#2f7a35'));
const bigtree=(x,y,s,c='#3f9a44')=>G(x,y,s,P('M-52 0 Q-20 -180 -44 -440 H44 Q22 -180 56 0Z','#7f5230',7)+P('M-14 -60 q6 -90 0 -170 M18 -120 q-4 -60 4 -110','none',6,'#5f3b20')+P('M-230 -400 Q-300 -560 -160 -600 Q-110 -740 40 -690 Q200 -720 210 -570 Q320 -500 220 -390 Q110 -320 0 -372 Q-120 -320 -230 -400Z',c,7)+P('M-130 -500 q40 -40 84 0 M20 -600 q42 -36 84 6 M60 -460 q38 -32 74 4','none',6,'#2b7434'));
const grassG=()=>tallGround('#8ccf68','#64ad49'),flowers=(l)=>l.map((q,i)=>G(q[0],q[1],.7,P('M0 0 V-34','none',7,'#2f8a37')+[0,1,2,3,4].map(k=>C(Math.cos(k*1.257)*13,-46+Math.sin(k*1.257)*13,9,['#ff5a8a','#fff','#ffcf3d'][i%3],3)).join('')+C(0,-46,7,gold,3))).join('');
const wall=(c,d,f,fd)=>`<rect x="-300" y="-1400" width="2520" height="2300" fill="${c}"/><rect x="-300" y="690" width="2520" height="140" fill="${d}"/>`+P('M-300 690 H2220','none',7)+`<rect x="-300" y="826" width="2520" height="1700" fill="${f}"/>`+P('M-300 826 H2220','none',8)+[[60,900,140],[520,960,190],[1040,900,130],[1430,980,200],[1720,900,120],[260,1040,160],[900,1060,190],[300,1240,200],[1200,1300,180],[760,1420,160]].map(q=>P(`M${q[0]} ${q[1]} h${q[2]}`,'none',6,fd)).join('');
const win=(x,y,nt)=>R(x,y,230,210,'#7a4424',8)+R(x+18,y+18,194,174,nt?'#27306b':'#9fdcf2',4,5)+(nt?C(x+150,y+70,24,'#fff6cf',0)+C(x+60,y+60,4,'#fff',0)+C(x+90,y+120,4,'#fff',0):cloud(x+110,y+110,.5))+P(`M${x+115} ${y+18} v174 M${x+18} ${y+105} h194`,'none',10,'#7a4424');
const PL={
 village:(k)=>outdoor()+tree(60,800,1.05)+house(170,800,520)+palm(770,800,.95)+well(985,806,.8)+house(1190,800,560,'#f3d08a','#6b3a80')+palm(1850,800,1.1)+tallGround('#e7b36c','#cf9650')+muggu(210,905,430)+muggu(1240,905,430)+(k?'':buntings(-20,40,980)+buntings(930,40,1010)),
 forest:()=>ext('#3fb4ec')+sky()+cloud(500,120,1)+cloud(1400,160,1.1)+P('M0 560 Q200 420 420 520 Q700 380 980 520 Q1260 400 1500 520 Q1740 430 1920 520 V860 H0Z','#6cb86a',0)+bigtree(420,800,.8,'#57ae58')+bigtree(1020,790,.72,'#57ae58')+bigtree(1540,800,.82,'#57ae58')+bigtree(90,850,1.25)+bigtree(1860,850,1.3)+grassG()+bush(300,850,1)+bush(1640,856,1.1)+bush(760,822,.7,'#58b850')+flowers([[180,960],[640,870],[1130,880],[1480,930],[1780,1000],[960,1040],[420,1050]]),
 river:(k,t)=>outdoor()+palm(140,790,1)+tree(1760,790,1)+P('M-300 770 H2220 V1000 H-300Z','#3aa7e0')+[0,1,2,3,4,5,6,7,8,9,10,11].map(i=>P(`M${((i*197+t*46)%2100)-90} ${806+(i%4)*46} q26 -16 52 0 t52 0`,'none',7,'#bfe9fb')).join('')+P('M-300 990 Q300 960 900 985 T2220 975 V2600 H-300Z','#e2c07c')+P('M-300 990 Q300 960 900 985 T2220 975','none',7),
 field:()=>outdoor()+tree(1800,800,1.05)+palm(110,800,1)+house(1180,790,380,'#f3d08a')+grassG()+[0,1,2].map(r=>[...Array(17)].map((_,i)=>P(`M${-20+i*122+r*40} ${862+r*66} q-14 -36 -28 -44 M${-20+i*122+r*40} ${862+r*66} q0 -40 2 -58 M${-20+i*122+r*40} ${862+r*66} q14 -34 30 -40`,'none',9,r%2?'#3f9a44':'#57ae3f')).join('')).join('')+P('M760 950 Q960 900 1170 950 Q1230 1010 960 1024 Q700 1010 760 950Z','#a9713f'),
 market:()=>outdoor()+house(700,800,480)+tallGround('#e7b36c','#cf9650')+G(70,840,.92,stall(0,0,560,{c:'#36a35c',stripes:['#36a35c','#fff6e2'],inside:[0,1,2,3,4,5].map(i=>G(80+i*80,-196,.95,PR.mango())).join('')+[0,1,2,3].map(i=>G(120+i*100,-270,.7,PR.basket())).join('')}))+G(1330,840,.92,stall(0,0,560,{c:'#c8442f',stripes:['#ffb12e','#fff6e2'],inside:[0,1,2].map(i=>G(120+i*160,-192,.72,PR.laddus())).join('')+[0,1,2,3].map(i=>pot(110+i*112,-300,.6)).join('')}))+buntings(-20,30,980)+buntings(930,30,1010),
 hut:(k)=>wall('#e9bf85','#b5533a','#c98f58','#a8703f')+muggu(-120,768,2200)+win(230,250,k)+R(820,300,420,20,'#8a4a1f')+[0,1,2,3].map(i=>pot(880+i*102,300,.62)).join('')+R(1480,180,250,510,'#6b3a1d',6,8)+R(1500,200,210,486,'#8a5230',4,5)+P('M1605 200 V686','none',6)+C(1585,450,9,gold,4)+C(1625,450,9,gold,4)+garland(1460,176,290,22)+garland(210,232,270,18)+EL(960,985,520,72,'#c8443a')+EL(960,985,440,54,'#ffcf3d',5)+EL(960,985,380,42,'#2f8a5a',5),
 palace:(k)=>wall('#f2cf9a','#a3202c','#d9a36a','#b98149')+[380,960,1540].map(x=>P(`M${x-150} 690 V340 Q${x-150} 190 ${x} 160 Q${x+150} 190 ${x+150} 340 V690Z`,k?'#2b2f66':'#8fd2ee',7)+(k?C(x+50,300,20,'#fff6cf',0)+C(x-60,360,4,'#fff',0)+C(x-20,270,4,'#fff',0):cloud(x,470,.8))+P(`M${x-150} 340 Q${x-150} 190 ${x} 160 Q${x+150} 190 ${x+150} 340`,'none',26)+P(`M${x-150} 340 Q${x-150} 190 ${x} 160 Q${x+150} 190 ${x+150} 340`,'none',14,gold)).join('')+[90,670,1250,1830].map(x=>R(x-46,-20,92,800,'#e0563c',4,7)+P(`M${x-20} 40 V730 M${x+18} 40 V730`,'none',7,'#b83c27')+R(x-66,760,132,66,gold,8,7)+R(x-66,-40,132,60,gold,8,7)).join('')+P('M-300 -30 H2220 V46 Q2100 130 1980 46 Q1860 130 1740 46 Q1620 130 1500 46 Q1380 130 1260 46 Q1140 130 1020 46 Q900 130 780 46 Q660 130 540 46 Q420 130 300 46 Q180 130 60 46 Q-60 130 -300 46Z','#a3202c')+P('M620 830 H1300 L1560 2500 H360Z','#b5232f',7)+P('M650 830 L420 2500 M1270 830 L1500 2500','none',12,gold),
 sky:(k,t)=>`<rect x="-300" y="-1400" width="2520" height="4000" fill="#7fd0f2"/>`+ext('#3fb4ec','#d9f4f2')+sky()+[[260,220,1.5,9],[1150,900,1.8,14],[1650,330,1.3,7],[620,640,1,18],[1500,700,.9,16],[380,980,1.6,20]].map(c=>cloud(((c[0]-t*c[3]*3)%2300+2300)%2300-150,c[1],c[2])).join('')+C(1700,130,74,'#ffe14a'),
 school:()=>wall('#cfe8d8','#3f8f7a','#d9a36a','#b98149')+R(560,150,800,440,'#8a4a1f',10,8)+R(590,180,740,380,'#1f4a3d',4,6)+T(960,270,'అ ఆ ఇ ఈ',78,'#f3f6ea','#1f4a3d',0)+P('M640 320 H1280','none',4,'#5f8a7a')+R(700,590,520,18,'#8a4a1f',4,6)+win(180,220,0)+R(1500,200,240,300,'#fff',4,7)+T(1620,300,'1 2 3',66,'#d3202e','#fff',0)+T(1620,390,'4 5 6',66,'#2f6fb8','#fff',0)+T(1620,470,'7 8 9',66,'#2f8a5a','#fff',0)};
// light: [filter for the place, tint over the place, tint opacity, filter for the cast]
const LIGHT={day:['','',0,''],inside:['','',0,''],evening:['saturate(1.1)','#ff8a3c',.24,'brightness(.97)'],night:['brightness(.55) saturate(.8)','#1c2b7a',.36,'brightness(.86) saturate(.92)'],rain:['brightness(.8) saturate(.7)','#5a7a94',.28,'brightness(.94)'],insidenight:['brightness(.6) saturate(.9)','#2a1f5a',.26,'brightness(.92)'],magic:['brightness(.78) saturate(1.05)','#7a3fd0',.3,'']};
