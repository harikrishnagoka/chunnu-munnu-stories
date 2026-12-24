// People and animals: built from code, posed as a pure function of time.
import * as THREE from 'three';
export const V=(x,y,z)=>new THREE.Vector3(x,y,z), mix=(a,b,k)=>a+(b-a)*k, clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>{x=clamp(x);return x*x*(3-2*x)};
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.78,metalness:0,...o});
export function mesh(g,m,x=0,y=0,z=0,sx=1,sy=sx,sz=sx){const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.castShadow=true;o.receiveShadow=true;return o}
export function ctex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}
const SPH=new THREE.SphereGeometry(1,28,20), LOW=new THREE.SphereGeometry(1,14,10);
const cap=(r,l)=>new THREE.CapsuleGeometry(r,l,6,14);
function headDeform(g,k=1){const p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const q=((y/k)+.38)/.42,c=Math.exp(-q*q);x*=1+.13*c;z*=1+.05*c;if(y>0){y*=1.04}p.setXYZ(i,x,y,z)}g.computeVertexNormals();return g}
const HEAD=headDeform(new THREE.SphereGeometry(1,44,32));
const FACE=headDeform(new THREE.SphereGeometry(1.012,40,20,Math.PI/2-.85,1.7,1.5,1.0),1.012);
// shell over the head that shows only where keep(angleFromFront,y) is true (hair, beard)
function shell(r,edge,ripple=.02,drop=0,below=false){const g=new THREE.SphereGeometry(r,72,48);headDeform(g,r);const p=g.attributes.position;
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const a=Math.atan2(x,z),e=edge(a),d=below?e-y:y-e,k=ease(d/.12+.35);
  const s=mix(.86,1+ripple*Math.sin(a*17+y*5)+ripple*.7*Math.sin(a*29-y*9),k);x*=s;z*=s;y*=mix(.8,1,k);if(below&&y<-.45)y=-.45+(y+.45)*(1+drop*k*Math.max(0,Math.cos(a)));p.setXYZ(i,x,y,z)}
 g.computeVertexNormals();return g}
const BOYHAIR=shell(1.09,a=>{const f=Math.abs(a);return f<.95?.47-.06*Math.cos(a*3):mix(.45,-.42,ease((f-.95)/1.2))},.022);
const OLDHAIR=shell(1.06,a=>{const f=Math.abs(a);return f<1?.5:mix(.5,-.35,ease((f-1)/1.1))},.008);
const MENHAIR=shell(1.05,a=>{const f=Math.abs(a);return f<1?.55:mix(.55,-.3,ease((f-1)/1))},.014);
const BEARD=(d)=>shell(1.07,a=>{const f=Math.abs(a);return f<.75?-.6:mix(-.6,.05,ease((f-.75)/.6))-(f>1.65?3:0)},.02,d,true);
// ---- mouth: a transparent patch on the face, redrawn per mood and opening
const MT={};
export function mouthTex(mood,o,lip){const k=mood+o+lip;if(MT[k])return MT[k];return MT[k]=ctex(512,300,(g)=>{const x=256,y=118;g.lineCap='round';g.lineJoin='round';
 for(const s of[-1,1]){const q=g.createRadialGradient(x+s*158,y-14,4,x+s*158,y-14,52);q.addColorStop(0,'rgba(235,90,70,.34)');q.addColorStop(1,'rgba(235,90,70,0)');g.fillStyle=q;g.fillRect(0,0,512,300)}
 const w={happy:66,laugh:78,sad:46,angry:50,shock:34,neutral:44,sly:56,scared:46}[mood]||50,c={happy:26,laugh:20,sad:-22,angry:-16,shock:0,neutral:8,sly:14,scared:-10}[mood]||8;
 let op=[0,16,32,48][o];if(mood==='laugh')op=Math.max(op,40);if(mood==='shock')op=Math.max(op,34);if(mood==='happy'&&o===0)op=12;
 const L=x-w,Rr=x+w;g.lineWidth=9;g.strokeStyle=lip;
 if(op<6){g.beginPath();g.moveTo(L,y-c*.35);if(mood==='sly')g.quadraticCurveTo(x+10,y+c*1.5,Rr,y-c*1.3);else g.quadraticCurveTo(x,y+c*1.6,Rr,y-c*.35);g.stroke();return}
 const top=()=>{g.moveTo(L,y-c*.35);if(mood==='shock')g.bezierCurveTo(L,y-op*.9,Rr,y-op*.9,Rr,y);else g.quadraticCurveTo(x,y+c*.55,Rr,y-c*.35)};
 const path=()=>{top();if(mood==='sad'||mood==='scared'||mood==='angry')g.bezierCurveTo(Rr,y+op,L,y+op,L,y-c*.35);else g.bezierCurveTo(Rr-4,y+op*1.5+c*.3,L+4,y+op*1.5+c*.3,L,y-c*.35);g.closePath()};g.beginPath();path();g.fillStyle='#5a1714';g.fill();
 g.save();g.clip();g.fillStyle='#fff';g.fillRect(L,y-c*.35-24,w*2,(mood==='shock'?-8:0)+24+c*.45+9);g.fillStyle='#e0685f';g.beginPath();g.ellipse(x,y+op*1.25+c*.2,w*.55,op*.5,0,0,7);g.fill();g.restore();g.beginPath();path();g.stroke()})}
// ---- moods: brow angle, brow height, lid, iris size, eye size
const MOOD={happy:[-.06,.03,-.95,1,1],laugh:[-.05,.07,-.9,1,1],sad:[-.42,.04,-.55,1,1],angry:[.5,-.08,-.42,.92,1],shock:[-.12,.15,-1.3,.72,1.18],neutral:[0,0,-.85,1,1],sly:[.26,-.03,-.2,1,1],scared:[-.46,.12,-1.2,.72,1.12]};
function cloth(kind,c,c2){return ctex(512,256,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.textAlign='center';
 if(kind==='chunnu'){g.fillStyle='#fff';for(let i=-2;i<=2;i++){g.save();g.translate(256,118);g.rotate(i*.35);g.beginPath();g.ellipse(0,-30,6,18,0,0,7);g.fill();g.restore()}g.fillStyle='#d8322a';for(let i=-2;i<=2;i++)g.fillRect(256+i*13-4,112,8,22-Math.abs(i)*4);g.fillStyle='#3a2a20';g.font='900 15px sans-serif';g.fillText('LIGHTS, CAMERA,',256,152);g.font='900 34px sans-serif';g.fillText('BED!',256,184)}
 if(kind==='knit'){g.strokeStyle=c2;g.lineWidth=2.4;for(let y=0;y<h+8;y+=9)for(let x=0;x<w;x+=12){g.beginPath();g.moveTo(x,y);g.lineTo(x+6,y+6);g.lineTo(x+12,y);g.stroke()}}
 if(kind==='dots'){g.fillStyle=c2;for(let y=12;y<h;y+=30)for(let x=(y/30&1)*16;x<w;x+=32){g.beginPath();g.arc(x,y,5,0,7);g.fill()}}
 if(kind==='toys'){const q=['#e04a3a','#3a78c8','#f0a020','#48a860'];for(let i=0;i<70;i++){g.save();g.translate((i*97)%w,(i*53)%h);g.rotate(i);g.fillStyle=q[i%4];g.fillRect(-4,-9,8,18);g.restore()}}
 if(kind==='stripes'){g.fillStyle=c2;for(let x=0;x<w;x+=32)g.fillRect(x,0,12,h)}
 if(kind==='border'){g.fillStyle=c2;g.fillRect(0,h-46,w,46);g.fillStyle='#f3c747';g.fillRect(0,h-54,w,6);g.fillRect(0,h-12,w,5);g.fillStyle=c2;for(let y=20;y<h-70;y+=36)for(let x=(y/36&1)*18;x<w;x+=36){g.beginPath();g.arc(x,y,3.4,0,7);g.fill()}}
 if(kind==='vest'){g.fillStyle=c2;g.fillRect(0,0,196,h);g.fillRect(316,0,196,h);g.fillStyle='#f3c747';g.fillRect(192,0,6,h);g.fillRect(314,0,6,h)}})}
