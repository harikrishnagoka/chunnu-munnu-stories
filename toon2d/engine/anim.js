// Timeline, posing, cameras and drawing for FILM. draw(t) returns one SVG frame.
const ease=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},back=x=>{x=Math.max(0,Math.min(1,x));const c=1.9;return x<=0?0:1+(c+1)*(x-1)**3+c*(x-1)**2};
Object.assign(CAST,{
 k1:{H:.95,skin:'#a5673f',dark:'#895130',hair:'#1c1412',top:'#31b57b',topd:'#23905f',leg:'#31b57b',legd:'#23905f',kind:'girl',style:'tails'},
 k2:{H:1,skin:'#8f5430',dark:'#774324',hair:'#17100e',top:'#e8433f',topd:'#bd2d2b',leg:'#4a5a8a',legd:'#38466f',kind:'kid',style:'mop'},
 k3:{H:.92,skin:'#b5713f',dark:'#985a31',hair:'#1c1412',top:'#8e5bd6',topd:'#7043b3',leg:'#c9a25e',legd:'#a98546',kind:'kid',style:'curl'},
 thatha:{H:1.3,skin:'#9c5f38',dark:'#824c2a',hair:'#e8e4dd',top:'#f7f3e8',topd:'#dcd5c2',leg:'#f3ead6',legd:'#d8cbb0',kind:'man',style:'turban',mus:1,mcol:'#e8e4dd',glasses:1},
 old2:{H:1.24,skin:'#8f5430',dark:'#774324',hair:'#e8e4dd',top:'#7fb3d9',topd:'#6497bd',leg:'#f3ead6',legd:'#d8cbb0',kind:'man',style:'turban',tcol:'#ffb12e',mus:1,mcol:'#e8e4dd'},
 old3:{H:1.34,skin:'#a5673f',dark:'#895130',hair:'#e8e4dd',top:'#c9d98a',topd:'#a9ba68',leg:'#f3ead6',legd:'#d8cbb0',kind:'man',style:'turban',tcol:'#49b0a0',glasses:1}});
const isKid=id=>['kid','girl'].includes(CAST[id].kind);
const ARM={kid:{D:[82,-116,0,'fist',0],U:[142,-300,0,'open',14],HEAD:[116,-330,-60,'open',0],PT:[116,-292,30,'point',8],PTR:[176,-196,10,'point',80],GIVE:[160,-190,30,'open',60],HIP:[72,-112,70,'fist',0],CHIN:[70,-176,50,'point',-14],CHEST:[10,-140,60,'open',-70],LAP:[40,-108,50,'fist',0],NAM:[4,-160,60,'fist',0],BELLY:[30,-112,60,'open',-80]},
 man:{D:[118,-150,0,'fist',0],U:[150,-420,0,'open',14],HEAD:[126,-470,-60,'open',0],PT:[146,-370,40,'point',8],PTR:[200,-270,10,'point',80],GIVE:[190,-230,40,'open',60],HIP:[96,-160,80,'fist',0],CHIN:[92,-272,60,'point',-14],CHEST:[14,-210,70,'open',-70],LAP:[50,-140,50,'fist',0],NAM:[4,-240,70,'fist',0],BELLY:[40,-170,70,'open',-80]}};
