// 밤 광장에 서 있는 거대한 빛 막대. 길이는 실제 인원 비율이다. 앞에 선 사람은 크기를 보여 주는 장식이다. draw(n)은 n번 장면의 정지 화면(0~2).
import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
const W=1920,H=1080,$=q=>document.querySelector(q);let sd=11;const rnd=()=>((sd=(sd*16807)%2147483647)/2147483647);
const ren=new THREE.WebGLRenderer({canvas:$('#c'),preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.toneMapping=THREE.NeutralToneMapping;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(28,W/H,1,400);sc.fog=new THREE.Fog('#131a33',30,150);
sc.environment=new THREE.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.16;
const cmp=new EffectComposer(ren,new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4}));cmp.addPass(new RenderPass(sc,cam));cmp.addPass(new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.26,.6,1.15));cmp.addPass(new OutputPass());
const cvs=(w,h,fn)=>{const k=document.createElement('canvas');k.width=w;k.height=h;fn(k.getContext('2d'),w,h);const t=new THREE.CanvasTexture(k);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t};
sc.background=cvs(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);[[0,'#04060f'],[.35,'#0a1128'],[.53,'#26345f'],[.6,'#3a3f63'],[1,'#0a0d18']].forEach(a=>g.addColorStop(...a));c.fillStyle=g;c.fillRect(0,0,w,h)});
const city=new THREE.Group();   // 멀리 보이는 도시
const win=cvs(256,512,(c,w,h)=>{c.fillStyle='#0c1120';c.fillRect(0,0,w,h);for(let y=8;y<h;y+=16)for(let x=6;x<w;x+=14)if(rnd()<.3){c.fillStyle=rnd()<.75?`rgba(255,${190+rnd()*40|0},120,${.35+rnd()*.6})`:'rgba(170,205,255,.6)';c.fillRect(x,y,8,9)}});
for(let i=0;i<70;i++){const w=4+rnd()*7,h=5+rnd()*rnd()*26,t=win.clone();t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(w/9,h/18);t.offset.set(rnd(),rnd());const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,5),new THREE.MeshBasicMaterial({map:t,color:'#8a8a8a'}));m.position.set(-80+i*2.35+rnd()*2,h/2,-62-rnd()*45);city.add(m)}sc.add(city);
// 젖은 광장 바닥: 물이 고인 곳은 더 잘 비친다
const wet=cvs(1024,1024,(c,w,h)=>{c.fillStyle='#d2d2d2';c.fillRect(0,0,w,h);for(let i=0;i<260;i++){const x=rnd()*w,y=rnd()*h,r=20+rnd()*90,g=c.createRadialGradient(x,y,0,x,y,r),d=rnd()<.55;g.addColorStop(0,d?'rgba(85,85,85,.5)':'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(128,128,128,0)');c.fillStyle=g;c.fillRect(0,0,w,h)}c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=2;for(let i=0;i<=16;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,h);c.moveTo(0,i*64);c.lineTo(w,i*64);c.stroke()}});
wet.wrapS=wet.wrapT=THREE.RepeatWrapping;wet.repeat.set(7,7);wet.colorSpace=THREE.NoColorSpace;
const fl=new THREE.Mesh(new THREE.PlaneGeometry(240,240),new THREE.MeshStandardMaterial({color:'#10131f',roughness:.55,transparent:true,alphaMap:wet}));fl.rotation.x=-Math.PI/2;sc.add(fl);
sc.add(new THREE.HemisphereLight('#7f97d8','#1a1420',.7));const key=new THREE.DirectionalLight('#bcd0ff',1.1);key.position.set(-10,20,14);sc.add(key);
const C={R:['#d3120c','#ff3a2c'],B:['#0b46d8','#3d86ff'],Y:['#f0a20a','#ffc640'],Z:['#dfe6f2','#ffffff']};
let g;function text(s,h,c){const F='900 220px P',q=document.createElement('canvas').getContext('2d');q.font=F;const w=Math.ceil(q.measureText(s).width)+60,t=cvs(w,290,x=>{x.font=F;x.textBaseline='middle';if(c!=='#1b1002'){x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=22;x.shadowOffsetY=6}x.fillStyle=c||'#fff';x.fillText(s,30,150)});return new THREE.Mesh(new THREE.PlaneGeometry(h*w/290,h),new THREE.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,fog:false}))}
// 겉은 유리, 속은 빛나는 막대
function bar(x0,y,z,L,h,d,ps){let x=x0;for(const[r,c,t,th,tc,out=0,box]of ps){const w=L*r,gp=Math.min(.07,w*.2),W2=w-gp,cx=x+w/2,cz=z-d/2+out;
  // 앞면은 위가 밝고 아래가 깊은 색, 비스듬한 빛줄기를 얹는다. 윗면과 옆면은 다른 밝기로 칠해 두께를 보인다.
  const paint=(hi,lo,sh)=>new THREE.MeshBasicMaterial({toneMapped:false,fog:false,map:cvs(1024,256,(k,A,Bh)=>{const q=k.createLinearGradient(0,0,0,Bh),c0=new THREE.Color(C[c][0]),c1=new THREE.Color(C[c][1]);q.addColorStop(0,'#'+c0.clone().lerp(c1,hi).getHexString());q.addColorStop(1,'#'+c0.clone().multiplyScalar(lo).getHexString());k.fillStyle=q;k.fillRect(0,0,A,Bh);if(sh){k.fillStyle='rgba(255,255,255,.07)';for(const[u,v]of[[.06,.16],[.25,.03],[.68,.2]]){k.beginPath();k.moveTo(A*u+60,0);k.lineTo(A*(u+v)+60,0);k.lineTo(A*(u+v)-60,Bh);k.lineTo(A*u-60,Bh);k.fill()}}})});
  const side=paint(0,.2),top=paint(1,.95),front=paint(.35,.42,W2>1.5);front.map.userData=side.map.userData=top.map.userData={keep:1};
  const m=new THREE.Mesh(new THREE.BoxGeometry(W2,h,d),[side,side,top,side,front,side]);m.position.set(cx,y+h/2,cz);g.add(m);
  const em=new THREE.MeshBasicMaterial({color:new THREE.Color(box?'#ffffff':C[c][1]).multiplyScalar(box?1.25:1.7),toneMapped:false}),e=box?.1:.045;
  if(W2>.3)for(const sy of[-1,1]){for(const sz of[-1,1]){const k=new THREE.Mesh(new THREE.BoxGeometry(W2,e,e),em);k.position.set(cx,y+h/2+sy*h/2,cz+sz*d/2);g.add(k)}for(const sx of[-1,1]){const k=new THREE.Mesh(new THREE.BoxGeometry(e,e,d),em);k.position.set(cx+sx*W2/2,y+h/2+sy*h/2,cz);g.add(k)}}
  if(W2>.3)for(const sx of[-1,1])for(const sz of[-1,1]){const k=new THREE.Mesh(new THREE.BoxGeometry(e,h,e),em);k.position.set(cx+sx*W2/2,y+h/2,cz+sz*d/2);g.add(k)}
  if(W2>1){const n=Math.ceil(W2/5);for(let i=0;i<n;i++){const l=new THREE.PointLight(C[c][1],26,18,1.5);l.position.set(x+(i+.5)*w/n,y+1.6,z+out+3.4);g.add(l)}}
  if(t){const l=text(t,th,tc);l.position.set(cx,y+h*.56,z+out+.06);g.add(l)}x+=w}}