const KID={leg:.42,torso:.43,sh:.17,head:.27,aU:.165,aL:.15,limb:.058,neck:.03,hand:.062}, ADULT={leg:.74,torso:.6,sh:.235,head:.25,aU:.27,aL:.25,limb:.062,neck:.06,hand:.068};
export const CAST={
 chunnu:{kid:1,s:1.08,skin:'#a9683f',hair:'boy',hc:'#1d1310',shirt:['chunnu','#f7c51e'],sleeve:'#f7c51e',belly:1.2,bottom:'shorts',bc:['toys','#efe3cf'],shoe:'#2f6fd0',print:1},
 munnu:{kid:1,s:.93,skin:'#c98456',hair:'part',hc:'#38221a',shirt:['knit','#3f74c4','#2c5597'],sleeve:'#3f74c4',belly:.98,bottom:'shorts',bc:['plain','#26365c'],shoe:'#3a86e0'},
 chinni:{kid:1,s:.95,skin:'#c08053',hair:'pig',hc:'#1d1310',shirt:['dots','#f0588a','#ffe1ec'],sleeve:'#f0588a',belly:.95,bottom:'skirt',bc:['dots','#f0588a','#ffe1ec'],shoe:'#c8324e',girl:1},
 ramu:{kid:1,s:1,skin:'#8f5735',hair:'boy',hc:'#17100d',shirt:['plain','#e9e2d2'],sleeve:'#e9e2d2',belly:.9,bottom:'shorts',bc:['plain','#7a6a50'],shoe:null},
 ammamma:{s:.9,skin:'#b87a50',hair:'bun',hc:'#c9c6c2',shirt:['plain','#b8313b'],sleeve:'#b8313b',belly:1.12,bottom:'saree',bc:['border','#2f8a4c','#b8313b'],glasses:1,bindi:1,girl:1,old:1},
 amma:{s:.95,skin:'#bd7d52',hair:'bun',hc:'#1d1310',shirt:['plain','#e2a51e'],sleeve:'#e2a51e',belly:1,bottom:'saree',bc:['border','#c8325c','#e2a51e'],bindi:1,girl:1},
 nanna:{s:1,skin:'#a4693f',hair:'men',hc:'#1a1210',shirt:['plain','#f4efe2'],sleeve:'#f4efe2',belly:1.02,bottom:'dhoti',bc:['border','#fbf7ec','#b8313b'],mous:'#1a1210',towel:'#d8382f'},
 trader:{s:1.02,skin:'#b9774a',hair:'men',hc:'#1a1210',shirt:['vest','#f3e6c4','#7b2a8f'],sleeve:'#f3e6c4',belly:1.62,bottom:'dhoti',bc:['border','#fff3d6','#7b2a8f'],mous:'#1a1210',curl:1,hat:'turban',hatc:'#d8382f',chain:1},
 thief:{s:.98,skin:'#9a6039',hair:'men',hc:'#120c0a',shirt:['stripes','#3b3f4a','#5b6070'],sleeve:'#3b3f4a',belly:.95,bottom:'pants',bc:['plain','#2a2d38'],mous:'#120c0a',hat:'scarf',hatc:'#6a4aa0'},
 sage:{s:1.02,skin:'#a96c44',hair:'men',hc:'#f1efe9',shirt:['plain','#ee7a1a'],sleeve:null,belly:.98,bottom:'robe',bc:['plain','#ee7a1a'],mous:'#f1efe9',beard:1.5,beardc:'#f1efe9',topknot:1,beads:1,tilak:1,old:1},
 king:{s:1.05,skin:'#b87749',hair:'men',hc:'#1a1210',shirt:['vest','#e8b22a','#a3202c'],sleeve:'#a3202c',belly:1.2,bottom:'robe',bc:['border','#a3202c','#e8b22a'],mous:'#1a1210',curl:1,hat:'crown',chain:1},
 thatha:{s:.93,skin:'#a4693f',hair:'bald',hc:'#eceae6',shirt:['plain','#efe9da'],sleeve:'#efe9da',belly:1.05,bottom:'dhoti',bc:['border','#f7f1e2','#2f6f4a'],mous:'#eceae6',glasses:1,old:1,towel:'#3f8f5a'},
 poor:{s:.93,skin:'#96603a',hair:'bald',hc:'#e2dfda',shirt:['plain','#9a8a72'],sleeve:'#9a8a72',belly:.86,bottom:'dhoti',bc:['plain','#b5a68c'],mous:'#e2dfda',beard:.5,beardc:'#e2dfda',old:1},
 teacher:{s:.98,skin:'#b87a50',hair:'men',hc:'#1a1210',shirt:['plain','#8fc3e8'],sleeve:'#8fc3e8',belly:1.05,bottom:'pants',bc:['plain','#4a4f63'],mous:'#1a1210',glasses:1},
 devi:{s:1.02,skin:'#d79a6b',hair:'long',hc:'#1d1310',shirt:['plain','#3fb6c8'],sleeve:'#3fb6c8',belly:.95,bottom:'saree',bc:['border','#52cfe0','#f3c747'],hat:'crown',bindi:1,girl:1,chain:1},
 guard:{s:1.04,skin:'#9a6039',hair:'men',hc:'#120c0a',shirt:['vest','#d9822b','#5a3a1c'],sleeve:'#d9822b',belly:1.15,bottom:'dhoti',bc:['plain','#e8dcc0'],mous:'#120c0a',curl:1,hat:'turban',hatc:'#2f6f4a'},
 cook:{s:1,skin:'#b0713f',hair:'men',hc:'#1a1210',shirt:['plain','#fdfdfa'],sleeve:'#fdfdfa',belly:1.5,bottom:'dhoti',bc:['border','#eef3f8','#2a66b0'],mous:'#1a1210',curl:1,hat:'cap',hatc:'#fdfdfa'}};
