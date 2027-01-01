// '가상 학교 두 곳' 입체 장면. draw(t) 하나가 t초의 화면 전체를 그린다(대본 3판 45~49번, 38초).
import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1920,H=1080,X=7.4,$=q=>document.querySelector(q);
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,k)=>a+(b-a)*k;
const io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2);
const seg=(t,a,d,e=io)=>e(clamp((t-a)/d));
let seed=11;const rnd=()=>((seed=(seed*16807)%2147483647)/2147483647);
const pick=(arr,n)=>{const a=[...arr],r=[];while(r.length<n)r.push(a.splice(Math.floor(rnd()*a.length),1)[0]);return r};

const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});
ren.setSize(W,H,false);ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.05;
const sc=new THREE.Scene();sc.background=new THREE.Color('#0a0f1d');sc.fog=new THREE.Fog('#0a0f1d',30,62);
const pm=new THREE.PMREMGenerator(ren);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.22;
const cam=new THREE.PerspectiveCamera(30,W/H,.1,120);
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.6,...o});
const add=(g,m,x,y,z,p=sc,cast=true)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=cast;o.receiveShadow=true;p.add(o);return o};

add(new THREE.PlaneGeometry(160,120),M('#1a2338',{roughness:.42,metalness:.25}),0,0,0,sc,false).rotation.x=-Math.PI/2;
const moon=new THREE.DirectionalLight('#b4c8ff',1.75);moon.position.set(-14,22,16);moon.castShadow=true;
Object.assign(moon.shadow.camera,{left:-19,right:19,top:15,bottom:-12,far:70});moon.shadow.mapSize.set(2048,2048);moon.shadow.bias=-.0006;moon.shadow.normalBias=.03;sc.add(moon);

// 나무 인형
const pts=[[0,0],[.2,0],[.215,.04],[.2,.2],[.15,.42],[.1,.52],[0,.54]].map(p=>new THREE.Vector2(...p));
const bodyG=new THREE.LatheGeometry(new THREE.SplineCurve(pts).getPoints(14).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y)),18),headG=new THREE.SphereGeometry(.155,18,14);headG.translate(0,.66,0);
const YEL=new THREE.Color('#ffb21c'),GRY=new THREE.Color('#9c978f'),tmp=new THREE.Object3D();
const beamTex=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.filter='blur(22px)';const l=g.createLinearGradient(0,0,0,512);l.addColorStop(0,'rgba(255,226,160,0)');l.addColorStop(.3,'rgba(255,226,160,.85)');l.addColorStop(1,'rgba(255,226,160,.12)');g.fillStyle=l;g.beginPath();g.moveTo(228,-40);g.lineTo(284,-40);g.lineTo(452,470);g.lineTo(60,470);g.fill();return new THREE.CanvasTexture(c)})();
const glowTex=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),l=g.createRadialGradient(64,64,0,64,64,64);l.addColorStop(0,'rgba(255,205,110,.75)');l.addColorStop(1,'rgba(255,205,110,0)');g.fillStyle=l;g.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})();

