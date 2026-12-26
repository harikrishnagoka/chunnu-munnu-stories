
const LOOKS={
 lineup(){const b=SETS.street();return frame(b+put('bulle',240,1010,1.12,{emo:'sly',l:[-120,-150],r:[120,-190],rh:'open',look:[.5,0]})+put('ammamma',590,1010,1.12,{emo:'happy',l:[-100,-170],r:[110,-330],rh:'point',look:[.3,0]})+put('chunnu',930,1010,1.32,{emo:'laugh',l:[-140,-300],r:[140,-300],lh:'open',rh:'open'})+put('munnu',1240,1010,1.32,{emo:'happy',l:[-90,-120],r:[100,-110]})+put('chitti',1490,1010,1.34,{emo:'think',l:[-70,-130],r:[34,-190],rh:'point',look:[-.4,-.4]})+put('bosu',1740,1010,1.26,{emo:'proud',l:[-110,-130],r:[110,-130]}))},
 offer(){return frame(SETS.street()+stall(170,850,820,{kites:stallKites})+sign(580,112,700,216,'ఒకటి కొంటే','పది ఫ్రీ!','#c81f2b',78,104)
  +stall(1330,830,520,{c:'#7b3fa0',stripes:['#7b3fa0','#ffe08a'],kites:[[.25,-20,'#fff','#ff4d4d',-6],[.72,-20,'#ffd23c','#3aa0ff',6]]})+put('bulle',1590,985,.98,{emo:'angry',l:[-116,-160],r:[116,-160],look:[-.9,0]})
  +put('chunnu',470,1030,1.4,{emo:'laugh',l:[-150,-300],r:[160,-290],lh:'open',rh:'open'})+put('munnu',790,1035,1.4,{emo:'happy',l:[-96,-120],r:[118,-300],rh:'point',look:[.4,-.4]})
  +put('bosu',1130,1040,1.3,{emo:'sly',l:[-128,-190],r:[60,-190],look:[-.7,-.1],lh:'open'}))},
 ouch(){return frame(`<g style="filter:blur(5px)">${SETS.street()+stall(170,850,820,{})+sign(580,112,700,216,'ఒకటి కొంటే','పది ఫ్రీ!','#c81f2b',78,104)}</g>`+put('chunnu',420,1010,1.5,{emo:'shock',l:[-118,-330],r:[118,-330],lh:'open',rh:'open',le:60,re:60,sweat:1})+put('munnu',800,1010,1.5,{emo:'worry',l:[-60,-170],r:[60,-170],tear:1})
   +G(1210,1010,1,[0,1,2,3,4,5,6,7,8,9].map(i=>kite((i%2?26:-18)-20,-560-i*44,1.05,['#ff4d4d','#3aa0ff','#36b37e','#ffd23c','#c05cff'][i%5],i%2?'#fff':'#ffe9a8',(i%3-1)*10+84,0,0)).join(''))+put('bosu',1230,1010,1.4,{emo:'laugh',l:[-128,-400],r:[128,-400],lh:'open',rh:'open',look:[0,0]}),[820,600,1.16])},
 night(){return frame(SETS.night()+house(330,830,1160,'#d99a4c')+R(500,828,820,56,'#c96a3a')+R(440,884,940,60,'#b0532a')+muggu(470,914,840)
   +`<circle cx="1230" cy="560" r="330" fill="url(#lamp)"/>`+P('M1230 420 V500','none',5)+P('M1200 500 H1260 L1272 570 H1188Z','#ffdf7e')+P('M1190 500 H1270','none',12)
   +put('chunnu',700,960,1.25,{emo:'sad',l:[-40,-150],r:[40,-150],look:[0,.6],tilt:-6})+put('munnu',930,965,1.25,{emo:'sad',l:[-60,-120],r:[60,-120],tear:1,look:[.6,-.2]})+put('ammamma',1240,970,1.3,{emo:'talk',l:[-112,-190],r:[150,-330],rh:'point',lh:'open',look:[-.7,.1]})+piggy(480,1000,1.1),[900,560,1.08])},
 thumb(){return frame(`<g style="filter:blur(3px)">${SETS.street()}</g>`+put('chunnu',430,1290,2.1,{emo:'shock',l:[-150,-330],r:[150,-330],lh:'open',rh:'open',le:60,re:60})+put('bosu',1500,1300,1.95,{emo:'laugh',l:[-130,-250],r:[130,-250]})
   +G(965,1060,1,[0,1,2,3,4,5,6].map(i=>kite(i%2?30:-30,-70-i*82,1.5,['#ff4d4d','#3aa0ff','#36b37e','#ffd23c','#c05cff'][i%5],'#fff',(i%3-1)*8+84,0,0)).join(''))
   +`<g transform="translate(960 142) rotate(-2)">${P('M-700 -82 Q0 -106 700 -82 L720 74 Q0 96 -716 78Z','#ff9d1e',9)}</g>`+T(960,184,'ఒకటి కొంటే పది ఫ్రీ!',128,'#fff',O,26,'middle',-2),[960,540,1])}
};