export function person(type){const o=CAST[type],D=o.kid?KID:ADULT,g=new THREE.Group(),body=new THREE.Group();g.add(body);const skin=M(o.skin),skinD=M(new THREE.Color(o.skin).multiplyScalar(.86)),hm=M(o.hc,{roughness:.55});
 const hip=new THREE.Group();hip.position.y=D.leg;body.add(hip);const chest=new THREE.Group();hip.add(chest);
 const T=D.torso,sw=D.sh,b=o.belly,sm=o.shirt[0]==='plain'?M(o.shirt[1]):M('#fff',{map:cloth(...o.shirt)});
 const prof=[[0,-.03],[.86*b,-.03],[.98*b,.1],[1.0*mix(1,b,.9),.3],[.96*mix(1,b,.55),.55],[.86,.78],[.6,.93],[.3,1],[0,1.01]].map(p=>new THREE.Vector2(p[0]*sw*.98,p[1]*T));
 const torso=mesh(new THREE.LatheGeometry(new THREE.SplineCurve(prof).getPoints(26).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y)),36,Math.PI),sm,0,0,0,1,1,.82);chest.add(torso);
 if(!o.sleeve&&type==='sage')chest.add(mesh(new THREE.SphereGeometry(sw*.5,16,12),skin,sw*.42,T*.86,0,1,.7,.8));
 chest.add(mesh(cap(sw*.3,D.neck+.06),skin,0,T+.01,0));
 const arm=s=>{const S=new THREE.Group();S.position.set(s*sw*.92,T*.86,0);chest.add(S);S.add(mesh(cap(D.limb,D.aU),skin,0,-D.aU/2,0));if(o.sleeve){S.add(mesh(new THREE.CapsuleGeometry(D.limb*1.32,D.aU*.42,6,16),M(o.sleeve),0,-D.aU*.26,0))}
  const E=new THREE.Group();E.position.y=-D.aU-.01;S.add(E);E.add(mesh(cap(D.limb*.92,D.aL),skin,0,-D.aL/2,0));const H=new THREE.Group();H.position.y=-D.aL-.04;E.add(H);H.add(mesh(SPH,skin,0,0,0,D.hand,D.hand*1.08,D.hand*.8));H.add(mesh(SPH,skin,-s*D.hand*.75,.012,D.hand*.45,D.hand*.36,D.hand*.55,D.hand*.36));for(let i=-1;i<2;i++)H.add(mesh(SPH,skin,i*D.hand*.55,-D.hand*(1-.08*Math.abs(i)),D.hand*.12,D.hand*.31,D.hand*.5,D.hand*.34));
  if(o.girl)for(let i=0;i<2;i++){const q=mesh(new THREE.TorusGeometry(D.limb*1.02,.011,8,20),M(i?'#d8382f':'#f3c747',{roughness:.3,metalness:.4}),0,-D.aL*.86+i*.026,0);q.rotation.x=Math.PI/2;E.add(q)}
  return{S,E,H}};
 const L=arm(-1),R=arm(1);
 const bt=o.bc[0]==='plain'?M(o.bc[1]):M('#fff',{map:cloth(...o.bc)}),long=['pants'].includes(o.bottom);
 const leg=s=>{const S=new THREE.Group();S.position.set(s*sw*.48,0,0);hip.add(S);const u=D.leg*.5;S.add(mesh(cap(D.limb*1.18,u*.8),long?bt:skin,0,-u/2,0));if(o.bottom==='shorts')S.add(mesh(new THREE.CylinderGeometry(sw*.56*Math.sqrt(b),sw*.6*Math.sqrt(b),u*.98,18),bt,0,-u*.42,0));
  const K=new THREE.Group();K.position.y=-u;S.add(K);K.add(mesh(cap(D.limb*(long?1.16:1),u*.72),long?bt:skin,0,-u*.42,0));const sh=o.shoe?M(o.shoe):skinD;K.add(mesh(SPH,sh,0,-u+.045,.045,D.limb*1.15,.05,D.limb*2));if(o.shoe)K.add(mesh(SPH,M('#fff'),0,-u+.016,.048,D.limb*1.22,.022,D.limb*2.1));return{S,K}};
 const LL=leg(-1),LR=leg(1);if(o.bottom==='shorts'||long)hip.add(mesh(SPH,bt,0,0,0,sw*.96*Math.sqrt(b)*1.02,.085,sw*.84*Math.sqrt(b)));
 let skirt=null;if(['skirt','saree','robe','dhoti'].includes(o.bottom)){const len=o.bottom==='skirt'?D.leg*.55:o.bottom==='dhoti'?D.leg*.74:D.leg*.94,fl={skirt:1.75,saree:1.3,robe:1.42,dhoti:1.16}[o.bottom];const p=[];for(let i=0;i<=10;i++){const k=i/10;p.push(new THREE.Vector2(sw*Math.sqrt(b)*mix(1,fl,Math.pow(k,.8)),-len*k))}
  skirt=mesh(new THREE.LatheGeometry(p,40,Math.PI),bt.clone(),0,.03,0,1,1,.86);skirt.material.side=THREE.DoubleSide;hip.add(skirt)}
 if(o.bottom==='saree'||type==='sage'){const pal=mesh(new THREE.TorusGeometry(sw*1.02,sw*.34,10,30,Math.PI*1.12),M(o.bottom==='saree'?o.bc[1]:'#ee7a1a'),0,T*.5,.0,1,1.28,.62);pal.rotation.set(0,.0,.95);chest.add(pal)}
 if(o.towel){const t=mesh(new THREE.CapsuleGeometry(.05,.34,6,12),M(o.towel),-sw*.62,T*.72,sw*.42,1,1,.5);t.rotation.set(-.24,0,.05);chest.add(t);chest.add(mesh(SPH,M(o.towel),-sw*.62,T*.97,0,.06,.045,sw*.62))}
 if(o.chain){const c=mesh(new THREE.TorusGeometry(sw*.52,.016,8,30),M('#ffcf3a',{metalness:.7,roughness:.25}),0,T*.8,sw*.2);c.rotation.x=1.15;chest.add(c);chest.add(mesh(SPH,M('#ffcf3a',{metalness:.7,roughness:.25}),0,T*.58,sw*.98*mix(1,b,.5)*.84,.036))}
 if(o.beads){const c=mesh(new THREE.TorusGeometry(sw*.56,.02,8,22),M('#6b3a1c'),0,T*.76,sw*.22);c.rotation.x=1.1;chest.add(c)}
 // head, in units of head radius
 const hr=D.head,neck=new THREE.Group();neck.position.y=T+D.neck;chest.add(neck);const head=new THREE.Group();head.position.y=hr*.92;head.scale.setScalar(hr);neck.add(head);
 head.add(mesh(HEAD,skin));const mm=new THREE.MeshStandardMaterial({transparent:true,roughness:.7,map:mouthTex('happy',0,'#6b2a20'),depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2});const face=new THREE.Mesh(FACE,mm);face.receiveShadow=true;face.renderOrder=2;if(o.mous)face.rotation.x=.13;head.add(face);
 for(const s of[-1,1]){head.add(mesh(SPH,skin,s*1.03,-.06,-.02,.12,.23,.17));head.add(mesh(SPH,skinD,s*1.08,-.06,.04,.07,.14,.09));if(o.girl)head.add(mesh(LOW,M('#f3c747',{metalness:.6,roughness:.3}),s*1.08,-.32,.05,.055))}
 head.add(mesh(SPH,skin,0,-.15,1.0,o.old?.17:.135,.115,.13));
 const eyes=[],dark=M(o.old&&o.hc!=='#1d1310'?'#8d8a86':'#1b1210',{roughness:.6});
 for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*.37,.1,.845);E.rotation.y=s*.3;head.add(E);const wh=mesh(SPH,M('#fff',{roughness:.25}),0,0,0,.215,.245,.13);wh.castShadow=false;E.add(wh);const I=new THREE.Group();E.add(I);
  const ir=mesh(SPH,M('#6b3a17',{roughness:.2}),0,0,.098,.132,.142,.045);const pu=mesh(SPH,M('#0d0705',{roughness:.15}),0,0,.122,.082,.09,.032);const hl=mesh(LOW,new THREE.MeshBasicMaterial({color:'#fff'}),.045,.055,.15,.034);const h2=mesh(LOW,new THREE.MeshBasicMaterial({color:'#fff'}),-.04,-.04,.148,.016);[ir,pu,hl,h2].forEach(q=>{q.castShadow=false;I.add(q)});
  const lid=new THREE.Mesh(new THREE.SphereGeometry(1,24,12,0,Math.PI*2,0,Math.PI/2),skin);lid.scale.set(.232,.262,.2);E.add(lid);
  const lash=mesh(new THREE.TorusGeometry(.215,.02,8,24,Math.PI*.86),M('#1b1210'),0,.012,.052,1,1.14,1);lash.rotation.z=Math.PI*.07;E.add(lash);
  const shut=mesh(new THREE.TorusGeometry(.17,.026,8,20,Math.PI*.8),M('#1b1210'),0,.05,.11);shut.rotation.z=Math.PI*1.1;E.add(shut);
  const br=mesh(new THREE.TorusGeometry(.3,.04,8,16,1.15),dark,s*.4,.17,.9);br.rotation.set(-.1,s*.32,Math.PI/2-.575);head.add(br);eyes.push({E,I,lid,lash,shut,wh,br,s})}
 const HS={boy:BOYHAIR,part:BOYHAIR,pig:BOYHAIR,men:MENHAIR,bun:OLDHAIR,long:OLDHAIR}[o.hair];if(HS)head.add(mesh(HS,hm));
 if(o.hair==='boy'||o.hair==='part'){const q=o.hair==='part'?-1:1;for(let i=0;i<7;i++){const k=i/6,a=mix(-.95,.85,k)*q;const l=mesh(SPH,hm,Math.sin(a)*.9,.6+.17*Math.sin(k*3.1),Math.cos(a)*.82,.3,.135,.17);l.rotation.set(-.45,a,q*(.55-.35*k));head.add(l)}for(let i=0;i<4;i++){const t=mesh(new THREE.ConeGeometry(.055,.26,6),hm,-.2*q+i*.09,1.1-.02*i,-.3-.05*i);t.rotation.z=(.5-i*.32);head.add(t)}}
 if(o.hair==='pig'){for(const s of[-1,1]){head.add(mesh(SPH,hm,s*1.05,.32,-.35,.3,.36,.3));head.add(mesh(SPH,hm,s*1.2,-.02,-.38,.2,.34,.2));const r=mesh(new THREE.TorusGeometry(.14,.06,8,16),M('#ffd23a'),s*.95,.42,-.3);r.rotation.y=1.2*s;head.add(r)}for(let i=0;i<5;i++){const a=-.6+i*.3,l=mesh(SPH,hm,Math.sin(a)*.86,.6,Math.cos(a)*.86,.2,.2,.13);l.rotation.set(-.4,a,0);head.add(l)}}
 if(o.hair==='bun'){head.add(mesh(SPH,hm,0,.28,-1.14,.44,.42,.36));if(!o.old)for(let i=0;i<9;i++){const a=i/9*6.28;head.add(mesh(LOW,M('#fff'),Math.cos(a)*.4,.28+Math.sin(a)*.38,-1.02,.09))}}
 if(o.hair==='long'){const l=mesh(SPH,hm,0,-.55,-.62,.92,1.45,.5);head.add(l)}
 if(o.hair==='bald')for(const s of[-1,1])head.add(mesh(SPH,hm,s*.92,.02,-.4,.2,.36,.42));
 if(o.topknot)head.add(mesh(SPH,hm,0,1.2,-.1,.32,.36,.32));
 if(o.beard){head.add(mesh(BEARD(o.beard),M(o.beardc,{roughness:.9}),0,0,.0))}
 if(o.mous){const mm2=M(o.mous,{roughness:.7});for(const s of[-1,1]){const q=mesh(SPH,mm2,s*.19,-.28,.99,.23,.07,.08);q.rotation.set(0,s*.25,s*(o.curl?.28:-.22));head.add(q);if(o.curl){const c=mesh(SPH,mm2,s*.4,-.2,.93,.13,.05,.055);c.rotation.set(0,s*.4,s*.95);head.add(c)}}}
 if(o.glasses){const gm=M('#2a2320',{roughness:.35});for(const s of[-1,1])head.add(mesh(new THREE.TorusGeometry(.285,.024,8,30),gm,s*.36,.08,1.06));const br=mesh(cap(.022,.1),gm,0,.12,1.1);br.rotation.z=Math.PI/2;head.add(br)}
 if(o.bindi)head.add(mesh(LOW,M('#c8202c'),0,.42,.965,.062,.062,.03));if(o.tilak)for(let i=0;i<3;i++)head.add(mesh(LOW,M('#fff'),0,.42+i*.1,.955-i*.04,.24,.026,.03));
 if(o.hat==='turban'){const tm=M(o.hatc);head.add(mesh(SPH,tm,0,.72,-.06,1.04,.52,1.02));for(let i=0;i<4;i++){const q=mesh(new THREE.TorusGeometry(.92-.06*i,.17,10,36),tm,0,.52+i*.13,-.04);q.rotation.set(Math.PI/2+.12*(i%2?1:-1),.1*(i%2?1:-1),0);head.add(q)}head.add(mesh(SPH,M('#ffcf3a',{metalness:.6,roughness:.3}),0,.74,1.0,.12))}
 if(o.hat==='scarf'){const q=mesh(new THREE.TorusGeometry(.98,.13,10,36),M(o.hatc),0,.5,0);q.rotation.x=Math.PI/2+.1;head.add(q);const e=mesh(SPH,M(o.hatc),.95,.4,-.5,.12,.3,.1);e.rotation.z=.6;head.add(e)}
 if(o.hat==='cap'){head.add(mesh(new THREE.CylinderGeometry(.9,1.0,.46,30),M(o.hatc),0,.78,-.05));head.add(mesh(SPH,M(o.hatc),0,1.05,-.05,1.03,.34,1.03))}
 if(o.hat==='crown'){const gm=M('#ffc92e',{metalness:.65,roughness:.28}),q=mesh(new THREE.CylinderGeometry(.9,.84,.34,30,1,true),gm,0,.82,-.04);q.material.side=THREE.DoubleSide;head.add(q);for(let i=0;i<9;i++){const a=i/9*6.283;const c=mesh(new THREE.ConeGeometry(.15,.4,8),gm,Math.sin(a)*.87,1.13,-.04+Math.cos(a)*.87);head.add(c);head.add(mesh(LOW,M(i%2?'#d8203c':'#2a8ad8',{roughness:.2}),Math.sin(a)*.93,.84,-.04+Math.cos(a)*.93,.075))}}
 const tears=[];for(const s of[-1,1])for(let i=0;i<2;i++){const t=mesh(LOW,M('#9fd8ff',{roughness:.1,emissive:'#3a78b0',emissiveIntensity:.35}),0,0,0,.07,.1,.06);t.visible=false;head.add(t);tears.push({t,s,i})}
 const H=(D.leg+D.torso+D.neck+hr*1.95)*o.s;g.scale.setScalar(o.s);
 return{g,body,hip,chest,neck,head,L,R,LL,LR,eyes,face:mm,tears,skirt,o,D,H,kind:'person',lip:o.kid||o.girl?'#8a3a2c':'#5e2a20',headY:(D.leg+D.torso+D.neck+hr*.95)*o.s}}