function school(k){
  const g=new THREE.Group();g.position.x=k===1?-X:X;sc.add(g);
  const wall=M('#b98463',{roughness:.75}),trim=M('#f1e2cc',{roughness:.6}),roof=M('#4a5552',{roughness:.5}),inner=M('#4a3a35',{roughness:.9});
  add(new THREE.BoxGeometry(12.4,.24,6.4),trim,0,.12,-1.6,g);
  add(new THREE.BoxGeometry(12,5,.25),inner,0,2.7,-4.4,g);
  for(const s of [-1,1])add(new THREE.BoxGeometry(.3,5,5.4),wall,s*5.9,2.7,-1.8,g);
  // 박공지붕
  const sh=new THREE.Shape();sh.moveTo(-6.5,0);sh.lineTo(-5.4,1.35);sh.lineTo(5.4,1.35);sh.lineTo(6.5,0);sh.closePath();
  const rg=new THREE.ExtrudeGeometry(sh,{depth:6.1,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:2});add(rg,roof,0,5.22,-4.7,g);
  add(new THREE.BoxGeometry(12.5,.18,.3),trim,0,5.2,1.35,g);
  // 가운데 시계탑
  add(new RoundedBoxGeometry(2.1,1.7,1.5,3,.07),wall,0,6.05,1.0,g);
  const top=add(new THREE.ConeGeometry(1.7,.6,4),roof,0,7.2,1.0,g);top.rotation.y=Math.PI/4;
  const clk=add(new THREE.CylinderGeometry(.62,.62,.1,40),M('#fff3d6',{emissive:'#ffe2a0',emissiveIntensity:.75}),0,6.1,1.8,g,false);clk.rotation.x=Math.PI/2;
  const hand=M('#2b2f45');add(new THREE.BoxGeometry(.07,.42,.04),hand,0,6.27,1.88,g,false);const h2=add(new THREE.BoxGeometry(.07,.32,.04),hand,.13,6.06,1.88,g,false);h2.rotation.z=-1.05;
  // 계단식 자리
  for(let r=0;r<5;r++)add(new THREE.BoxGeometry(11.4,.5*(r+1)+.02,.82),M(r%2?'#6b5146':'#775b4e',{roughness:.85}),0,.24+.25*(r+1),.35-r*.84,g);
  // 앞 벽(땅속으로 내려가며 열린다)
  const f=new THREE.Group();g.add(f);
  add(new THREE.BoxGeometry(11.7,4.9,.22),wall,0,2.68,1.05,f);
  for(const y of [.4,1.95,3.5,5.0])add(new THREE.BoxGeometry(11.8,.1,.3),trim,0,y,1.07,f);
  const win=M('#ffb347',{emissive:'#ff9a2a',emissiveIntensity:1.0,roughness:.3}),frame=M('#f4e7d3'),wg=new THREE.BoxGeometry(.72,.92,.06),fg=new THREE.BoxGeometry(.9,1.1,.05),bar=new THREE.BoxGeometry(.05,.92,.04),bar2=new THREE.BoxGeometry(.72,.05,.04);
  for(let r=0;r<3;r++)for(let c=0;c<8;c++){if(r===0&&(c===3||c===4))continue;const x=-4.9+c*1.4,y=1.17+r*1.55;add(fg,frame,x,y,1.17,f,false);add(wg,win,x,y,1.19,f,false);add(bar,frame,x,y,1.235,f,false);add(bar2,frame,x,y,1.235,f,false)}
  add(new RoundedBoxGeometry(2.1,1.5,.12,2,.05),frame,0,1.1,1.18,f);for(const s of [-1,1])add(new THREE.BoxGeometry(.86,1.24,.08),M('#5b3b2c'),s*.46,1.02,1.24,f,false);
  // 총회 무대
  const st=add(new RoundedBoxGeometry(7.6,.36,2.5,4,.12),M('#3b3f4a',{roughness:.35,metalness:.3}),0,.18,4.7,g);
  const rim=add(new RoundedBoxGeometry(7.8,.1,2.7,3,.05),M('#ffc861',{emissive:'#ffb02e',emissiveIntensity:.3}),0,.06,4.7,g,false);
  const spot=new THREE.SpotLight('#ffe0a3',0,24,.42,.6,1.2);spot.position.set(0,12,8.5);spot.target=st;g.add(spot);
  const lamp=new THREE.PointLight('#ffd08a',0,13,1.3);lamp.position.set(0,4.6,.6);g.add(lamp);
  const beam=new THREE.Mesh(new THREE.PlaneGeometry(10.5,11),new THREE.MeshBasicMaterial({map:beamTex,transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,fog:false}));beam.position.set(0,5.4,5.4);g.add(beam);
  const halo=new THREE.Mesh(new THREE.PlaneGeometry(26,15),new THREE.MeshBasicMaterial({map:glowTex,transparent:true,opacity:.2,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));halo.position.set(0,4,-6);g.add(halo);
  // 인형 100개
  const all=[...Array(100).keys()],yes=new Set(k===1?all.filter(i=>i!==47):pick(all,50)),go=pick([...yes],11);
  const mat=M('#ffffff',{roughness:.38}),B=new THREE.InstancedMesh(bodyG,mat,100),D=new THREE.InstancedMesh(headG,mat,100);
  for(const m of [B,D]){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;g.add(m)}
  const dolls=all.map(i=>{const r=Math.floor(i/20),n=go.indexOf(i);[B,D].forEach(m=>m.setColorAt(i,yes.has(i)?YEL:GRY));
    return{x:-5.13+(i%20)*.54,y:.25+.5*(r+1),z:.35-r*.84,n,tx:-3.2+n*.64,tz:4.7,ry:rnd()*.5-.25}});
  return{g,f,B,D,dolls,spot,lamp,beam,rim,halo,T:k===1?14:22};
}
const S=[school(1),school(2)];
// 별과 먼지
{const n=420,p=new Float32Array(n*3);for(let i=0;i<n;i++){p[i*3]=rnd()*120-60;p[i*3+1]=rnd()*34+5;p[i*3+2]=-30-rnd()*12}const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.BufferAttribute(p,3));sc.add(new THREE.Points(b,new THREE.PointsMaterial({color:'#cfe0ff',size:.13,transparent:true,opacity:.75,fog:false})))}

