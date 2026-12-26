// B(who, te, opts). opts: cam, cut:[[frac,cam]], p:{id:pose}, then:[[frac,{id:pose}]], fx:[[name,frac,x,y]], sfx:[[name,frac]], hold, pre, dur, s (in the Short), top:(t,d)=>svg, mid:(t,d)=>svg behind the cast
// pose: x y s fl a(arms 'L/R') emo look rot tilt hop shake tear sweat mv(seconds to move) hide
const B=(who,te,o={})=>({who,te,...o});
const KC=['#ff4d4d','#3aa0ff','#36b37e','#ffd23c','#c05cff'];
const tower=(n,x,y,s=1,wob=0)=>{let r='';for(let i=0;i<n;i++)r+=kite(x+(i%2?26:-26)*s+Math.sin(wob*5+i*.5)*i*2.4,y-i*31*s,.8*s,KC[i%5],'#fff',(i%3-1)*10+84,0,0);return r};
const board=(rows,t,o={})=>{ // chalkboard sums, rows appear one by one
 let s=`<rect x="-400" y="-900" width="2720" height="2900" fill="#7a4526"/>`+[0,1,2,3,4,5,6,7].map(i=>P(`M-400 ${i*170} H2320`,'none',5,'#5f331a')).join('')+R(230,110,1460,860,'#a9713f',18,9)+R(270,150,1380,780,'#21423b',8,7)+P('M330 200 q60 -20 130 4 M1380 880 q90 -24 190 0','none',10,'#2d5349');
 rows.forEach((r,i)=>{const k=ease((t-r[0])/.3);if(k>0)s+=`<g opacity="${k}">${T(r[1]??960,r[2],r[3],r[4]||110,r[5]||'#f6f3e6','#21423b',4)}</g>`});
 return s+(o.extra||'')};