// ---------------------------------------------------------------- poses: [shoulderX, shoulderOut, elbow] per arm; leg [hip, knee]
const S=Math.sin,A=Math.abs;
const POSE={
 idle:t=>({L:[.04,.13,-.18+.03*S(t*2)],R:[.04,.13,-.18+.03*S(t*2+1)],hd:[.02*S(t*1.3),0,.02*S(t*.9)]}),
 cheer:t=>({L:[-2.6,.95+.14*S(t*9),-.3],R:[-2.6,.95-.14*S(t*9),-.3],y:.13*A(S(t*6)),LL:[-.12,.25*A(S(t*6+1.5))],LR:[.02,.25*A(S(t*6+1.5))],hd:[-.12,0,.06*S(t*6)]}),
 cry:t=>({L:[-1.62,-.3,-2.05],R:[-1.62,-.3,-2.05],hd:[.3+.03*S(t*14),0,.06*S(t*3)],lean:.1+.012*S(t*14)}),
 point:t=>({L:[.05,.13,-.2],R:[-1.42+.03*S(t*5),.12,-.08],lean:.05}),
 pointL:t=>({R:[.05,.13,-.2],L:[-1.42+.03*S(t*5),.12,-.08],lean:.05}),
 up:t=>({L:[.05,.13,-.2],R:[-2.35+.03*S(t*5),.55,-.1],hd:[-.32,0,0]}),
 lookup:t=>({L:[.05,.16,-.2],R:[.05,.16,-.2],hd:[-.42,0,.03*S(t)]}),
 lookdown:t=>({L:[.05,.13,-.2],R:[.05,.13,-.2],hd:[.42,0,0],lean:.08}),
 wave:t=>({L:[.05,.13,-.2],R:[-.1,2.55+.05*S(t*8),-.3-.45*S(t*8)],hd:[0,0,.08]}),
 hold:t=>({L:[.05,.13,-.2],R:[-.85,.05,-.95+.03*S(t*2)]}),
 carry:t=>({L:[-.95,-.1,-.75],R:[-.95,-.1,-.75+.03*S(t*2)],lean:-.04}),
 give:t=>({L:[-1.22,-.06,-.28],R:[-1.22,-.06,-.28],lean:.1}),
 shock:t=>({L:[-.95,.75,-1.25],R:[-.95,.75,-1.25],lean:-.13,hd:[-.08,0,.015*S(t*22)]}),
 scared:t=>({L:[-1.35,-.18,-2.1],R:[-1.35,-.18,-2.1],lean:-.06,x:.008*S(t*42),LL:[-.1,.3],LR:[-.1,.3],y:-.03}),
 think:t=>({L:[-.45,-.25,-1.35],R:[-1.02,-.22,-2.2],hd:[.03,.12,.13]}),
 angry:t=>({L:[.12,.4,-1.0],R:[-1.75,.25,-1.15+.28*S(t*11)],lean:.12,hd:[.05,0,.03*S(t*11)]}),
 akimbo:t=>({L:[.25,.62,-1.35],R:[.25,.62,-1.35],lean:-.05}),
 pray:t=>({L:[-.92,-.34,-1.5],R:[-.92,-.34,-1.5],hd:[.22,0,0],lean:.05}),
 bow:t=>({L:[-.92,-.34,-1.5],R:[-.92,-.34,-1.5],hd:[.3,0,0],lean:.55}),
 sit:t=>({L:[-.5,.06,-.75],R:[-.5,.06,-.75],LL:[-1.5,1.45],LR:[-1.5,1.45],sit:1}),
 floor:t=>({L:[-.55,.12,-.7],R:[-.55,.12,-.7],LL:[-1.55,.25],LR:[-1.45,.2],floor:1}),
 sleep:t=>({L:[-.1,.12,-.3],R:[-.5,-.1,-1.2],lie:1,hd:[.08,.25,0],br:.02*S(t*1.8)}),
 fall:t=>({L:[-1.8,.7,-.3],R:[-1.8,.7,-.3],LL:[-1.3,.3],LR:[-1.1,.5],floor:1,lean:-.45,hd:[.2,0,0]}),
 work:t=>({L:[-1.35-.55*S(t*5),-.1,-.5],R:[-1.35-.55*S(t*5),-.1,-.5],lean:.22-.14*S(t*5)}),
 stir:t=>({L:[.05,.13,-.3],R:[-1.02+.16*S(t*5),.05+.16*Math.cos(t*5),-.7],lean:.14}),
 laugh:t=>({L:[-.55,-.28,-1.5],R:[-.55,-.28,-1.5],lean:-.12+.05*S(t*13),hd:[-.16+.05*S(t*13),0,.04*S(t*6)],y:.012*A(S(t*13))}),
 dance:t=>({L:[-1.6+.5*S(t*6),.7,-1.2],R:[-1.6-.5*S(t*6),.7,-1.2],y:.07*A(S(t*6)),yaw:.45*S(t*3),LL:[-.35*Math.max(0,S(t*6)),.6*Math.max(0,S(t*6))],LR:[-.35*Math.max(0,-S(t*6)),.6*Math.max(0,-S(t*6))],hd:[0,0,.14*S(t*6)]}),
 flute:t=>({L:[-1.25,-.25,-1.75],R:[-1.25,.35,-1.9],hd:[.05,0,.12+.05*S(t*2.5)]}),
 pull:t=>({L:[-1.3,-.05,-.3],R:[-1.3,-.05,-.3],lean:-.3+.07*S(t*7),LL:[-.35,.3],LR:[.25,.2]}),
 fly:t=>({L:[-2.6,.25,-.1],R:[-2.6,.25,-.1],LL:[.25+.12*S(t*5),.3],LR:[.25-.12*S(t*5),.3],lean:.35,hd:[-.4,0,0]}),
 hang:t=>({L:[-2.95,.08,-.05],R:[-2.95,.08,-.05],LL:[.1+.25*S(t*3),.35],LR:[.1-.25*S(t*3),.35],hd:[-.15,0,.05*S(t*3)]}),
 frozen:t=>({L:[-.8,.4,-1.0],R:[-2.2,.3,-.5],LL:[-.45,.5],LR:[.25,.35],lean:.1})};