function arms(id,a){const S=ARM[isKid(id)?'kid':'man'],[L,Q]=a.split('/'),l=S[L],r=S[Q];return {l:[-l[0],l[1]],le:l[2]||40,lh:l[3],la:-l[4],r:[r[0],r[1]],re:r[2]||40,rh:r[3],ra:r[4]}}
const crow=(x,y,s,t)=>G(x,y,s,P(`M-20 -6 Q-70 ${-70*Math.sin(t*16)} -110 ${-60*Math.sin(t*16)} Q-60 10 10 10Z`,'#2a2530')+P('M-70 0 Q-20 -40 50 -20 Q80 -40 96 -10 L128 2 L94 10 Q60 40 -10 26 L-96 26Z','#2a2530')+C(80,-10,9,'#fff',4)+C(82,-10,3,O,0)+P(`M0 0 Q-30 ${-90*Math.sin(t*16)} -70 ${-90*Math.sin(t*16)} Q-20 20 30 12Z`,'#3b3444'));
const bird=(x,y,s,t)=>G(x,y,s,P('M-60 0 Q-10 -34 44 -16 Q70 -30 80 -6 L104 0 L78 8 Q40 34 -20 22 L-80 24Z','#46c26b')+C(66,-6,8,'#fff',4)+P(`M0 0 Q-20 ${-80*Math.sin(t*18)} -56 ${-80*Math.sin(t*18)} Q-10 16 26 8Z`,'#2f9e52'));
const ant=(x,y,s,t)=>G(x,y,s,[-34,0,30].map((a,i)=>P(`M${a} -20 L${a-12+Math.sin(t*14+i)*8} 16 M${a} -20 L${a+14-Math.sin(t*14+i)*8} 16`,'none',6)).join('')+EL(-52,-34,36,26,'#7a2f1c')+EL(0,-34,24,19,'#7a2f1c')+C(44,-46,32,'#8f3a24')+C(36,-52,13,'#fff',4)+C(58,-52,13,'#fff',4)+C(38,-50,4,O,0)+C(58,-50,4,O,0)+P('M34 -30 q12 12 24 0','none',5)+P('M34 -74 q-6 -26 -22 -28 M54 -74 q8 -26 24 -26','none',5));
const bulb=(x,y,k)=>k<=0?'':G(x,y,k*1.15,[...Array(8)].map((_,i)=>P('M0 -92 V-122','none',9,'#ffd23c',`transform="rotate(${i*45} 0 -20)"`)).join('')+P('M-24 30 Q-24 6 -44 -10 Q-66 -66 0 -78 Q66 -66 44 -10 Q24 6 24 30Z','#ffe14a')+R(-22,30,44,28,'#b9bec7',6)+P('M-10 28 L-14 -10 L0 4 L14 -10 L10 28','none',5));
const paperKite=(x,y,s,rot)=>G(x,y,s,P('M0 -110 L92 -8 L0 100 L-92 -8Z','#efe9da',8)+P('M-44 -30 H40 M-58 -12 H-6 M8 -12 H58 M-54 6 H-6 M8 6 H56 M-40 24 H-4 M8 24 H40 M-22 44 H22','none',5,'#8f8a7c')+T(0,-48,'వార్తలు',30,'#5a5548','#efe9da',2)+P('M0 -110 V100 M-92 -8 Q0 -60 92 -8','none',4)+P('M0 100 q-20 40 6 80 q16 26 -8 56','none',5),1,rot);
const plan=(k,te,t)=>{const a=back(t/.3),b=back((t-1.3)/.3);const v=V();return G(v?960:560,v?170:470,a*(v?1.9:1),C(0,0,250,'#c81f2b',14)+C(0,0,214,'none',8,'#ffd23c')+T(0,-60,'ప్లాన్',110,'#fff',O,18)+T(0,140,k,230,'#ffe14a',O,26),1,-6)+(b>0?G(v?960:1290,v?900:470,b*(v?1.85:1),P('M-420 -110 Q0 -136 420 -110 L432 96 Q0 122 -428 100Z','#ff9d1e',11)+T(0,32,te,96,'#fff',O,20),1,2):'')};
const num3=(k,t,x,y)=>'';
const coins=t=>[...Array(26)].map((_,i)=>{const y=-100+((t*620+i*173)%1300);return EL(360+(i*211)%1120,y,26*Math.abs(Math.cos(t*7+i))+5,27,'#ffcf3d',6)}).join('');
// ---- sets
const ext=(top,bot)=>`<rect x="-200" y="-1400" width="2320" height="1405" fill="${top}"/>`+(bot?`<rect x="-200" y="1070" width="2320" height="1500" fill="${bot}"/>`:'');
const tallGround=(c,d)=>ground(c,d)+`<rect x="-200" y="1000" width="2320" height="1500" fill="${c}"/>`+[[200,1120,120],[700,1210,90],[1200,1130,140],[1600,1260,110],[420,1330,130],[980,1390,100],[1500,1440,150]].map(e=>P(`M${e[0]} ${e[1]} h${e[2]}`,'none',6,d)).join('');
const stallKites=[[.16,-30,'#ff4d4d','#ffd23c',-8],[.39,-20,'#3aa0ff','#fff',6,1],[.63,-34,'#36b37e','#ffd23c',-5],[.85,-20,'#c05cff','#ffb3d1',9]];
const outdoor=()=>ext('#3fb4ec')+sky()+cloud(300,170,1.2)+cloud(1080,120,.9)+cloud(1650,220,1.1)+hills();
const S2={
 street(o){return outdoor()+tree(80,800,1.0)+palm(1870,800,1.0)+house(1010,800,300)+ (o.board?'':house(330,800,560,'#f3d08a','#6b3a80'))+tallGround('#e7b36c','#cf9650')+buntings(-20,30,980)+buntings(930,30,1010)
  +(o.board?stall(170,850,820,{kites:o.reels?[]:o.one?[stallKites[1]]:stallKites,inside:o.reels?[0,1,2,3,4,5,6].map(i=>reel(260+i*106,610,.95,['#ff4d6d','#3aa0ff','#36b37e','#ffb12e','#c05cff'][i%5])).join('')+kite(330,520,.5,'#ff4d4d','#ffd23c',0,0,0)+kite(820,520,.5,'#3aa0ff','#fff',0,0,0):''})+sign(580,112,720,216,o.board[0],o.board[1],'#c81f2b',o.board[1]?80:118,100):'')
  +stall(1340,830,510,{c:'#7b3fa0',stripes:['#7b3fa0','#ffe08a'],kites:o.rival[1]?[]:[[.25,-20,'#fff','#ff4d4d',-6],[.72,-20,'#ffd23c','#3aa0ff',6]],inside:o.rival[1]?R(1374,410,442,240,'#9aa3ad')+[1,2,3,4,5].map(i=>P(`M1374 ${410+i*40} H1816`,'none',5,'#6d7680')).join(''):''})+R(1440,230,18,90,'#8a4a1f')+R(1732,230,18,90,'#8a4a1f')+sign(1595,96,430,150,o.rival[0],null,'#5f2d80',104)},
 home(){return outdoor()+palm(1830,800,1.1)+tree(90,800,1.05)+house(330,830,1240)+tallGround('#e7b36c','#cf9650')+R(560,822,800,46,'#c96a3a')+R(500,866,920,50,'#b0532a')+muggu(530,893,860)+pot(400,905,1.15)+pot(1540,905,1.15)+buntings(-20,30,980)+buntings(930,30,1010)},
 night(){return `<rect x="-200" y="-1400" width="2320" height="1405" fill="#1c1b4b"/>`+sky(1)+C(1610,170,70,'#fff6cf',0)+C(1580,155,64,'#2a2866',0)+stars()+`<g style="filter:brightness(.62) saturate(.9)">${hills()+palm(1830,800,1.1)+tree(90,800,1.1)+tallGround('#a8794f','#8a6040')}</g>`+house(330,830,1240,'#d99a4c')+R(560,822,800,46,'#c96a3a')+R(500,866,920,50,'#b0532a')+muggu(530,893,860)+`<circle cx="1230" cy="560" r="360" fill="url(#lamp)"/>`+P('M1230 420 V500','none',5)+P('M1200 500 H1260 L1272 570 H1188Z','#ffdf7e')+P('M1190 500 H1270','none',12)+piggy(470,1000,1.1)},
 nightsky(){return `<rect x="-200" y="-1400" width="2320" height="3400" fill="#1c1b4b"/>`+sky(1)+C(1400,260,120,'#fff6cf',0)+C(1350,235,108,'#312c6b',0)+stars()+[...Array(16)].map((_,i)=>C((i*331)%1900,520+(i*127)%330,4,'#fff',0)).join('')+`<g style="filter:brightness(.45)">${P('M-60 1000 Q300 860 700 960 Q1200 840 1980 980 V1300 H-60Z','#4a8a4c',0)+palm(1700,1000,.8)+palm(240,1010,.7)}</g>`},
 burst(o){const c=o.c||['#ff5a3c','#ffb12e'];return `<rect x="-200" y="-1400" width="2320" height="3900" fill="${c[1]}"/>`+SETS.burst(c[0],c[1]).replace(/<rect[^>]*>/g,'')},
 sky(){return ext('#3fb4ec','#d9f4f2')+sky()+cloud(260,260,1.5)+cloud(1100,840,1.7)+cloud(1640,300,1.3)},
 desert(){return ext('#ffb347')+sky()+`<rect x="-200" y="-100" width="2320" height="960" fill="#ffc861"/>`+C(1560,210,130,'#fff2a8',0)+C(1560,210,96,'#ffe14a',8)+P('M0 700 Q400 640 900 700 Q1400 640 1920 700 V860 H0Z','#eeb055',0)+tallGround('#e2a052','#c5853b')},
 board(){return ''},
 inside(){return `<rect x="-200" y="-1400" width="2320" height="3900" fill="#6a4a7d"/>`+sky(1).replace(/<rect[^>]*>/,'')+R(-60,-60,2040,900,'#8a63a3',0)+[0,1,2,3].map(i=>kite(260+i*470,300,1.1,['#fff','#ffd23c','#ff4d4d','#3aa0ff'][i],'#e4342b',i*7-10)).join('')+R(120,560,480,22,'#8a4a1f')+R(1320,560,480,22,'#8a4a1f')+[0,1,2].map(i=>pot(220+i*140,560,.7)+pot(1420+i*140,560,.7)).join('')+P('M-60 840 H1980 V1500 H-60Z','#c98a56')+[0,1,2,3,4,5,6].map(i=>P(`M${i*320} 842 L${i*400-240} 1300`,'none',5,'#a86d3c')).join('')},
 grass(){return ext('#3fb4ec')+sky()+cloud(400,200,1.4)+cloud(1500,260,1.2)+P('M-200 760 Q900 700 2120 760 V2400 H-200Z','#6cc25a')+[...Array(26)].map((_,i)=>P(`M${i*78} ${800+(i*97)%40} q8 -${90+(i*53)%80} 34 -${120+(i*53)%80} q-4 60 0 ${120+(i*53)%80}Z`,i%2?'#4aa545':'#58b850',5)).join('')+P('M-200 900 H2120 V2400 H-200Z','#a9713f')+C(1750,880,46,'#e4342b')+P('M1735 860 q14 -12 30 0','none',6,'#fff')},
 field(){return outdoor()+tree(1800,800,1.1)+palm(120,800,1.0)+house(1130,800,420,'#f3d08a')+tallGround('#9fd073','#7fb257')},
 treeset(){return outdoor()+house(120,800,520)+tallGround('#e7b36c','#cf9650')+G(1560,860,1.9,P('M-26 0 Q-6 -120 -40 -230 H34 Q10 -120 30 0Z','#8a5a30')+P('M-150 -210 Q-190 -330 -90 -350 Q-60 -440 30 -410 Q130 -430 140 -330 Q210 -280 150 -210 Q70 -160 0 -190 Q-90 -160 -150 -210Z','#4aa548')+P('M-90 -290 q30 -30 60 0 M10 -350 q30 -26 58 4 M60 -250 q26 -22 50 2','none',5,'#2f7a35'))+P('M1600 600 Q1600 410 1270 402','none',42)+P('M1600 600 Q1600 410 1270 402','none',29,'#8a5a30')},
 sankranti(o,t){return outdoor()+tree(60,800,1)+palm(1880,800,1)+house(620,800,620)+tallGround('#e7b36c','#cf9650')+buntings(-20,30,980)+buntings(930,30,1010)+[...Array(12)].map((_,i)=>kite(90+(i*167)%1800+Math.sin(t*1.3+i)*22,90+(i*71)%250+Math.cos(t*1.7+i)*14,.5+(i%3)*.12,KC[i%5],i%2?'#fff':'#ffd23c',Math.sin(t*2+i)*14)).join('')+muggu(160,960,1600)},
 trophy(){return `<rect x="-200" y="-1400" width="2320" height="3900" fill="#b5722f"/>`+R(-60,-60,2040,960,'#f0c987',0)+[330,620].map(y=>R(130,y,1660,30,'#8a4a1f')).join('')+[...Array(14)].map((_,i)=>G(230+(i%7)*243,i<7?330:620,1.05,P('M-46 -170 H46 Q46 -80 8 -72 V-34 H34 V0 H-34 V-34 H-8 V-72 Q-46 -80 -46 -170Z','#ffcf3d')+P('M-46 -150 q-40 0 -30 34 q8 24 40 24 M46 -150 q40 0 30 34 q-8 24 -40 24','none',8)+T(0,-110,(i+27),46,'#c81f2b','#ffcf3d',2))).join('')+R(230,700,900,170,'#c81f2b',16,9)+T(680,810,'గాలిపటాల ఛాంపియన్',86,'#ffe14a',O,16)+`<rect x="-200" y="900" width="2320" height="1600" fill="#9c5a28"/>`}
};
const stars=()=>[[200,120],[420,220],[700,90],[980,180],[1250,110],[1790,330],[90,330],[1360,300],[560,310],[1130,320]].map((s,i)=>C(s[0],s[1],i%2?4:6,'#fff',0)).join('');
// ---- posing
const DEF={x:960,y:1010,s:1.3,fl:1,a:'D/D',emo:'happy',rot:0,hop:0,shake:0,tear:0,sweat:0,hide:0,mv:.32};
let TL,SC;
function boot(tl,film){TL=tl;SC=film.scenes.map((sc,i)=>{const bs=tl.beats.filter(b=>b.shot===i),K={};
  for(const id in sc.base)K[id]=[[-1e3,{...DEF,...sc.base[id]}]];
  let o={rival:['₹50',null],...(sc.o||{})};bs.forEach(b=>{const L=sc.L[b.n];if(L.o)o={...o,...L.o};b.o=o;b.L=L;
   const add=(t,p)=>{for(const id in p){const A=K[id];if(!A)throw Error(sc.set+' '+id);A.push([t,{...A[A.length-1][1],mv:.32,...p[id]}])}};
   if(L.p)add(b.b0,L.p);(L.then||[]).forEach(q=>add(b.t0+(b.t1-b.t0)*q[0],q[1]))});return {sc,bs,K}})}