// 카메라: [시각, 걸리는 시간, 자리, 보는 곳]
const wide=[0,9.2,34],wl=[0,4.0,0];
const cams=[[0,3.2,wide,wl],[3.3,4.7,[.5,9,33.4],[0,4,0]],[8,6,[0,8.4,32.4],[0,4.0,0]],[14,1.7,[-X-1.2,7.2,25.5],[-X,2.55,0]],[16,6,[-X+1,6.8,24.8],[-X,2.55,0]],[22,1.7,[X+1.2,7.2,25.5],[X,2.55,0]],[24,6,[X-1,6.8,24.8],[X,2.55,0]],[30,2,wide,wl],[32.2,5.8,[0,8.6,33],wl]];
const v=new THREE.Vector3(),L=new THREE.Vector3();
function camera(t){let p=[-6,15,46],l=[0,2,0];for(const[a,d,q,m]of cams){const k=seg(t,a,d,io);if(!k)break;p=p.map((x,i)=>mix(x,q[i],k));l=l.map((x,i)=>mix(x,m[i],k))}cam.position.set(...p);L.set(...l);cam.lookAt(L);cam.updateMatrixWorld()}
const place=(el,x,y,z,o,s=1,k=0,fx=0,fy=0)=>{v.set(x,y,z).project(cam);el.style.opacity=o;el.style.transform=`translate(${mix((v.x+1)*W/2,fx,k)}px,${mix((1-v.y)*H/2,fy,k)}px) translate(-50%,-50%) scale(${s})`};
const title=(id,t,a,b)=>{const e=$(id),k=seg(t,a,.45,out),o=k*(1-seg(t,b,.3,out));e.style.opacity=o;e.style.transform=`translateY(${(1-k)*-46}px)`;e.style.filter=k<1?`blur(${(1-k)*10}px)`:'none'};

window.draw=t=>{
  camera(t);
  S.forEach((s,i)=>{const T=s.T,near=seg(t,T,1.5)*(1-seg(t,T+8,1.8)),other=seg(t,i?14:22,1)*(1-seg(t,i?22:30,1));
    s.g.position.y=(1-seg(t,.3+i*.55,1.1,out))*-9;
    const op=seg(t,T+1.2,1.5);s.f.position.y=-5.6*op;s.f.visible=op<1;
    s.lamp.intensity=op*30*(1-other*.75);const go=seg(t,T+4.1,.6);s.spot.intensity=go*300*(1-other*.8);s.beam.material.opacity=go*.42*(1-other*.8);s.lamp.visible=op>0;s.spot.visible=go>0;s.beam.visible=go>0;
    s.rim.material.emissiveIntensity=.3+go*1.6;s.halo.material.opacity=.2+.12*near;
    s.dolls.forEach((d,n)=>{let x=d.x,y=d.y,z=d.z,sc1=1,ry=d.ry;
      if(d.n>=0){const k=clamp((t-T-4.5-d.n*.15)/.95),e=io(k);x=mix(d.x,d.tx,e);z=mix(d.z,d.tz,e);y=mix(d.y,.36,e)+Math.sin(Math.PI*k)*1.9;ry=d.ry*(1-e);const a=(t-T-5.45-d.n*.15)/.3;if(a>0&&a<1)sc1=1-Math.sin(a*Math.PI)*.18}
      else if(t>T+2.6&&t<T+3.4)y+=Math.max(0,Math.sin((t-T-2.6-(n%20)*.012)/.5*Math.PI))*.12*(t<T+3.1+(n%20)*.012?1:0);
      tmp.position.set(x,y,z);tmp.rotation.set(0,ry,0);const w=1+(1-sc1)*.6;tmp.scale.set(1.12*w,1.12*sc1,1.12*w);tmp.updateMatrix();s.B.setMatrixAt(n,tmp.matrix);s.D.setMatrixAt(n,tmp.matrix)});
    s.B.instanceMatrix.needsUpdate=s.D.instanceMatrix.needsUpdate=true;
    const x=s.g.position.x,c=seg(t,2.5+i*.25,.6,out),val=99.5*seg(t,3.4,2,out),done=seg(t,T+6.9,.4,out);
    const card=$('#k'+(i+1));place(card,x,9.35,0,c*(1-other),.8+.2*c,near,235,120);
    $('#r'+(i+1)).textContent=t<3.4?'?':val.toFixed(1)+'%';card.classList.toggle('on',done>.5);
    const q=seg(t,9+i*.35,.6,back)*(1-seg(t,14,.4));place($('#q'+(i+1)),x,3,1.6,clamp(q),Math.max(.01,q)*(1+.04*Math.sin(t*3+i)));
    const g=seg(t,T+2.7,.5,out)*(1-other);place($('#t'+(i+1)),x,0,7.9,g,(.92+.08*g)*(.84+.16*near),near,960,1004);
  });
  const e1=seg(t,5.6,.5,back)*(1-seg(t,14,.3)),e2=seg(t,33,.5,back),n=seg(t,31.8,.5,back);
  place($('#eq'),0,9.35,0,clamp(e1+e2),Math.max(.01,e1+e2));place($('#ne'),0,2.6,1,clamp(n),Math.max(.01,n));
  title('#b1',t,5.7,8);title('#b2',t,8.4,13.9);title('#n1',t,18.7,22);title('#n2',t,26.7,30);title('#b3',t,34.3,99);
  const key=seg(t,15.6,.5)*1;$('#key').style.opacity=key;
  ren.render(sc,cam);$('#c').dataset.t=t.toFixed(3);
};