const Z={L:[.04,.13,-.18],R:[.04,.13,-.18],LL:[0,0],LR:[0,0],hd:[0,0,0],y:0,x:0,lean:0,yaw:0,sit:0,floor:0,lie:0,br:0};
const full=(n,t)=>{const p=(POSE[n]||POSE.idle)(t);return{...Z,...p}};
const lp=(a,b,k)=>Array.isArray(a)?a.map((x,i)=>mix(x,b[i],k)):mix(a,b,k);
const blend=(a,b,k)=>{const o={};for(const q in Z)o[q]=lp(a[q],b[q],k);return o};
/** st:{t,pose,prev,pk,emo,talk(0..1),walk(phase|null),run,look(yaw),seed,gaze} */
export function posePerson(c,st){const t=st.freeze??(st.t+st.seed*3.7);let p=full(st.pose,t);if(st.pk<1)p=blend(full(st.prev,t),p,ease(st.pk));
 if(st.talk>.02&&['idle','akimbo','sit','floor'].includes(st.pose)){const k=st.gk*.9,a=[-.72+.18*S(t*3.1),.18+.08*S(t*2.3),-1.05+.28*S(t*3.7)],b=[-.5+.16*S(t*2.7+1),.16,-.95+.22*S(t*3.3+2)];p.R=lp(p.R,a,k);if(st.seed%2)p.L=lp(p.L,b,k)}
 if(st.walk!=null){const w=st.walk,r=st.run?1:.62,k=st.wk;const wL=[-.62*r*S(w),.75*r*Math.max(0,S(w+2.2))+.08],wR=[.62*r*S(w),.75*r*Math.max(0,-S(w+2.2))+.08];p.LL=lp(p.LL,wL,k);p.LR=lp(p.LR,wR,k);p.y+=.035*r*A(Math.cos(w))*k;if(!['carry','hold','cry','cheer','give','scared','flute','up','pray'].includes(st.pose)){p.L=lp(p.L,[.62*r*S(w),.12,st.run?-1.35:-.35],k);p.R=lp(p.R,[-.62*r*S(w),.12,st.run?-1.35:-.35],k)}p.lean+=(st.run?.2:.05)*k}
 const D=c.D;c.L.S.rotation.set(p.L[0],0,-p.L[1]);c.R.S.rotation.set(p.R[0],0,p.R[1]);c.L.E.rotation.set(p.L[2],0,p.L[1]<0?-p.L[1]*.9:0);c.R.E.rotation.set(p.R[2],0,p.R[1]<0?p.R[1]*.9:0);
 c.LL.S.rotation.x=p.LL[0];c.LL.K.rotation.x=p.LL[1];c.LR.S.rotation.x=p.LR[0];c.LR.K.rotation.x=p.LR[1];
 c.body.position.set(p.x,p.y-p.sit*(D.leg*.5)-p.floor*(D.leg-.09)+p.lie*.16,p.lie*-.6);c.body.rotation.set(-p.lie*Math.PI/2,p.yaw,0);c.chest.rotation.set(p.lean,0,0);const br=1+.012*S(t*2.1)+p.br;c.chest.scale.set(1,1,br);
 if(c.skirt){c.skirt.rotation.x=(p.sit+p.floor)*-.85;c.skirt.scale.set(1+.03*S(t*2),1-(p.sit+p.floor)*.25,.86)}
 const nod=st.talk*.07*S(t*8.5);c.neck.rotation.set(p.hd[0]*.8+nod-p.lean*.45,clamp(st.look||0,-.95,.95)+p.hd[1],p.hd[2]+st.talk*.035*S(t*4.3));
 const m=MOOD[st.emo]||MOOD.neutral,bt=((t+st.seed*1.31)%3.4),shut=st.pose==='sleep'||st.shut||(st.freeze==null&&st.emo!=='shock'&&bt<.13)||(st.emo==='laugh'&&st.pose==='laugh');
 const gx=.05*S(Math.floor(t/1.7)*2.4)+clamp(st.gaze||0,-1,1)*.06,gy=.022*S(Math.floor(t/2.1)*3.1);
 for(const e of c.eyes){const v=!shut;e.wh.visible=e.I.visible=e.lid.visible=e.lash.visible=v;e.shut.visible=!v;if(st.emo==='laugh'){e.shut.rotation.z=Math.PI*.1;e.shut.position.y=-.05}else{e.shut.rotation.z=Math.PI*1.1;e.shut.position.y=.05}
  e.E.scale.setScalar(m[4]);e.I.position.set(gx,gy,0);e.I.scale.set(m[3],m[3],1);e.lid.rotation.x=m[2];e.br.rotation.z=Math.PI/2-.575+e.s*m[0];e.br.position.y=.17+m[1]*(c.o.hat==='turban'?.45:1.1)-(c.o.hat==='turban'?.045:0)+st.talk*.012*S(t*5)}
 const o=st.talk<.06?0:st.talk<.3?1:st.talk<.62?2:3;const tx=mouthTex(st.emo,o,c.lip);if(c.face.map!==tx){c.face.map=tx}
 for(const q of c.tears){const u=(t*.75+q.i*.5+(q.s>0?.2:0))%1;q.t.visible=!!st.cry;q.t.position.set(q.s*(.5+.1*u),-.05-.85*u,.93-.18*u*u);q.t.scale.set(.065*(1-.3*u),.1,.055)}}