function poseAt(A,id,t){let i=0;while(i+1<A.length&&A[i+1][0]<=t)i++;const c=A[i][1],pv=A[Math.max(0,i-1)][1],dt=t-A[i][0];const k=i?back(dt/.3):1,m=i?ease(dt/c.mv):1,a=arms(id,c.a),b=arms(id,pv.a),q={...c};
 for(const f of ['l','r'])q[f]=mix(b[f],a[f],k);q.le=b.le+(a.le-b.le)*k;q.re=b.re+(a.re-b.re)*k;q.la=b.la+(a.la-b.la)*k;q.ra=b.ra+(a.ra-b.ra)*k;q.lh=a.lh;q.rh=a.rh;
 q.x=pv.x+(c.x-pv.x)*(i&&!pv.hide?m:1);q.y=pv.y+(c.y-pv.y)*(i&&!pv.hide?m:1);q.rot=pv.rot+(c.rot-pv.rot)*(i?back(dt/Math.max(.2,c.mv)):1);q.moving=i&&!pv.hide&&dt<c.mv&&Math.abs(c.x-pv.x)>40;q.sq=i&&dt<.3?Math.sin(dt/.3*Math.PI)*.05:0;q.dir=Math.sign(c.x-pv.x);return q}
const hash=s=>[...s].reduce((a,c)=>(a*31+c.charCodeAt(0))%997,7);
function actor(id,q,t,sp,env,spx,b){if(q.hide)return '';const h=hash(id),c=CAST[id],kid=isKid(id);let x=q.x,y=q.y,fl=q.fl;
 if(q.moving){fl=q.dir||fl;y-=Math.abs(Math.sin(t*13))*16}
 if(q.hop)y-=Math.abs(Math.sin(t*(7+q.hop)+h))*30*Math.min(1.3,q.hop);if(q.shake)x+=Math.sin(t*62+h)*6*q.shake;
 const br=Math.sin(t*2.6+h)*2.2;let look=q.look;if(!look){const d=spx!=null&&!sp?Math.max(-1,Math.min(1,(spx-x)/300)):0;look=[(sp?.25*Math.sin(t*.9+h):d)*(sp?1:fl),sp?0:.05]}
 const bl=(t*1.0+h*.37)%3.4<.11&&q.emo!=='laugh';
 const w=sp?Math.sin(t*8+h)*(8+env*8):Math.sin(t*2.1+h)*3,p={emo:q.emo,look,l:[q.l[0],q.l[1]+w*(sp?1:.4)],r:[q.r[0],q.r[1]-w],le:q.le,re:q.re,la:q.la,ra:q.ra,lh:q.lh,rh:q.rh,hy:br+(sp?-env*9:0),tilt:Math.sin(t*1.7+h)*1.5+(sp?Math.sin(t*5.3)*3*env:0),tear:q.tear,sweat:q.sweat,walk:q.moving?Math.sin(t*13):0,blink:bl,open:sp?env:null,noshadow:q.hang||q.hop>0&&0};
 return `<g transform="translate(${n(x)} ${n(y)}) rotate(${n(q.rot)}) scale(${n(q.s*c.H*fl*1000)/1000*(1+q.sq*.6)} ${q.s*c.H*(1-q.sq)})">${person(id,p)}</g>`}
