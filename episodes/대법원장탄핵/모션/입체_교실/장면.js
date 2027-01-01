// 전교생을 30명 한 반으로 줄인 교실. 온 학생만 앉아 손을 든다. draw(t)가 t초 화면을 그린다(38초).
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1920,H=1080,$=q=>document.querySelector(q);
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,k)=>a+(b-a)*k,io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),seg=(t,a,d,e=io)=>e(clamp((t-a)/d));
const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.05;ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
const sc=new THREE.Scene();sc.background=new THREE.Color('#15130f');const cam=new THREE.PerspectiveCamera(34,W/H,.1,200);
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.75,...o});
const add=(g,m,x,y,z,p=sc)=>{const e=new THREE.Mesh(g,m);e.position.set(x,y,z);e.castShadow=e.receiveShadow=true;p.add(e);return e};
sc.add(new THREE.HemisphereLight('#fff1da','#3a2a1c',.55));
const sun=new THREE.DirectionalLight('#ffd9a0',1.5);sun.position.set(-16,15,7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;Object.assign(sun.shadow.camera,{left:-16,right:16,top:14,bottom:-14});sc.add(sun);
const spot=new THREE.SpotLight('#ffe3ad',260,30,.42,.7,1.6);spot.position.set(0,11,6);spot.target.position.set(0,0,2.4);sc.add(spot,spot.target);
// 바닥, 벽, 창
for(let i=0;i<26;i++)add(new THREE.BoxGeometry(1.1,.1,22),M(i%3?'#94653d':'#875a35'),-13.75+i*1.12,-.05,-2);
const wall=M('#cdbb9c',{roughness:1});add(new THREE.BoxGeometry(30,8.6,.3),wall,0,4.3,-12.2);add(new THREE.BoxGeometry(.3,8.6,22),wall,14.2,4.3,-2);
add(new THREE.BoxGeometry(.3,2,22),wall,-14.2,1,-2);add(new THREE.BoxGeometry(.3,1.6,22),wall,-14.2,7.8,-2);
for(let i=0;i<5;i++)add(new THREE.BoxGeometry(.34,5,.35),M('#8d6b47'),-14.2,4.5,-12+i*5);
const sky=new THREE.Mesh(new THREE.PlaneGeometry(26,7),new THREE.MeshBasicMaterial({color:'#f0b56b'}));sky.rotation.y=Math.PI/2;sky.position.set(-15,4.5,-2);sc.add(sky);
add(new RoundedBoxGeometry(11,3.4,.2,3,.08),M('#7a5632'),0,4.7,-11.95);add(new THREE.BoxGeometry(10.5,2.95,.1),M('#3b4a40',{roughness:1}),0,4.7,-11.82);
// 책상 30개
const P=[];for(let r=0;r<5;r++)for(let c=0;c<6;c++)P.push([(c-2.5)*3.5,2.6-r*3]);
const top=new RoundedBoxGeometry(2.1,.14,1.15,3,.05),leg=new THREE.CylinderGeometry(.05,.05,1.3,8),seat=new RoundedBoxGeometry(1.1,.12,1,3,.05),back=new RoundedBoxGeometry(1.1,.75,.1,3,.05),woodA=M('#d9a767'),met=M('#6d6a66',{metalness:.4,roughness:.5});
P.forEach(([x,z])=>{add(top,woodA,x,1.36,z);for(const a of[-.9,.9])for(const b of[-.45,.45])add(leg,met,x+a,.66,z+b);add(seat,woodA,x,.85,z-1.15);add(back,woodA,x,1.6,z-1.65);for(const a of[-.45,.45])for(const b of[-.75,-1.6])add(leg,met,x+a,.2,z+b)});
// 학생 인형: 얼굴 없는 나무 인형, 오른손을 든다
const body=new THREE.LatheGeometry([[0,0],[.48,0],[.5,.2],[.44,.9],[.3,1.25],[.16,1.38],[0,1.4]].map(p=>new THREE.Vector2(...p)),28),head=new THREE.SphereGeometry(.4,28,22),arm=new THREE.CapsuleGeometry(.115,.85,6,14),hand=new THREE.SphereGeometry(.17,18,14);
const Y=new THREE.Color('#ffb01c'),G=new THREE.Color('#b9b1a5');
const kid=P.map(([x,z],i)=>{const g=new THREE.Group(),m=M('#ffb01c',{roughness:.45,transparent:true});g.position.set(x,.9,z-1.05);g.rotation.y=(i*37%11-5)*.025;sc.add(g);add(body,m,0,0,0,g);add(head,m,0,1.72,0,g);const a=new THREE.Group();a.position.set(-.38,1.05,.05);g.add(a);add(arm,m,0,.5,0,a);add(hand,m,0,1.08,0,a);return{g,m,a}});
const seatOrder=[2,3,1,4,0,5,8];           // 온 학생이 앉는 차례
const HALF=new Set([2,3,1,7,10,12,14,16,17,19,21,23,24,26,29]);  // 가정 B에서 탄핵 반대 15명
const Q=[['계명대',3],['중앙대',4],['서울대',4],['부산대',6],['경상국립대',6],['유니스트',7]],TQ=[0,16,17.3,18.6,19.9,21.2];
const keys=[[0,[0,3.1,11.2],[0,2.25,1.4]],[5.2,[.5,3.2,10.8],[0,2.25,1.4]],[9,[0,10.6,17.6],[0,.5,-4]],[24,[1.2,10.9,17.2],[0,.5,-4]],[38,[-1,11.1,17],[0,.5,-4]]];
const fade=(id,t,a,b)=>{const e=$(id),k=seg(t,a,.45,out);e.style.opacity=k*(1-seg(t,b,.3,out));e.style.transform=`translateY(${(1-k)*26}px)`};
window.draw=t=>{
  let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const A=keys[i],B=keys[i+1],k=seg(t,A[0],B[0]-A[0],i===1?io:x=>x);cam.position.set(...A[1].map((v,j)=>mix(v,B[1][j],k)));cam.lookAt(...A[2].map((v,j)=>mix(v,B[2][j],k)));
  let q=0;TQ.forEach((a,j)=>{if(t>=a)q=j});if(t>=23.6)q=0;
  const gh=seg(t,24.4,.8,out),B2=seg(t,31,.9);           // 빈자리의 생각(가정)
  kid.forEach(({g,m,a},i)=>{const o=seatOrder.indexOf(i);let p=0;if(o>=0&&o<3)p=1;else if(o>=0){const s=Q.findIndex(x=>x[1]>o);p=seg(t,TQ[s],.5,out)*(1-seg(t,23.2,.5,out))}
    const here=p>.01,gk=i*7%30/30,show=here?1:gh*clamp((t-24.4-gk*.8)/.4);g.visible=here||show>.01;m.opacity=here?1:.5*show;m.depthWrite=here;g.position.y=.9+(here?(1-p)*2.5:0);g.scale.setScalar(here?1:.92);
    m.color.copy(Y);if(!here){m.color.lerp(G,i===13?1:0);if(!HALF.has(i))m.color.lerp(G,B2)}
    const up=here?(o<3?seg(t,.8+o*.35,.6,out):p):0;a.rotation.z=mix(2.75,.12,up)+(here?Math.sin(t*2+i)*.025*up:0);a.visible=here;g.traverse(e=>{if(e.isMesh)e.castShadow=here})});
  spot.intensity=mix(260,150,seg(t,5.2,3));
  $('#n').textContent=Q[q][0];$('#m').textContent=Q[q][1]+'명';
  fade('#a',t,2,5.6);fade('#b',t,8.6,15.5);fade('#s',t,15.8,23.4);fade('#d',t,24.4,30.7);fade('#e',t,31.2,99);fade('#f',t,24.2,99);
  ren.render(sc,cam);$('#c').dataset.t=t.toFixed(3);
};