// ---------------------------------------------------------------- animals
const AN={cow:{c:'#f3ece0',s:1,leg:.42,len:.62,r:.33,neck:.34,head:[.19,.2,.27],sn:'#e8b7a4',horn:'#6b4a30',ear:.16,tail:1,spot:'#8a5a34',ud:1},
 calf:{c:'#e9c79a',s:.68,leg:.42,len:.5,r:.27,neck:.3,head:[.21,.22,.27],sn:'#f0c4b0',ear:.18,tail:1,spot:'#fff',bell:1},
 goat:{c:'#fbf7f0',s:.62,leg:.42,len:.5,r:.27,neck:.36,head:[.17,.19,.25],sn:'#f0c8b8',horn:'#8a7256',ear:.17,tail:.3,beard:1},
 dog:{c:'#c8864a',s:.52,leg:.36,len:.48,r:.22,neck:.3,head:[.22,.22,.24],sn:'#f3dcc0',ear:.18,flop:1,tail:.7,up:1,nose:1},
 cat:{c:'#e89a3c',s:.42,leg:.3,len:.42,r:.2,neck:.24,head:[.24,.22,.22],sn:'#ffe9d0',ear:.15,pt:1,tail:1.1,up:1,nose:1,strip:'#b86a1c'},
 donkey:{c:'#8d8078',s:.9,leg:.5,len:.55,r:.28,neck:.42,head:[.17,.2,.3],sn:'#d8cfc6',ear:.34,ups:1,tail:.8,nose:1},
 elephant:{c:'#8f9bb0',s:1.7,leg:.4,len:.52,r:.42,neck:.3,head:[.32,.34,.32],sn:null,big:1,trunk:1,tail:.5,fat:.13},
 lion:{c:'#e0a04a',s:.95,leg:.4,len:.55,r:.28,neck:.34,head:[.24,.25,.24],sn:'#f7dfb6',ear:.09,mane:'#8a4a1c',tail:.9,up:1,nose:1},
 monkey:{c:'#9a6538',s:.6,leg:.3,len:.34,r:.21,neck:.3,head:[.25,.25,.23],sn:'#f0c79a',ear:.13,rnd:1,tail:1.2,up:1,nose:1}};