// ---- cameras: 'w', 'c:id' close, 'm:a,b' group, [x,y,zoom]
const V=()=>window.MODE==='short';
function cam(s,P0,b){const v=V(),W=v?1080:1920,Hh=v?1920:1080;let x=960,y=540,z=1,close=0;
 const ids=typeof s==='string'&&s.includes(':')?s.slice(2).split(',').filter(i=>P0[i]):[];
 if(Array.isArray(s))[x,y,z]=s;
 else if(s[0]==='c'){const q=P0[ids[0]],k=q.s*CAST[ids[0]].H,hd=isKid(ids[0])?-290:-400;x=q.x;y=q.y+hd*k+(v?70:18)*k;z=(v?2.3:2.3)/k;close=1}
 else if(s[0]==='m'){const xs=ids.map(i=>P0[i].x),a=Math.min(...xs),e=Math.max(...xs),tall=Math.max(...ids.map(i=>P0[i].s*CAST[i].H*(isKid(i)?450:560)));x=(a+e)/2;z=Math.min(v?1.35:1.5,W/(e-a+(v?420:560)));const base=Math.max(...ids.map(i=>P0[i].y));y=base-tall*.52;if(!v){z=Math.min(z,1000/(tall+130));y-=14}}
 if(v&&(s==='w'||Array.isArray(s))){z=1080/1920*1.0;if(Array.isArray(s)){z=Math.max(.8,s[2]*.72)}else y=540}
 const hw=W/2/z,hh=Hh/2/z;if(hw<960)x=Math.max(hw,Math.min(1920-hw,x));else x=960;if(!v)y=Math.max(hh-20,Math.min(1080-hh+30,y));return [x,y,z,close]}