const chalkHand=(x,y)=>P(`M${x+20} ${y+20} L${x+520} ${y+520}`,'none',118)+P(`M${x+20} ${y+20} L${x+520} ${y+520}`,'none',104,'#a9663a')+P(`M${x+230} ${y+230} L${x+560} ${y+560}`,'none',170)+P(`M${x+230} ${y+230} L${x+560} ${y+560}`,'none',154,'#ffc21f')+C(x+10,y+10,62,'#a9663a')+R(x-62,y-52,60,18,'#fff',6,5);
const crowd=(ids,xs,y,s,t,emo='happy')=>ids.map((id,i)=>{const h=Math.abs(Math.sin(t*6+i*1.3))*14;return put(id,xs[i],y-h,s,{emo,...arms(id,i%2?'U/U':'D/U'),look:[0,-.2]})}).join('');
const burst=(x,y,t,c)=>{const k=t%1.1/1.1;let s='';for(let i=0;i<14;i++){const a=i*Math.PI/7,r=60+k*230;s+=P(`M${n(x+Math.cos(a)*r)} ${n(y+Math.sin(a)*r)} l${n(Math.cos(a)*36*(1-k)+1)} ${n(Math.sin(a)*36*(1-k)+1)}`,'none',13*(1-k)+3,c)}return s};
const bubble=(x,y,w,h,t)=>{const k=back(t/.3);return k<=0?'':G(x,y,k,EL(0,0,w,h,'#fff',8)+C(-w*.7,h*1.12,22,'#fff',7)+C(-w*.86,h*1.42,12,'#fff',6))};
const KIDS={chunnu:{x:440,y:1015,s:1.36},munnu:{x:800,y:1020,s:1.36}};
const OFFER=['ఒకటి కొంటే','పది ఫ్రీ!'];
const FILM={slug:'kites',te:'చున్ను మున్ను గాలిపటాల కొట్టు',en:'Buy One, Get Ten Free',hook:'ఒకటి కొంటే పది ఫ్రీ!',
scenes:[
{set:'street',mood:'happy',o:{board:OFFER,rival:['₹50',null]},base:{...KIDS,chitti:{x:1330,y:1030,s:1.36,fl:-1,hide:1},bosu:{x:1980,y:1030,s:1.3,fl:-1}},L:[
 B('n','ఊరి మధ్యలో చున్ను, మున్ను కొత్త గాలిపటాల కొట్టు పెట్టారు.',{cam:[1000,560,1],cut:[[.55,'m:chunnu,munnu']],p:{chunnu:{a:'D/U',emo:'happy'},munnu:{a:'D/D'}}}),
 B('chunnu','రండి బాబూ రండి! ఒక గాలిపటం కొంటే, పది గాలిపటాలు ఫ్రీ!',{s:1,cam:'m:chunnu,munnu',cut:[[.45,'c:chunnu']],p:{chunnu:{a:'U/U',emo:'laugh',hop:1},munnu:{a:'D/PT',emo:'happy'}},sfx:[['pop',.45]]}),
 B('bosu','ఒకటి కొంటే... పది ఫ్రీనా? నిజంగానా?',{s:1,cam:'m:munnu,bosu',cut:[[.5,'c:bosu']],p:{chunnu:{hop:0,a:'D/D',emo:'happy'},bosu:{x:1180,mv:.8,emo:'sly',a:'D/CHIN'}},sfx:[['ask',.55]]}),
 B('chunnu','నిజం! చున్ను మాట అంటే మాటే!',{cam:'c:chunnu',p:{chunnu:{emo:'proud',a:'CHEST/PT'}}}),
 B('bosu','అయితే ఇదిగో ఇరవై రూపాయలు. ఆ పదకొండూ ఇటు ఇచ్చెయ్!',{s:1,cam:'m:chunnu,munnu,bosu',cut:[[.55,'c:bosu']],p:{bosu:{emo:'laugh',a:'GIVE/D'},chunnu:{emo:'happy',a:'D/GIVE'}},hold:.1,sfx:[['coin',.35]]}),
 B('','',{s:1,dur:1.5,cam:[960,500,1.08],p:{bosu:{a:'U/U',emo:'laugh',shake:.4},chunnu:{emo:'worry',a:'D/D'},munnu:{emo:'worry',a:'D/D'}},top:(t)=>tower(Math.min(11,Math.floor(t*11)+1),1180,395,1,t),sfx:[['stack',0]]}),
 B('chitti','చున్నూ అన్నా, మరి మీకేం మిగులుతుంది?',{s:1,cam:'c:chitti',p:{bosu:{x:2300,mv:.6},chitti:{hide:0,a:'D/CHIN',emo:'think'}},hold:.1}),
 B('','',{dur:1.5,cam:'m:chunnu,munnu',p:{chunnu:{emo:'worry',look:[0,-.3]},munnu:{emo:'worry',look:[-.8,0]}},mid:(t)=>crow(300+t*520,210+Math.sin(t*9)*16,1,t),sfx:[['crow',.1]]}),
 B('munnu','అన్నయ్యా! కొట్టులో ఒక్క గాలిపటమే మిగిలింది!',{s:1,cam:'c:munnu',cut:[[.55,'m:chunnu,munnu']],p:{munnu:{emo:'shock',a:'HEAD/HEAD',sweat:1},chunnu:{emo:'worry'}},o:{one:1},sfx:[['boing',0]]}),
 B('bosu','రేపు మా ఫ్రెండ్స్‌ని కూడా తీసుకొస్తా. మొత్తం ఇరవై మంది!',{cam:[960,500,1.08],cut:[[.5,[1150,450,1.3]]],p:{bosu:{x:1230,mv:.45,a:'U/U',emo:'laugh'},chitti:{hide:1}},top:t=>tower(11,1230,395+(t<.45?-Math.sin(t*13)*8:0),1,t),o:{one:1}}),
 B('chunnu+munnu','ఇరవై మందా? అమ్మో!',{cam:'m:chunnu,munnu',p:{chunnu:{emo:'shock',a:'U/U',shake:1},munnu:{emo:'shock',a:'HEAD/HEAD',shake:1},bosu:{x:2300}},o:{one:1},hold:.7,sfx:[['crash',0],['scratch',.95]]}),
]},
{set:'burst',mood:'happy',base:{chunnu:{x:330,y:1070,s:1.15,a:'U/U',emo:'laugh',hop:.8},munnu:{x:1590,y:1070,s:1.25,a:'U/U',emo:'laugh',hop:1}},L:[
 B('title','',{dur:2.7,cam:'w',top:t=>{const k=back(t/.35);return G(960,290,k,P('M-640 -190 Q0 -230 640 -190 L660 170 Q0 210 -655 175Z','#c81f2b',12)+P('M-610 -162 Q0 -200 610 -162 L628 144 Q0 182 -624 148Z','none',6,'#ffd23c')+T(0,-20,'చున్ను మున్ను',165,'#fff',O,26)+T(0,128,'గాలిపటాల కొట్టు',128,'#ffe14a',O,24))+kite(960,730+Math.sin(t*4)*18,1.9*k,'#36b37e','#ffd23c',Math.sin(t*3)*8,1)}})]},
{set:'home',mood:'day',base:{chunnu:{x:560,y:985,s:1.3,emo:'think',a:'D/CHIN'},munnu:{x:1900,y:985,s:1.3,fl:-1}},L:[
 B('n','అసలు ఈ కథ వారం క్రితం మొదలైంది. సంక్రాంతి దగ్గర పడుతోంది.',{cam:[960,560,1.02],cut:[[.6,'m:chunnu,munnu']],p:{munnu:{x:960,mv:2.2}},sfx:[['rewind',0]]}),
 B('munnu','అన్నయ్యా, బుల్లెబ్బాయి కొట్టులో గాలిపటం యాభై రూపాయలంట!',{cam:'m:chunnu,munnu',cut:[[.5,'c:munnu']],p:{munnu:{emo:'worry',a:'U/U'},chunnu:{emo:'happy',a:'D/D'}}}),
 B('chunnu','యాభైయా? గాలిపటానికా, విమానానికా?',{cam:'c:chunnu',p:{chunnu:{emo:'shock',a:'HEAD/HEAD'}},sfx:[['boing',0]]})]},
{set:'sky',mood:'happy',base:{munnu:{x:0,y:900,s:1,hide:1}},L:[
 B('','',{dur:1.9,cam:'w',mid:t=>{const x=300+t*620,y=520+Math.sin(t*6)*40;return G(x,y,1.5,P('M-170 -20 L210 -60 L-60 60Z','#fff')+P('M-60 60 L-40 110 L10 38Z','#d8dde6')+P('M-170 -20 L-60 60 L210 -60','#eef2f8')+T(-20,18,'₹50',44,'#d3202e','#fff',6),1,-6)+G(x-40,y-10,.92,person('munnu',{...arms('munnu','U/U'),emo:'laugh',noshadow:1}))},sfx:[['whoosh',0],['whoosh',.5]]})]},
{set:'street',mood:'sneak',o:{board:null,rival:['₹50',null],closed0:1},base:{bulle:{x:1500,y:985,s:1.02,emo:'proud',a:'HIP/HIP',fl:-1},chunnu:{x:860,y:1020,s:1.25},munnu:{x:560,y:1025,s:1.25}},L:[
 B('bulle','కొంటే కొను, లేకపోతే ఆకాశం చూసి వెళ్ళు. చూడటం మాత్రం ఫ్రీ!',{cam:'m:munnu,chunnu,bulle',cut:[[.4,'c:bulle']],p:{bulle:{emo:'proud',a:'HIP/PT'},chunnu:{emo:'angry',a:'D/D'},munnu:{emo:'sad'}},then:[[.75,{bulle:{emo:'laugh'}}]]})]},
{set:'home',mood:'happy',base:{chunnu:{x:620,y:985,s:1.32,emo:'think',a:'D/CHIN'},munnu:{x:1010,y:985,s:1.32,fl:-1,emo:'sad'},chitti:{x:1330,y:990,s:1.32,fl:-1}},L:[
 B('chunnu','దొరికింది ఐడియా! మనమే కొట్టు పెడదాం!',{cam:[720,480,1.3],cut:[[.55,'m:chunnu,munnu,chitti']],p:{chunnu:{emo:'laugh',a:'D/PT'}},mid:(t)=>bulb(620,250,back(t/.3)),sfx:[['ding',0]]}),
 B('munnu','మళ్ళీనా? పోయినసారి ఐస్ అమ్మితే ఏమైందో గుర్తుందా?',{cam:'c:munnu',p:{munnu:{emo:'think',a:'HIP/HIP'},chunnu:{hop:0,emo:'happy',a:'D/D'}}})]},
{set:'desert',mood:'sad',base:{chunnu:{x:660,y:1000,s:1.4,emo:'sad',a:'D/D',look:[.6,.9]}},L:[
 B('chunnu','అది ఎండాకాలం తప్పు. నాది కాదు!',{cam:[900,620,1.15],mid:t=>EL(1140,985,190*Math.min(1,.5+t*.3),34,'#8fd8f5')+P(`M1140 980 L1165 850`,'none',26)+P(`M1140 980 L1165 850`,'none',15,'#e5b877')+T(1240,820,'ఐస్',90,'#fff',O,16),p:{chunnu:{sweat:1}},sfx:[['wah',.3]]})]},
{set:'board',mood:'day',base:{},L:[
 B('chunnu','లెక్క విను. హుండీలో ఐదు వందలు. గాలిపటం ఐదు రూపాయలు. మొత్తం వంద గాలిపటాలు!',{cam:'w',bg:t=>board([[1.3,960,330,'హుండీ = ₹500'],[3.2,960,520,'గాలిపటం = ₹5'],[5,960,740,'500 ÷ 5 = 100 గాలిపటాలు',108,'#ffe14a']],t),top:t=>{const y=t<3?300:t<4.9?490:710;return chalkHand(1290+Math.sin(t*11)*46,y+Math.cos(t*15)*18)},sfx:[['chalk',.2],['chalk',.5],['chalk',.75]]}),
 B('chunnu','ఒక్కోటి ఇరవైకి అమ్మితే, రెండు వేలు!',{cam:'w',bg:t=>board([[0,960,390,'100 × ₹20'],[1.4,960,680,'= ₹2,000 !!',210,'#ffe14a']],t),mid:t=>t>1.4?burst(420,300,t,'#ffd23c')+burst(1500,330,t+.4,'#ff8a5c'):'',sfx:[['ding',.6]]})]},
{set:'home',mood:'happy',base:{chunnu:{x:620,y:985,s:1.32,emo:'proud',a:'HIP/HIP'},munnu:{x:1330,y:985,s:1.32,fl:-1,emo:'happy'},chitti:{x:990,y:990,s:1.4,fl:-1,emo:'think',a:'D/CHIN'}},L:[
 B('chitti','అన్నీ అమ్ముడుపోతేనే కదా?',{cam:'c:chitti',hold:.35}),
 B('chunnu','చిట్టీ, బిజినెస్‌లో అలాంటి ప్రశ్నలు అడగకూడదు!',{cam:'m:chunnu,chitti',cut:[[.5,'c:chunnu']],p:{chunnu:{emo:'angry',a:'HIP/PT'}}})]},
{set:'street',mood:'happy',o:{board:['₹20 మాత్రమే',null],rival:['₹50',null]},base:{chunnu:{x:440,y:1015,s:1.3,emo:'happy',a:'D/U'},munnu:{x:790,y:1020,s:1.3},bulle:{x:1600,y:1000,s:.9,emo:'angry',a:'HIP/HIP',fl:-1}},L:[
 B('n','కొట్టు తెరిచారు. కానీ ఎదురుగా బుల్లెబ్బాయి ఊరుకుంటాడా?',{cam:'w',cut:[[.55,'c:bulle']],then:[[.7,{bulle:{emo:'sly'}}]]}),
 B('bulle','ఒకటి కొంటే ఒకటి ఫ్రీ!',{cam:[1200,560,1.12],o:{rival:['1 + 1',null]},p:{bulle:{a:'U/U',emo:'laugh'},chunnu:{emo:'worry',a:'D/D'}},mid:(t)=>crowd(['k1','k2','k3'],[900,1080,1250].map(x=>x+Math.min(1,t)*60),940,.95,t),sfx:[['whoosh',0],['pop',.2]]}),
 B('chunnu','అలాగా? ఒకటి కొంటే రెండు ఫ్రీ!',{cam:[740,560,1.12],o:{board:['1 + 2 ఫ్రీ!',null]},p:{chunnu:{a:'U/U',emo:'laugh'},bulle:{emo:'angry',a:'HIP/HIP'}},mid:(t)=>crowd(['k1','k2','k3'],[1130,1280,1420].map(x=>x-Math.min(1,t)*90),940,.95,t),sfx:[['whoosh',0],['pop',.4]]}),
 B('bulle','మూడు మూడు ఫ్రీ!',{cam:[1560,430,1.35],o:{rival:['1 + 3',null]},p:{bulle:{a:'U/U',emo:'angry'}},sfx:[['pop',0]]}),
 B('chunnu','ఐదు ఐదు ఫ్రీ!',{cam:[560,430,1.35],o:{board:['1 + 5 ఫ్రీ!',null]},p:{chunnu:{a:'U/U',emo:'angry'}},sfx:[['pop',0]]}),
 B('bulle','ఏడు ఏడు ఫ్రీ!',{cam:[1560,430,1.45],o:{rival:['1 + 7',null]},p:{bulle:{a:'U/U',emo:'angry',shake:.6}},sfx:[['pop',0]]}),
 B('munnu','అన్నయ్యా, వద్దు వద్దు...',{cam:'m:chunnu,munnu',p:{munnu:{emo:'worry',a:'GIVE/GIVE',sweat:1,fl:-1},chunnu:{emo:'angry',a:'D/D',shake:.6}}}),
 B('chunnu','పది! ఒకటి కొంటే పది ఫ్రీ!',{cam:'c:chunnu',cut:[[.4,'w']],o:{board:OFFER},p:{chunnu:{a:'U/U',emo:'laugh',shake:0,hop:1},munnu:{emo:'shock',a:'HEAD/HEAD'},bulle:{emo:'shock',a:'D/D',shake:0}},sfx:[['crash',.05],['cheer',.4]]}),
 B('bulle','పదా? అయితే నువ్వే గెలిచావు బాబూ!',{cam:'c:bulle',p:{bulle:{emo:'sly',a:'NAM/NAM'},chunnu:{hop:0,a:'HIP/HIP',emo:'proud'}}}),
 B('chunnu','చూశావా మున్నూ? భయపడి పారిపోయాడు!',{cam:'m:chunnu,munnu',o:{rival:['1 + 7',1]},p:{chunnu:{emo:'laugh',a:'HIP/PTR'},bulle:{hide:1},munnu:{emo:'worry',a:'D/D',sweat:1}},sfx:[['shutter',0]]})]},
{set:'inside',mood:'sneak',base:{bulle:{x:960,y:1040,s:1.25,emo:'laugh',a:'BELLY/BELLY'}},L:[
 B('n','భయపడలేదు. నవ్వు ఆపుకోలేక లోపలికి వెళ్ళాడు!',{cam:[960,540,1.0],cut:[[.55,'c:bulle']],p:{bulle:{hop:1.6,shake:.5,tear:1}},sfx:[['haha',.35]]})]},
{set:'board',mood:'sad',base:{},L:[
 B('munnu','తొమ్మిది మంది వచ్చారు. తొంభై తొమ్మిది గాలిపటాలు పోయాయి.',{cam:'w',bg:t=>board([[.3,960,340,'9 మంది × 11 గాలిపటాలు',118],[2,960,640,'= 99 గాలిపటాలు',160,'#ff9d8a']],t),mid:t=>t>2?[0,1,2,3,4,5].map(i=>kite(330+i*250,840-((t-2)*150+i*30)%260,.6,KC[i%5],'#fff',i*12-30)).join(''):'',sfx:[['chalk',.1],['wah',.7]]})]},
{set:'street',mood:'sad',o:{board:OFFER,rival:['1 + 7',1],one:1},base:{...KIDS,chunnu:{x:470,y:1015,s:1.36,emo:'worry'},munnu:{x:830,y:1020,s:1.36,fl:-1,emo:'sad'}},L:[
 B('chunnu','డబ్బులు ఎన్ని వచ్చాయి?',{cam:'m:chunnu,munnu',p:{chunnu:{emo:'worry',a:'D/GIVE'}}}),
 B('munnu','నూట ఎనభై రూపాయలు.',{cam:'c:munnu',top:(t)=>'',p:{munnu:{a:'GIVE/D',emo:'sad'}},sfx:[['coin',.5]]}),
 B('chunnu','ఐదు వందలు పెడితే... నూట ఎనభై?',{cam:'c:chunnu',cut:[[.82,'m:chunnu,munnu']],p:{chunnu:{emo:'shock',a:'HEAD/HEAD'}},then:[[.84,{chunnu:{rot:-88,mv:.45,y:990,a:'U/U'}}]],hold:.7,sfx:[['crash',.95]]}),
 B('munnu','బోర్డు తీసేద్దామా అన్నయ్యా?',{cam:'c:munnu',p:{munnu:{emo:'worry',a:'D/PT'},chunnu:{rot:0,y:1015,mv:.3,a:'D/D',emo:'sad'}}}),
 B('chunnu','మాట ఇచ్చాం మున్నూ. ఇచ్చిన మాట తప్పకూడదు. కానీ... నా దగ్గర మూడు ప్లాన్లు ఉన్నాయి!',{cam:'m:chunnu,munnu',cut:[[.55,'c:chunnu']],p:{chunnu:{emo:'talk',a:'CHEST/D'}},then:[[.6,{chunnu:{emo:'sly',a:'D/PT'}}]],sfx:[['ding',.62]]})]},
{set:'burst',mood:'sneak',o:{c:['#2f8fe0','#7cc6ff']},base:{},L:[
 B('n','ప్లాన్ నంబర్ ఒకటి. బుల్లి గాలిపటాలు!',{s:1,cam:'w',top:t=>plan(1,'బుల్లి గాలిపటాలు!',t)+kite(V()?960:1480,V()?1330:800,V()?.9:.5,'#ff4d4d','#ffd23c',Math.sin(t*4)*12),sfx:[['drum',0],['pop',.5]]})]},
{set:'street',mood:'sneak',o:{board:OFFER,rival:['1 + 7',1],one:1},base:{chunnu:{x:620,y:1015,s:1.36,a:'D/GIVE',emo:'happy'},bosu:{x:1130,y:1020,s:1.32,fl:-1,emo:'happy'}},L:[
 B('chunnu','ఇదిగో బోసూ, కొత్త మోడల్! పాకెట్ గాలిపటం!',{s:1,cam:'m:chunnu,bosu',cut:[[.55,'c:chunnu']],p:{chunnu:{emo:'laugh',a:'D/GIVE'}},top:t=>kite(855,745+Math.sin(t*5)*6,.3,'#ff4d4d','#ffd23c'),sfx:[['pop',.3]]}),
 B('bosu','అబ్బ! భలే ముద్దుగా ఉంది. నా దగ్గరున్న చీమలకి సరిపోతుంది. యాభై ఇవ్వు!',{s:1,cam:'c:bosu',cut:[[.75,'m:chunnu,bosu']],p:{bosu:{emo:'laugh',a:'GIVE/D'}},then:[[.76,{chunnu:{emo:'shock',a:'HEAD/HEAD'},bosu:{a:'U/U'}}]],sfx:[['boing',.78]]})]},
{set:'grass',mood:'happy',base:{},L:[
 B('','',{s:1,dur:2.0,cam:'w',vcam:[910,560,1.2],mid:t=>[0,1,2].map(i=>ant(430+i*480,905,1.5,t+i)+P(`M${470+i*480} ${800} Q${560+i*480} ${600} ${560+i*480} ${430-i%2*90+Math.sin(t*5+i)*16}`,'none',4)+kite(560+i*480,350-i%2*90+Math.sin(t*5+i)*16,1.15,KC[i],'#fff',Math.sin(t*4+i)*10)).join(''),sfx:[['tiny',0]]})]},
{set:'burst',mood:'sneak',o:{c:['#36b37e','#9be08a']},base:{},L:[
 B('n','ప్లాన్ నంబర్ రెండు. పాత పేపర్‌తో గాలిపటం!',{cam:'w',top:t=>plan(2,'పేపర్ గాలిపటం!',t)+paperKite(1480,790,.75,Math.sin(t*4)*8),sfx:[['drum',0],['pop',.5]]})]},
{set:'field',mood:'day',base:{munnu:{x:560,y:1015,s:1.35,a:'D/U',emo:'worry'},chunnu:{x:240,y:1015,s:1.3},thatha:{x:1290,y:1010,s:1.08,fl:-1,emo:'think',a:'GIVE/D',look:[.8,-.1]}},L:[
 B('munnu','అన్నయ్యా, ఇది ఎగరట్లేదు!',{cam:'m:chunnu,munnu',mid:t=>paperKite(940,610+Math.abs(Math.sin(t*4))*20,1.5,Math.sin(t*5)*6),p:{munnu:{hop:1},thatha:{hide:1},chunnu:{emo:'think',a:'D/CHIN'}}}),
 B('thatha','ఆగు బాబూ, కదపకు! వెనకాల క్రికెట్ స్కోరు చదువుతున్నా!',{cam:'m:munnu,thatha',cut:[[.5,'c:thatha'],[.82,[1100,560,1.0]]],mid:t=>paperKite(940,610,1.5,0),p:{munnu:{hop:0,emo:'shock',a:'D/U'},thatha:{hide:0,a:'GIVE/PT',emo:'think'}},top:t=>'',sfx:[['boing',.1]],hold:.6,late:t=>[['old2',1540],['old3',1760]].map(([id,x],i)=>put(id,x,1015,1.02,{emo:'think',...arms(id,'CHIN/D'),look:[.8,-.2]},-1)).join('')})]},
{set:'burst',mood:'sneak',o:{c:['#c05cff','#ffb3e6']},base:{},L:[
 B('n','ప్లాన్ నంబర్ మూడు. గాలిపటం అద్దెకి!',{s:1,cam:'w',top:t=>plan(3,'గాలిపటం అద్దెకి!',t)+kite(V()?960:1480,V()?1330:790,V()?1.7:1.1,'#ff4d4d','#ffd23c',Math.sin(t*4)*8,1),sfx:[['drum',0],['pop',.5]]})]},
{set:'treeset',mood:'day',base:{chunnu:{x:560,y:1015,s:1.34},chitti:{x:940,y:1020,s:1.42,fl:-1,a:'D/U'},munnu:{x:1475,y:690,s:1.12,a:'U/U',emo:'worry',hang:1,hide:1}},L:[
 B('chunnu','గంటకి రెండు రూపాయలు! ఉన్న ఒక్కదాన్నీ జాగ్రత్తగా ఎగరెయ్ చిట్టీ!',{s:1,cam:'m:chunnu,chitti',cut:[[.5,'c:chunnu']],p:{chunnu:{a:'D/PT',emo:'talk'},chitti:{emo:'happy'}},mid:t=>kite(1010,470+Math.sin(t*3)*14,1,'#ff4d4d','#ffd23c',Math.sin(t*3)*8,1)}),
 B('chitti','అన్నా... చెట్టు మీద ఉంది.',{s:1,cam:'c:chitti',p:{chitti:{a:'D/PTR',emo:'worry',fl:1},chunnu:{a:'D/D',emo:'happy'}},sfx:[['ask',.1]]}),
 B('chunnu','గాలిపటమా చిట్టీ?',{s:1,cam:'c:chunnu',p:{chunnu:{emo:'worry'}}}),
 B('chitti','గాలిపటం, దాని కోసం ఎక్కిన మున్నూ!',{s:1,cam:'c:chitti',cut:[[.5,'c:munnu']],p:{munnu:{hide:0,emo:'shock',shake:.4}},top:t=>kite(1690,300,1,'#ff4d4d','#ffd23c',24+Math.sin(t*3)*4,1),sfx:[['boing',.5]]}),
 B('munnu','అన్నయ్యా! నాకు కూడా గంటకి రెండు రూపాయలేనా?',{s:1,cam:[1330,470,1.25],cut:[[.55,'c:munnu']],p:{munnu:{emo:'worry',tear:1}},top:t=>kite(1690,300,1,'#ff4d4d','#ffd23c',24+Math.sin(t*3)*4,1),hold:.9,sfx:[['wah',.98]]})]},
{set:'night',mood:'night',base:{chunnu:{x:760,y:985,s:1.27,emo:'sad',a:'LAP/LAP',look:[0,.7]},munnu:{x:1040,y:990,s:1.27,emo:'sad',a:'LAP/LAP',tear:1},ammamma:{x:1800,y:1000,s:1.2,fl:-1,emo:'happy',a:'D/D'}},L:[
 B('n','ఆ రాత్రి ఇద్దరూ మెట్ల మీద దిగులుగా కూర్చున్నారు.',{cam:[960,560,1.02],cut:[[.6,'m:chunnu,munnu']]}),
 B('chunnu','అమ్మమ్మా, కొట్టు మూసేస్తాం. మాకు బిజినెస్ రాదు.',{cam:'m:chunnu,munnu',cut:[[.45,'c:chunnu']],p:{ammamma:{x:1420,mv:1.4}}}),
 B('ammamma','సరే. మూసే ముందు ఒక్క మాట. ఊళ్ళో ఎన్ని గాలిపటాలు ఇచ్చారు?',{cam:'c:ammamma',cut:[[.5,'m:chunnu,munnu,ammamma']],p:{ammamma:{a:'D/PT',emo:'happy'},munnu:{tear:0}}}),
 B('munnu','తొంభై తొమ్మిది అమ్మమ్మా!',{cam:'c:munnu',p:{munnu:{emo:'sad',a:'D/D'}}}),
 B('ammamma','మరి ఆకాశంలో ఎన్ని ఎగురుతున్నాయి?',{cam:'c:ammamma',p:{ammamma:{a:'D/U',look:[0,-1]}}})]},
{set:'nightsky',mood:'night',base:{},L:[
 B('chunnu','ఒక్కటి కూడా లేదు. ఎందుకు?',{cam:'w',sfx:[['cricket',.2]],hold:.4})]},
{set:'night',mood:'night',base:{chunnu:{x:760,y:985,s:1.27,emo:'think',a:'D/D'},munnu:{x:1040,y:990,s:1.27,emo:'think'},ammamma:{x:1420,y:1000,s:1.2,fl:-1,emo:'happy',a:'D/PT'}},L:[
 B('ammamma','గాలిపటం ఎగరాలంటే ఏం కావాలి?',{cam:'m:chunnu,munnu,ammamma'}),
 B('munnu','గాలి కావాలి అమ్మమ్మా!',{cam:'c:munnu',p:{munnu:{emo:'laugh',a:'U/U'}}}),
 B('ammamma','గాలి దేవుడు ఇస్తాడు. ఇంకా ఏం కావాలి?',{cam:'c:ammamma',p:{ammamma:{emo:'sly',a:'D/CHIN'},munnu:{a:'D/D',emo:'think'}}}),
 B('chunnu','దారం... దారం! అందరి దగ్గరా గాలిపటాలు ఉన్నాయి. ఎవరి దగ్గరా దారం లేదు!',{cam:'c:chunnu',cut:[[.32,'m:chunnu,munnu'],[.68,'c:chunnu']],p:{chunnu:{emo:'think',a:'D/CHIN'}},then:[[.17,{chunnu:{emo:'laugh',a:'U/U',hop:1},munnu:{emo:'shock',a:'U/U'}}]],mid:t=>t>1.2?burst(560,260,t,'#ffd23c')+burst(1010,190,t+.4,'#ff6b8b')+burst(1330,300,t+.7,'#6be0ff'):'',sfx:[['ding',.17],['firework',.2],['firework',.5]]}),
 B('ammamma','నష్టం అనుకున్నావు. కానీ నువ్వు ఊరంతా కస్టమర్లని తయారు చేశావురా!',{cam:'c:ammamma',cut:[[.5,'m:chunnu,munnu,ammamma']],p:{ammamma:{emo:'happy',a:'GIVE/D'},chunnu:{hop:0,a:'D/D',emo:'happy'},munnu:{a:'D/D',emo:'happy'}}})]},
{set:'street',mood:'happy',o:{board:['దారం ₹30',null],rival:['₹50',null],reels:1},base:{chunnu:{x:440,y:1015,s:1.34,a:'D/U'},munnu:{x:800,y:1020,s:1.34},k1:{x:1130,y:1025,s:1.2,fl:-1},k2:{x:1330,y:1025,s:1.2,fl:-1},k3:{x:1530,y:1025,s:1.2,fl:-1}},L:[
 B('n','మర్నాడు బోర్డు మారింది.',{cam:[620,330,1.75],sfx:[['pop',.6]]}),
 B('chunnu','గట్టి నూలు దారం! ముప్పై రూపాయలే! గాజు దారం లేదు, నైలాన్ దారం లేదు. పిట్టలకీ మంచిది, వేళ్ళకీ మంచిది!',{cam:'m:chunnu,munnu',cut:[[.3,'c:chunnu'],[.72,[1000,560,1.0]]],p:{chunnu:{emo:'talk',a:'D/PT'},munnu:{a:'D/U'}},then:[[.72,{k1:{a:'U/U',hop:1,emo:'laugh'},k2:{a:'D/U',emo:'laugh'},k3:{a:'U/U',hop:1,emo:'laugh'}}]],mid:t=>bird(1000+t*70,230+Math.sin(t*8)*14,1,t),sfx:[['cheer',.8]]})]},
{set:'board',mood:'happy',base:{},L:[
 B('munnu','నూట ఎనభైతో పద్దెనిమిది దారాలు కొన్నాం. అన్నీ అమ్ముడుపోయాయి! ఐదు వందల నలభై!',{cam:'w',bg:t=>board([[.3,960,330,'₹180 ÷ ₹10 = 18 దారాలు',112],[3.0,960,530,'18 × ₹30',130],[4.6,960,770,'= ₹540 !',190,'#ffe14a']],t),mid:t=>[0,1,2].map(i=>reel(400+i*70,830,.8,KC[i])).join(''),sfx:[['chalk',.05],['chalk',.5],['coin',.8]]}),
 B('chunnu','దానితో యాభై నాలుగు దారాలు!',{cam:'w',bg:t=>board([[0,960,400,'₹540 ÷ ₹10',140],[.8,960,680,'= 54 దారాలు !',180,'#ffe14a']],t),mid:t=>[...Array(11)].map((_,i)=>{const k=back((t-.8-i*.06)/.3);return k>0?reel(330+i*126,860,.72*k,KC[i%5]):''}).join(''),sfx:[['stack',.3]]})]},
{set:'street',mood:'happy',o:{board:['దారం ₹30',null],rival:['₹50',null],reels:1},base:{chunnu:{x:400,y:1015,s:1.3,a:'D/D'},munnu:{x:720,y:1020,s:1.3},k1:{x:960,y:1030,s:1.15,fl:-1},k2:{x:1130,y:1030,s:1.15,fl:-1},k3:{x:1300,y:1030,s:1.15,fl:-1},bulle:{x:1590,y:1010,s:.92,fl:-1,emo:'worry',a:'NAM/NAM',sweat:1},chitti:{x:1050,y:1030,s:1.35,hide:1},bosu:{x:1900,y:1020,s:1.25,fl:-1,hide:1}},L:[
 B('n','ఊరి పిల్లలంతా వరుసలో నిలబడ్డారు. ఆ వరుస చివర ఒక పెద్ద మీసం కూడా ఉంది!',{cam:'w',cut:[[.55,'c:bulle']],sfx:[['ask',.62]]}),
 B('chunnu','బుల్లెబ్బాయి మామా! మీరా?',{cam:'c:chunnu',p:{chunnu:{emo:'shock',a:'U/U'}},sfx:[['boing',0]]}),
 B('bulle','అదీ... నా కొట్టులో ఐదు వందల గాలిపటాలు ఉన్నాయి. దారం లేదు. ఎవరూ కొనట్లేదు!',{cam:'c:bulle',cut:[[.45,[1350,560,1.25]]],p:{bulle:{emo:'sad',a:'GIVE/GIVE'},chunnu:{emo:'happy',a:'D/D'},k1:{hide:1},k2:{hide:1},k3:{hide:1}}}),
 B('chitti','మామా, మీ గాలిపటాల్లో కొన్నిటి మీద చున్నూ అన్న పేరు ఉందేంటి?',{cam:'c:chitti',cut:[[.55,'K']],p:{chitti:{hide:0,a:'D/PTR',emo:'think'},bulle:{emo:'worry'}},sfx:[['zoom',.55],['zoom',.75]]}),
 B('bosu','మావయ్యా! చెప్పొద్దన్నాను కదా, నేను తెచ్చిచ్చానని!',{cam:'m:bulle,bosu',cut:[[.5,'c:bosu']],p:{bosu:{hide:0,emo:'worry',a:'U/U'},bulle:{emo:'shock',a:'HEAD/HEAD'}}}),
 B('chunnu+munnu','బోసుకి మీరు మావయ్యా?',{cam:'m:chunnu,munnu',p:{chunnu:{emo:'shock',a:'U/U'},munnu:{emo:'shock',a:'U/U'}},hold:.5,sfx:[['crash',0]]}),
 B('munnu','అన్నయ్యా, ఈయనకి దారం వెయ్యి రూపాయలు చెప్దాం!',{cam:'c:munnu',p:{munnu:{emo:'sly',a:'HIP/PT',fl:-1},chunnu:{emo:'think',a:'D/CHIN'}}}),
 B('chunnu','వద్దు మున్నూ. అందరికీ ముప్పై అంటే, మామకీ ముప్పయ్యే.',{cam:'m:chunnu,munnu',cut:[[.45,'c:chunnu']],p:{chunnu:{emo:'happy',a:'CHEST/GIVE'},munnu:{emo:'happy',a:'D/D'}}}),
 B('bulle','నేను మోసం చేశాను. నువ్వు న్యాయం చేశావు. సారీ రా బాబూ!',{cam:'c:bulle',cut:[[.65,[1000,560,1.0]]],p:{bulle:{emo:'sad',tear:1,sweat:0,a:'NAM/NAM'},bosu:{emo:'sad',a:'D/D'}},sfx:[['sob',.5]]})]},
{set:'home',mood:'happy',base:{chunnu:{x:640,y:985,s:1.34,a:'U/U',emo:'laugh'},munnu:{x:1160,y:985,s:1.34,fl:-1,a:'U/U',emo:'laugh'}},L:[
 B('munnu','మొత్తం పదహారు వందల ఇరవై రూపాయలు!',{cam:[900,540,1.04],p:{munnu:{hop:1},chunnu:{hop:.8}},top:t=>coins(t)+piggy(900,1000,1.7),mid:t=>T(900,275,'₹1,620',230*Math.max(.01,back(t/.35)),'#ffe14a',O,26),sfx:[['coins',0]]}),
 B('chunnu','చూశావా? దారం ఐడియా నాదే!',{cam:'c:chunnu',top:t=>'',p:{chunnu:{hop:0,emo:'proud',a:'CHEST/HIP'},munnu:{hop:0,a:'D/D',emo:'think'}}}),
 B('munnu','అది అమ్మమ్మ ఐడియా అన్నయ్యా!',{cam:'c:munnu',p:{munnu:{emo:'angry',a:'HIP/PT'}}})]},
{set:'sankranti',mood:'grand',base:{bulle:{x:1480,y:1000,s:1.05,fl:-1,emo:'proud',a:'HIP/U'},chunnu:{x:300,y:1015,s:1.25},munnu:{x:560,y:1020,s:1.25},ammamma:{x:930,y:1010,s:1.1,a:'NAM/NAM'},thatha:{x:1740,y:1010,s:1.0,fl:-1,hide:1}},L:[
 B('bulle','బిజినెస్‌లో ఓడిపోయా. కానీ గాలిపటం పందెంలో నన్ను ఎవ్వరూ ఓడించలేరు! ఎవరున్నారు?',{cam:'w',cut:[[.35,'c:bulle']],p:{ammamma:{hide:1}},then:[[.8,{bulle:{emo:'laugh',a:'U/U'}}]],sfx:[['drum',.02]]}),
 B('ammamma','బాబూ, నేను ఒకసారి ప్రయత్నించనా?',{cam:'c:ammamma',p:{ammamma:{hide:0,emo:'happy',a:'NAM/NAM'},bulle:{a:'HIP/HIP'}}}),
 B('bulle','మీరా? పాపం, రండి రండి!',{cam:'m:ammamma,bulle',p:{bulle:{emo:'laugh',a:'GIVE/BELLY',hop:.8}},sfx:[['haha',.4]]}),
 B('n','ఒక్క లాగు. రెండో లాగు. బుల్లెబ్బాయి గాలిపటం... కట్!',{cam:'c:ammamma',cut:[[.26,[1000,300,1.35]],[.52,'c:bulle'],[.72,[1100,290,1.35]]],p:{ammamma:{emo:'sly',a:'U/PT'},bulle:{hop:0,emo:'worry',a:'U/U',sweat:1}},then:[[.26,{ammamma:{a:'D/U'}}],[.5,{ammamma:{a:'U/D'}}]],duel:1,sfx:[['whoosh',.02],['whoosh',.28],['snip',.84]],hold:.7}),
 B('bulle','ఇదెలా సాధ్యం? ఇదెలా?',{cam:'c:bulle',duel:2,p:{bulle:{emo:'shock',a:'HEAD/HEAD'}},sfx:[['boing',0],['cheer',.2]]}),
 B('thatha','ఆవిడెవరనుకున్నావు? నలభై ఏళ్ళు వరుసగా ఈ ఊరి గాలిపటాల ఛాంపియన్!',{cam:'c:thatha',cut:[[.45,'TROPHY']],duel:2,p:{thatha:{hide:0,emo:'proud',a:'D/PT'},ammamma:{emo:'proud',a:'HIP/HIP'},bulle:{x:1330}},sfx:[['fanfare',.45]],hold:.3})]},
{set:'home',mood:'day',base:{ammamma:{x:960,y:975,s:1.14,emo:'happy',a:'D/PT'},chunnu:{x:560,y:990,s:1.3},munnu:{x:1350,y:990,s:1.3,fl:-1},chitti:{x:1660,y:995,s:1.36,fl:-1},bosu:{x:220,y:995,s:1.22}},L:[
 B('ammamma','మూడు మాటలు గుర్తుపెట్టుకోండి. ఒకటి, ఆఫర్ పెట్టే ముందు లెక్క వెయ్యాలి.',{cam:'m:chunnu,ammamma,munnu',cut:[[.4,'c:ammamma']],top:t=>num3(1,t-2.3,1500,300)}),
 B('chunnu','రెండు, ఇచ్చిన మాట తప్పకూడదు.',{cam:'m:chunnu,ammamma',p:{chunnu:{emo:'happy',a:'CHEST/PT'},ammamma:{a:'D/D'}}}),
 B('munnu','మూడు, సమస్యని సరిగ్గా చూస్తే, అందులోనే దారి కనిపిస్తుంది!',{cam:'c:munnu',cut:[[.6,'m:chunnu,ammamma,munnu']],p:{munnu:{emo:'happy',a:'D/U'}}}),
 B('chitti','మరి మీరైతే ఏ కొట్టు పెడతారు? ఇంట్లో వాళ్ళకి చెప్పండి!',{cam:[1520,655,2.4],p:{chitti:{emo:'happy',a:'D/PT',look:[0,0]}}}),
 B('chunnu','కొత్త ఐడియా! ఒక దారం కొంటే పది దారాలు...',{cam:[720,480,1.3],p:{chunnu:{emo:'laugh',a:'U/U'}},mid:t=>bulb(560,260,back(t/.3)),sfx:[['ding',0]]}),
 B('munnu+chitti+bosu+ammamma','వద్దు వద్దు వద్దు!',{cam:'w',p:{chunnu:{hop:0,emo:'shock',a:'HEAD/HEAD',sweat:1},munnu:{x:1060,mv:.5,emo:'shock',a:'U/U'},chitti:{x:1330,mv:.5,emo:'shock',a:'U/U'},bosu:{x:300,mv:.4,emo:'shock',a:'U/U'},ammamma:{x:830,mv:.5,emo:'shock',a:'U/U'}},hold:.8,sfx:[['crash',.1]]})]},
{set:'burst',mood:'happy',base:{chunnu:{x:400,y:1080,s:1.3,a:'D/U',emo:'laugh',hop:.7},munnu:{x:1520,y:1080,s:1.4,a:'U/D',emo:'laugh',hop:.7}},L:[
 B('end','',{dur:5,cam:'w',top:t=>{const k=back(t/.35);return G(960,240,k,P('M-600 -170 Q0 -200 600 -170 L615 150 Q0 180 -612 154Z','#c81f2b',12)+T(0,-20,'చున్ను మున్ను కథలు',122,'#fff',O,22)+T(0,110,'మళ్ళీ కలుద్దాం!',104,'#ffe14a',O,20))}})]}
]};