export function animal(type){const o=AN[type],g=new THREE.Group(),b=new THREE.Group();g.add(b);const m=M(o.c),dk=M(new THREE.Color(o.c).multiplyScalar(.75)),y=o.leg+o.r*.8;
 const bd=mesh(cap(o.r,o.len),m,0,y,0);bd.rotation.x=Math.PI/2;b.add(bd);if(o.spot)for(const [x,yy,z,s]of[[.8,.25,.15,.5],[-.82,.2,-.2,.56],[.6,.62,-.3,.45],[-.5,.7,.3,.4]]){b.add(mesh(SPH,M(o.spot),x*o.r*.72,y+yy*o.r*.7,z*.9,s*o.r*.62,s*o.r*.62,s*o.r*.75))}
 if(o.strip)for(let i=0;i<4;i++){const s=mesh(new THREE.TorusGeometry(o.r*1.0,.022,6,24,Math.PI),M(o.strip),0,y,-.2+i*.13);b.add(s)}
 const legs=[];for(const[sx,sz]of[[-1,1],[1,1],[-1,-1],[1,-1]]){const L=new THREE.Group();L.position.set(sx*o.r*.58,y-o.r*.35,sz*o.len*.52);b.add(L);const f=o.fat||.062;L.add(mesh(cap(f,y-o.r*.35-f),m,0,-(y-o.r*.35)/2+.02,0));L.add(mesh(new THREE.CylinderGeometry(f*1.05,f*1.2,.07,14),M(o.nose?o.c:'#4a3a30'),0,-(y-o.r*.35)+.035,.01));legs.push(L)}
 const N=new THREE.Group();N.position.set(0,y+o.r*.35,o.len*.5+o.r*.45);b.add(N);const nk=mesh(cap(o.r*.5,o.neck*.55),m,0,o.neck*.28,.03);nk.rotation.x=.35;N.add(nk);const H=new THREE.Group();H.position.set(0,o.neck*.8,o.r*.42);N.add(H);const h=o.head;
 if(o.mane){for(let i=0;i<14;i++){const a=i/14*6.283;H.add(mesh(SPH,M(o.mane),Math.cos(a)*h[0]*1.15,Math.sin(a)*h[1]*1.15,-.06,.12,.12,.12))}}
 H.add(mesh(SPH,m,0,0,0,h[0],h[1],h[2]*.9));if(o.sn)H.add(mesh(SPH,M(o.sn),0,-h[1]*.35,h[2]*.75,h[0]*.72,h[1]*.52,h[2]*.55));
 const jaw=mesh(SPH,M('#7a2a24'),0,-h[1]*.62,h[2]*.9,h[0]*.42,.012,h[2]*.3);H.add(jaw);
 if(o.nose)H.add(mesh(SPH,M('#2a1a16',{roughness:.3}),0,-h[1]*.12,h[2]*1.27,h[0]*.22,h[1]*.15,.04));else if(o.sn)for(const s of[-1,1])H.add(mesh(LOW,M('#7a4a3c'),s*h[0]*.27,-h[1]*.22,h[2]*1.24,.022));
 const eyes=[];for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*h[0]*.48,h[1]*.3,h[2]*.72);H.add(E);const r=Math.max(.045,h[0]*.27)*(o.big?.7:1);const w=mesh(SPH,M('#fff',{roughness:.2}),0,0,0,r,r*1.15,r*.6),p=mesh(SPH,M('#150c08',{roughness:.1}),0,0,r*.38,r*.62,r*.72,r*.36),q=mesh(LOW,new THREE.MeshBasicMaterial({color:'#fff'}),r*.2,r*.28,r*.72,r*.2);E.add(w,p,q);const sh=mesh(new THREE.TorusGeometry(r*.75,r*.14,6,16,Math.PI),M('#1b1210'),0,0,r*.5);sh.visible=false;E.add(sh);eyes.push({w,p,q,sh,E});
  if(o.ear){const e=o.pt?mesh(new THREE.ConeGeometry(o.ear*.5,o.ear*1.2,10),m,s*h[0]*.6,h[1]*1.05,-.02):o.ups?mesh(SPH,m,s*h[0]*.6,h[1]*1.5,-.04,.055,o.ear*.62,.04):o.rnd?mesh(SPH,M(o.sn),s*h[0]*1.08,.02,-.02,o.ear*.5,o.ear*.6,.04):mesh(SPH,o.flop?dk:m,s*h[0]*1.2,o.flop?-.02:h[1]*.35,-.03,o.flop?.05:o.ear*.62,o.flop?o.ear*.85:.05,o.flop?.09:.045);if(!o.pt&&!o.ups&&!o.flop&&!o.rnd)e.rotation.z=-s*.35;H.add(e)}
  if(o.big)H.add(mesh(SPH,dk,s*h[0]*1.35,.02,-.1,.26,.32,.04));if(o.horn){const q2=mesh(new THREE.TorusGeometry(.09,.026,8,14,1.9),M(o.horn),s*h[0]*.75,h[1]*1.02,-.03);q2.rotation.z=s>0?-.5:1.75;H.add(q2)}}
 let trunk=null;if(o.trunk){trunk=[];let P=H;for(let i=0;i<7;i++){const q=new THREE.Group();q.position.set(0,i?-.1:-h[1]*.3,i?.012:h[2]*.8);P.add(q);q.add(mesh(SPH,m,0,-.04,0,.1-.009*i,.085,.1-.009*i));trunk.push(q);P=q}for(const s of[-1,1]){const k=mesh(new THREE.ConeGeometry(.035,.26,10),M('#fff8e8'),s*h[0]*.55,-h[1]*.62,h[2]*.8);k.rotation.x=1.95;H.add(k)}}
 if(o.beard)H.add(mesh(new THREE.ConeGeometry(.05,.16,8),M('#e8dfd0'),0,-h[1]*1.05,h[2]*.6,1,-1,1));if(o.bell){N.add(mesh(SPH,M('#ffcf3a',{metalness:.6,roughness:.3}),0,.02,.18,.06));const c=mesh(new THREE.TorusGeometry(o.r*.52,.02,8,20),M('#d8382f'),0,.1,.06);c.rotation.x=1.2;N.add(c)}
 const tail=new THREE.Group();tail.position.set(0,y+o.r*.4,-o.len*.5-o.r*.85);b.add(tail);const tl=.34*o.tail;tail.add(mesh(cap(.026*(o.big?1.4:1),tl),m,0,-tl/2,0));tail.add(mesh(SPH,o.mane?M(o.mane):dk,0,-tl,0,.055,.08,.055));tail.rotation.x=o.up?2.5:.35;
 g.scale.setScalar(o.s);return{g,b,legs,N,eyes,tail,trunk,jaw,o,kind:'animal',H_:1,H:(y+o.r*.35+o.neck*.8+h[1]*1.2)*o.s,headY:(y+o.r*.35+o.neck*.8)*o.s}}