function draw(t){uid=0;const s=SC.find(q=>q.bs.length&&t<q.bs[q.bs.length-1].b1)||SC.filter(q=>q.bs.length).pop();let b=s.bs.find(q=>t<q.b1)||s.bs[s.bs.length-1];const L=b.L,lt=Math.max(0,t-b.t0),fr=(t-b.t0)/(b.t1-b.t0),d=b.t1-b.t0;
 const P0={};for(const id in s.K)P0[id]=poseAt(s.K[id],id,t);const spk=b.who.split('+');const fi=Math.floor((t-b.t0)*24),env=b.env?(b.env[fi]||0)*.6+(b.env[fi-1]||0)*.4:0;const spx=P0[spk[0]]?P0[spk[0]].x:null;
 let cs=L.cam||'w',cf=0;(L.cut||[]).forEach(q=>{if(fr>=q[0]){cs=q[1];cf=q[0]}});if(V()&&L.vcam)cs=L.vcam;const ct0=cf?b.t0+d*cf:b.b0,ce=cf?b.b1:(L.cut?b.t0+d*L.cut[0][0]:b.b1),pr=Math.max(0,Math.min(1,(t-ct0)/Math.max(.5,ce-ct0)));
 let set=s.sc.set,special='';if(cs==='K'||cs==='TROPHY'){special=cs;cs='w'}
 // settle camera on resting positions so it does not chase hops
 const c=cam(cs,P0,b);let z=c[2]*(1+.045*pr),x=c[0],y=c[1];
 let bg='',mid='',act='',top='';
 if(special==='TROPHY'){bg=S2.trophy();act=put('ammamma',1500,1180,1.3,{emo:'proud',...arms('ammamma','HIP/HIP'),look:[0,0]})}
 else if(special==='K'){const q=1+Math.min(1,(fr-.55)*5)*.35;bg=S2.inside();act=[0,1,2].map(i=>G(420+i*540,500,q*1.75,kite(0,0,1.2,KC[i],'#fff',i*6-6)+R(-62,-34,124,62,'#fff',8,4)+T(0,6,'చున్ను',34,'#c81f2b','#fff',2))).join('')}
 else{bg=L.bg?L.bg(lt):S2[set](b.o,t);if(L.duel)mid+=duel(L.duel===2?9:fr,t,P0);if(L.mid)mid+=L.mid(lt,d);
  const order=Object.keys(P0).sort((a,e)=>P0[a].y-P0[e].y);act=order.map(id=>actor(id,P0[id],t,spk.includes(id),env,spx,b)).join('');if(L.late&&fr>.8)act=L.late(lt)+act;if(L.top)top=L.top(lt,d);}
 const W=V()?1080:1920,H=V()?1920:1080,bl=c[3]&&!L.bg&&set!=='burst'?4.5:0;
 // whip blur on scene change
 const f0=s.bs[0].b0,wp=t-f0<.17&&f0>.5&&set!=='burst'?1-(t-f0)/.17:0;const wx=wp*wp*620;
 let out=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><defs><filter id="wb" x="-10%" width="120%"><feGaussianBlur stdDeviation="${n(wp*46+.01)} 0"/></filter></defs><g ${wp?'filter="url(#wb)"':''}><g transform="translate(${W/2+wx} ${V()?H*.5:H/2}) scale(${z}) translate(${n(-x)} ${n(-y)})"><g ${bl?`style="filter:blur(${bl}px)"`:''}>${bg}</g>${mid}${act}${top}</g></g>`;
 out+=`<defs><radialGradient id="vg2" cx=".5" cy=".48" r=".78"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2a0f00" stop-opacity=".36"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#vg2)"/>`;
 if(V())out+=`<defs><linearGradient id="bt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0a04" stop-opacity=".5"/><stop offset=".16" stop-color="#1a0a04" stop-opacity="0"/><stop offset=".68" stop-color="#1a0a04" stop-opacity="0"/><stop offset="1" stop-color="#1a0a04" stop-opacity=".72"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#bt)"/>`;
 return out+'</svg>'}