const label=(s,h,x,y,z,c,right)=>{const l=text(s,h,c),w=l.geometry.parameters.width;l.position.set(right?x-w/2:x+w/2,y,z);g.add(l)};
// 블록 앞에 선 사람들(뒷모습)
const bm=new THREE.MeshBasicMaterial({color:'#05060b',fog:false});
const person=()=>{const q=new THREE.Group(),ad=(ge,x,y,rz=0)=>{const m=new THREE.Mesh(ge,bm);m.position.set(x,y,0);m.rotation.z=rz;q.add(m)};ad(new THREE.SphereGeometry(.125,14,12),0,1.6);ad(new THREE.CapsuleGeometry(.17,.42,4,12),0,1.13);ad(new THREE.CapsuleGeometry(.055,.5,3,8),-.235,1.08,-.1);ad(new THREE.CapsuleGeometry(.055,.5,3,8),.235,1.08,.1);ad(new THREE.CapsuleGeometry(.075,.68,3,8),-.095,.42);ad(new THREE.CapsuleGeometry(.075,.68,3,8),.095,.42);return q};
function people(n,z0,z1,s){for(let i=0;i<n;i++){const p=person(),k=s*(.9+rnd()*.2);p.scale.set(k,k,k*.7);p.position.set(-10+20*(i+rnd()*.9)/n,0,z0+rnd()*(z1-z0));g.add(p)}}
const a=2238/20319;
const SC=[
 {h:'총회에 온 학생 <em>2,238명</em>',n:'오른쪽 끝의 흰 조각: 규탄 반대 1명, 기권·무효 10명',cam:[[-4.2,5.3,23.4],[-.1,2.8,0]],go(){bar(-8,0,1,16,4.3,3.4,[[2227/2238,'R','탄핵 반대 2,227명',2.1],[11/2238,'Z']]);people(15,3,5.6,.6)}},
 {h:'그런데 전교생은 <em>20,319명</em>',n:'막대 길이 = 실제 인원 비율',cam:[[-4.2,5.3,23.4],[-.1,2.8,0]],go(){bar(-8,0,1,16,4.3,3.4,[[a,'R','2,238명',.5,'#fff',.6],[1-a,'Y','투표 안 한 학생 18,081명',1.75,'#1b1002']]);label('온 학생',.95,-8.2,4.95,1.7,'#ff7a6e');people(15,3.2,5.6,.6)}},
 {h:'투표 안 한 학생의 생각은?',n:'흰 테두리 밖은 실제 조사가 아니라 가정한 것',cam:[[-3.4,7.6,24],[0,3.75,0]],go(){
  bar(-8,4.5,.2,16,2,2.2,[[a,'R','온 학생',.56,'#fff',.25,1],[20217/20319-a,'R','탄핵 반대',1.35],[1-20217/20319,'B']]);label('만약 거의 모두 탄핵 반대라면',.84,-8.2,3.95,.5);label('총회 결과 99.5%',.84,8.1,3.95,.5,'#ffc73f',1);
  bar(-8,1.1,.6,16,2,2.2,[[a,'R','온 학생',.56,'#fff',.25,1],[.5-a,'R','탄핵 반대',1.35],[.5,'B','탄핵 찬성',1.35]]);label('만약 절반만 탄핵 반대라면',.84,-8.2,.52,.9);label('총회 결과 99.5%',.84,8.1,.52,.9,'#ffc73f',1)}}];
function draw(n){sd=77;const s=SC[Math.max(0,Math.min(SC.length-1,Math.floor(n)))];if(g)sc.remove(g,g.mir);g=new THREE.Group();s.go();sc.add(g);g.mir=g.clone();g.mir.scale.y=-1;const off=[];g.mir.traverse(m=>{if(m.isLight||(m.material&&!Array.isArray(m.material)&&m.material.map&&!m.material.map.userData?.keep))off.push(m)});off.forEach(m=>m.parent.remove(m));sc.add(g.mir);
  $('#h').innerHTML=s.h;$('#n').textContent=s.n;cam.position.set(...s.cam[0]);cam.lookAt(...s.cam[1]);cmp.render()}
window.draw=draw;
