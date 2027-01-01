// 입체 막대로 설명하는 장면. 길이는 실제 인원 비율이다. draw(n)은 n번 장면의 정지 화면(0~3).
import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1920,H=1080,$=q=>document.querySelector(q),f=n=>n.toLocaleString();
const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);
ren.toneMapping=THREE.NeutralToneMapping;ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
const sc=new THREE.Scene();sc.background=new THREE.Color('#14151b');sc.fog=new THREE.Fog('#14151b',48,90);
sc.environment=new THREE.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.5;
const cam=new THREE.PerspectiveCamera(24,W/H,1,200);
const key=new THREE.DirectionalLight('#fff3df',2.3);key.position.set(-9,17,15);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.radius=7;key.shadow.bias=-.0004;key.shadow.normalBias=.03;
Object.assign(key.shadow.camera,{left:-16,right:16,top:14,bottom:-14,near:1,far:60});sc.add(key);
// 바닥: 반쯤 비치는 유리. 아래에 뒤집은 복사본을 두어 비친 모습을 만든다.
const fl=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.MeshStandardMaterial({color:'#1b1d26',roughness:.6,transparent:true,opacity:.9}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);
const R='#e01b14',B='#1557ee',Y='#ffb81c',Z='#f4f4f4',S='#2b2e3a';
let g;const mat=(c,x)=>new THREE.MeshPhysicalMaterial({color:c,roughness:.3,clearcoat:.7,clearcoatRoughness:.16,...x});
function text(s,h,c){const k=document.createElement('canvas').getContext('2d'),F='900 200px P';k.font=F;const w=k.measureText(s).width+20;k.canvas.width=w;k.canvas.height=250;k.font=F;k.fillStyle=c||'#fff';k.textBaseline='middle';k.fillText(s,10,132);
  const t=new THREE.CanvasTexture(k.canvas);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return new THREE.Mesh(new THREE.PlaneGeometry(h*w/250,h),new THREE.MeshBasicMaterial({map:t,transparent:true,toneMapped:false}))}
// 막대: 왼쪽 끝 x0, 바닥 y, 앞면 z, 전체 길이 L. 조각은 [비율, 색, 글자, 글자 높이, 글자 색, 앞으로 나온 정도, 흰 테두리]
function bar(x0,y,z,L,h,d,ps){let x=x0;for(const[r,c,t,th,tc,out=0,box]of ps){const w=L*r,gp=Math.min(.05,w*.2),m=new THREE.Mesh(new RoundedBoxGeometry(w-gp,h,d,5,Math.min(.14,(w-gp)*.45)),mat(c));m.position.set(x+w/2,y+h/2,z-d/2+out);m.castShadow=m.receiveShadow=true;g.add(m);
  if(t){const l=text(t,th,tc);l.position.set(x+w/2,y+h/2,z+out+.02);g.add(l)}
  if(box){const e=.09,wh=new THREE.MeshBasicMaterial({color:'#fff'});for(const[a,b,p,q]of[[w,e,0,h/2],[w,e,0,-h/2],[e,h+e,-w/2,0],[e,h+e,w/2,0]]){const k=new THREE.Mesh(new THREE.BoxGeometry(a+e*(b===e),b,e),wh);k.position.set(x+w/2+p,y+h/2+q,z+out+.03);g.add(k)}}
  x+=w}}
const label=(s,h,x,y,z,c,right)=>{const l=text(s,h,c),w=l.geometry.parameters.width;l.position.set(right?x-w/2:x+w/2,y,z);g.add(l)};
const step=(w,h,y,z,d)=>{const m=new THREE.Mesh(new RoundedBoxGeometry(w,h,d,3,.06),mat(S,{roughness:.5,clearcoat:.2}));m.position.set(0,y+h/2,z-d/2);m.castShadow=m.receiveShadow=true;g.add(m)};
const N=20319,a=2238/N;
const SC=[
 {h:'총회에 온 학생 <em>2,238명</em>',n:'오른쪽 끝의 흰 조각: 규탄 반대 1명, 기권·무효 10명',cam:[[-5,6.6,26.5],[-.1,1.95,0]],go(){bar(-8,0,1.6,16,3.3,3.2,[[2227/2238,R,'탄핵 반대 2,227명',1.75],[11/2238,Z]])}},
 {h:'그런데 전교생은 <em>20,319명</em>',n:'막대 길이 = 실제 인원 비율',cam:[[-5,6.6,26.5],[-.1,1.95,0]],go(){bar(-8,0,1.6,16,3.3,3.2,[[a,R,'2,238명',.52,'#fff',.7],[1-a,Y,'투표 안 한 학생 18,081명',1.45,'#1b1508']]);label('온 학생',.72,-7.95,3.85,2.1,'#ff6c60')}},
 {h:'투표 안 한 학생의 생각은?',n:'흰 테두리 밖은 실제 조사가 아니라 가정한 것',cam:[[-3.6,9.2,28.5],[0,3.75,0]],go(){step(17.4,4.1,0,-1.4,3.4);
   bar(-8,4.1,-1.9,16,1.9,2,[[a,R,'온 학생',.54,'#fff',.25,1],[20217/N-a,R,'탄핵 반대',1.05],[1-20217/N,B]]);label('만약 거의 모두 탄핵 반대라면',.66,-8,3.5,-1.37);label('총회 결과 99.5%',.66,8,3.5,-1.37,'#ffc73f',1);
   step(17.4,1.1,0,3.1,2.9);bar(-8,1.1,2.7,16,1.9,2,[[a,R,'온 학생',.54,'#fff',.25,1],[.5-a,R,'탄핵 반대',1.05],[.5,B,'탄핵 찬성',1.05]]);label('만약 절반만 탄핵 반대라면',.66,-8,.56,3.13);label('총회 결과 99.5%',.66,8,.56,3.13,'#ffc73f',1)}},
 {h:'다른 학교도 마찬가지',n:"빨강: 총회에서 표결한 학생 · '약'은 정족수로 계산한 어림값",cam:[[-3,11.5,29.5],[0,3.75,0]],go(){[['계명대',20319,2238,0],['중앙대',23840,2803,1],['서울대',16310,2410,1],['부산대',18984,3529,1],['경상국립대',23373,4737,0],['유니스트',1836,398,1]].forEach(([t,n,v,ap],i)=>{const y=(5-i)*1.02,z=-3.2+i*1.3;if(y)step(18.4,y,0,z+.1,1.3);
   bar(-5.2,y,z,14.2,.94,1.05,[[v/n,R,f(v)+'명',.44,'#fff',.14],[1-v/n,Y,'투표 안 함 '+(ap?'약 ':'')+f(ap?Math.round((n-v)/100)*100:n-v)+'명',.56,'#1b1508']]);label(t,.64,-9,y+.47,z)})}}];
function draw(n){const s=SC[Math.max(0,Math.min(SC.length-1,Math.floor(n)))];if(g)sc.remove(g,g.mir);g=new THREE.Group();s.go();sc.add(g);g.mir=g.clone();g.mir.scale.y=-1;g.mir.traverse(m=>{m.castShadow=false;if(m.material&&m.material.map)m.visible=false});sc.add(g.mir);
  $('#h').innerHTML=s.h;$('#n').textContent=s.n;cam.position.set(...s.cam[0]);cam.lookAt(...s.cam[1]);ren.render(sc,cam)}
window.draw=draw;