function duel(f,t,P0){const a=P0.ammamma,b=P0.bulle;const cut=f>=.84,k=cut&&f<5?(f-.84)/.16:cut?3:0;const ax=880+Math.sin(t*4)*90+(cut?0:Math.max(0,f-.5)*280),ay=250+Math.cos(t*5)*40,bx=1180+Math.sin(t*4+2)*70+k*330,by=230+Math.cos(t*4)*40+k*170;
 return (a.hide?'':P(`M${n(a.x+100)} ${n(a.y-420)} Q${n((a.x+ax)/2)} ${n(ay+260)} ${n(ax)} ${n(ay+20)}`,'none',4,'#fff'))+(cut?P(`M${n(b.x-100)} ${n(b.y-440)} q-60 60 -40 180`,'none',4,'#fff'):P(`M${n(b.x-100)} ${n(b.y-440)} Q${n((b.x+bx)/2)} ${n(by+200)} ${n(bx)} ${n(by+20)}`,'none',4,'#fff'))+kite(ax,ay,1.15,'#e4342b','#36b37e',Math.sin(t*4)*18,1)+(k<2?kite(bx,by,1.15,'#7b3fa0','#ffd23c',Math.sin(t*3)*18+k*120):'')+(cut&&k<1.2?burst(1130,260,k*.8,'#fff'):'')}