export function poseAnimal(c,st){const t=st.freeze??(st.t+st.seed*2.3),w=st.walk,k=st.walk!=null?st.wk:0,r=st.run?.75:.45;c.legs.forEach((l,i)=>l.rotation.x=(i===0||i===3?1:-1)*S(w||0)*r*k);c.b.position.y=.03*A(S(w||0))*k+(st.pose==='cheer'?.14*A(S(t*6)):0);
 const sad=st.emo==='sad';c.N.rotation.set((sad?.5:0)+.05*S(t*1.4)+st.talk*.16*S(t*9)+(st.pose==='eat'?.95+.1*S(t*6):0),clamp(st.look||0,-.8,.8)*.7,0);c.tail.rotation.z=(sad?.1:.5)*S(t*(st.emo==='happy'?7:2.5));c.jaw.scale.y=.012+st.talk*c.o.head[1]*.42;
 const b=((t+st.seed)%3.1)<.13||st.pose==='sleep'||st.shut;c.eyes.forEach(e=>{e.w.visible=e.p.visible=e.q.visible=!b;e.sh.visible=b;const q=st.emo==='shock'||st.emo==='scared'?1.25:1;e.E.scale.setScalar(q)});
 if(c.trunk)c.trunk.forEach((q,i)=>{q.rotation.x=st.pose==='cheer'||st.pose==='up'?-.42-.03*S(t*3+i):-.1-.05*S(t*1.7+i*.6)-(i>3?.18:0)});
 if(st.pose==='sleep'){c.b.position.y=-c.o.leg*.75;c.legs.forEach(l=>l.rotation.x=1.35);c.N.rotation.x=.75}}
const BD={parrot:{c:'#38b44a',w:'#1f8f3a',b:'#e8402f',belly:'#a8e05a',s:.5,crest:0},crow:{c:'#2a2c38',w:'#1a1c26',b:'#4a4a52',belly:'#3a3d4c',s:.5},hen:{c:'#f7f1e6',w:'#e5d8c0',b:'#f0a020',belly:'#fff',s:.62,comb:1},duck:{c:'#fff',w:'#eee',b:'#f59a1a',belly:'#fff',s:.6},sparrow:{c:'#a8784a',w:'#7a5230',b:'#5a4a3a',belly:'#f0dfc4',s:.36},owl:{c:'#8a6a48',w:'#6a4e32',b:'#e8b030',belly:'#e8d4b0',s:.62,big:1}};
export function bird(type){const o=BD[type],g=new THREE.Group(),b=new THREE.Group();g.add(b);const m=M(o.c);const B=mesh(SPH,m,0,.36,0,.22,.25,.3);B.rotation.x=-.35;b.add(B);b.add(mesh(SPH,M(o.belly),0,.33,.09,.17,.2,.22));const H=new THREE.Group();H.position.set(0,.66,.16);b.add(H);const hr=o.big?.23:.18;H.add(mesh(SPH,m,0,0,0,hr));const eyes=[];
 for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*.09,.035,hr*.8);H.add(E);const r=o.big?.085:.06;const w=mesh(SPH,M('#fff'),0,0,0,r,r*1.1,r*.6),p=mesh(SPH,M('#120a06',{roughness:.1}),0,0,r*.4,r*.6,r*.7,r*.35),q=mesh(LOW,new THREE.MeshBasicMaterial({color:'#fff'}),r*.2,r*.25,r*.75,r*.2),sh=mesh(new THREE.TorusGeometry(r*.7,r*.15,6,14,Math.PI),M('#120a06'),0,0,r*.5);sh.visible=false;E.add(w,p,q,sh);eyes.push({w,p,q,sh,E})}
 const bk=new THREE.Group();bk.position.set(0,-.045,hr*.95);H.add(bk);const up=mesh(new THREE.ConeGeometry(.055,.17,12),M(o.b),0,.012,.06);up.rotation.x=1.65;const lo=new THREE.Group();const l2=mesh(new THREE.ConeGeometry(.04,.12,10),M(o.b),0,-.02,.045);l2.rotation.x=1.6;lo.add(l2);bk.add(up,lo);if(o.comb){for(let i=0;i<3;i++)H.add(mesh(SPH,M('#e0322c'),0,.19-.02*Math.abs(i-1),.06-i*.07,.035,.06,.045));H.add(mesh(SPH,M('#e0322c'),0,-.13,hr*.95,.03,.05,.025))}
 const W=[];for(const s of[-1,1]){const w=new THREE.Group();w.position.set(s*.19,.45,.02);b.add(w);w.add(mesh(SPH,M(o.w),s*.05,-.1,-.08,.06,.17,.24));W.push(w)}const tl=mesh(SPH,M(o.w),0,.34,-.36,.09,.03,.22);tl.rotation.x=.35;b.add(tl);const lg=[];for(const s of[-1,1]){const l=new THREE.Group();l.position.set(s*.08,.16,.02);g.add(l);l.add(mesh(cap(.014,.12),M(o.b),0,-.07,0));l.add(mesh(SPH,M(o.b),0,-.15,.03,.04,.012,.06));lg.push(l)}
 g.scale.setScalar(o.s*1.25);return{g,b,hd:H,eyes,W,lo,lg,o,kind:'bird',H:.9*o.s*1.25,headY:.68*o.s*1.25}}
export function poseBird(c,st){const t=st.freeze??(st.t+st.seed*1.9),f=st.fly?1:0;c.W.forEach((w,i)=>{const s=i?1:-1;w.rotation.z=s*(f?(1.1+.85*S(t*22)):(st.pose==='cheer'?.9+.5*S(t*16):.05+st.talk*.35*A(S(t*8))))});c.b.position.y=f?0:.025*A(S(t*(st.walk!=null?9:2)));c.lg.forEach((l,i)=>{l.rotation.x=f?.9:(st.walk!=null?.6*S((st.walk||0)*1.6+(i?0:3.14)):0)});
 c.hd.rotation.set(.06*S(t*2.7)+st.talk*.15*S(t*9),clamp(st.look||0,-.9,.9)*.8+.12*S(Math.floor(t*1.2)*2),.1*S(Math.floor(t*.8)*1.7));c.lo.rotation.x=st.talk*.75;const b=((t+st.seed)%2.7)<.11||st.shut;c.eyes.forEach(e=>{e.w.visible=e.p.visible=e.q.visible=!b;e.sh.visible=b})}
