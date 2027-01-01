// 계명대 전교생 20,319명을 인형으로 모두 세운 장면. 앞쪽 2,238명만 표결에 참여했다. draw(t)가 t초 화면을 그린다(38초).
import * as THREE from 'three';
const W=1920,H=1080,N=20319,CAME=2238,YES=2227,$=q=>document.querySelector(q);
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,k)=>a+(b-a)*k,io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),seg=(t,a,d,e=io)=>e(clamp((t-a)/d));
let sd=5;const rnd=()=>((sd=(sd*16807)%2147483647)/2147483647);
const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.toneMapping=THREE.ACESFilmicToneMapping;
const sc=new THREE.Scene();sc.background=new THREE.Color('#080c17');sc.fog=new THREE.Fog('#080c17',95,190);
const cam=new THREE.PerspectiveCamera(32,W/H,.1,400);
sc.add(new THREE.HemisphereLight('#c8d6ff','#20242f',1.5));const key=new THREE.DirectionalLight('#fff0d4',2.2);key.position.set(-20,40,30);sc.add(key);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(500,400),new THREE.MeshLambertMaterial({color:'#141b2c'}));fl.rotation.x=-Math.PI/2;sc.add(fl);
const gt=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),l=g.createRadialGradient(128,128,0,128,128,128);l.addColorStop(0,'rgba(255,190,80,.6)');l.addColorStop(.7,'rgba(255,190,80,.22)');l.addColorStop(1,'rgba(255,190,80,0)');g.fillStyle=l;g.fillRect(0,0,256,256);return new THREE.CanvasTexture(c)})();
const pool=new THREE.Mesh(new THREE.PlaneGeometry(50,50),new THREE.MeshBasicMaterial({map:gt,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));pool.rotation.x=-Math.PI/2;pool.position.y=.02;sc.add(pool);
const stage=new THREE.Mesh(new THREE.CylinderGeometry(3.2,3.5,.5,48),new THREE.MeshLambertMaterial({color:'#8a6238',emissive:'#6b4312'}));stage.position.y=.25;sc.add(stage);
const pts=[[0,0],[.2,0],[.2,.18],[.1,.5],[.08,.54],[.15,.62],[.15,.72],[.08,.82],[0,.83]].map(p=>new THREE.Vector2(...p));
const im=new THREE.InstancedMesh(new THREE.LatheGeometry(pts,9),new THREE.MeshLambertMaterial(),N);im.frustumCulled=false;sc.add(im);
// 무대를 둘러싼 반원 자리. 가까운 줄부터 채운다.
const P=[],o=new THREE.Object3D();for(let r=5.2;P.length<N;r+=.62){const a=2.75,n=Math.floor(r*a/.56);for(let i=0;i<n&&P.length<N;i++){const th=Math.PI/2+(i/(n-1)-.5)*a;P.push({x:Math.cos(th)*r,z:-Math.sin(th)*r,r})}}
const RM=P[N-1].r,RC=P[CAME-1].r;
P.forEach((p,i)=>{p.u=rnd();o.position.set(p.x+(rnd()-.5)*.1,0,p.z+(rnd()-.5)*.1);o.rotation.y=rnd();o.scale.setScalar(1);o.updateMatrix();im.setMatrixAt(i,o.matrix);im.setColorAt(i,new THREE.Color())});
const no=new Set();while(no.size<CAME-YES)no.add(Math.floor(rnd()*CAME));
// 오지 않은 학생 가운데 44%가 찬성하면 전교생의 절반을 막 넘는다
const order=[...Array(N-CAME).keys()].sort((a,b)=>P[a+CAME].u-P[b+CAME].u),rank=[];order.forEach((v,i)=>rank[v]=i);
const Y=new THREE.Color('#ffae12'),G=new THREE.Color('#c9c2b6'),D=new THREE.Color('#3b3c43'),C=new THREE.Color();
const cams=[[0,0,[0,9,17],[0,.5,-7]],[1.2,6,[0,58,58],[0,0,-27]],[8,29,[0,62,54],[0,0,-28]]];
const fade=(id,t,a,b,y=30)=>{const k=seg(t,a,.5,out),e=$(id);e.style.opacity=k*(1-seg(t,b,.35,out));e.style.transform=`translateY(${(1-k)*y}px)`};
const wave=(p,t,a)=>clamp((t-a-(p.r-RC)/(RM-RC)*1.7)/.35);
window.draw=t=>{
  let p=[0,7,13],l=[0,.5,-6];for(const[a,d,q,m]of cams){const k=d?seg(t,a,d):1;if(t<a)break;p=p.map((x,i)=>mix(x,q[i],k));l=l.map((x,i)=>mix(x,m[i],k))}cam.position.set(...p);cam.lookAt(...l);
  const lim=YES+Math.round((N-CAME)*.44)-YES;
  for(let i=0;i<N;i++){const q=P[i];if(i<CAME)C.copy(no.has(i)?G:Y);else{C.copy(D);C.lerp(G,wave(q,t,15.2));C.lerp(Y,wave(q,t,22.4));if(rank[i-CAME]>=lim)C.lerp(G,wave(q,t,29.6))}im.setColorAt(i,C)}im.instanceColor.needsUpdate=true;
  const v=t<22.4?10.96*seg(t,15,1.2):t<29.6?mix(10.96,99.95,seg(t,22.8,2)):mix(99.95,50.1,seg(t,30,2)),on=seg(t,14.6,.5,out);
  $('#g').style.opacity=on;$('#fill').style.width=v+'%';$('#v').textContent=Math.round(t<15.2?YES:t<22.4?YES:t<29.6?mix(YES,20308,seg(t,22.8,2)):mix(20308,10160,seg(t,30,2))).toLocaleString('en')+'명';$('#v').style.left=clamp(v,11,87)+'%';$('#g').classList.toggle('hit',t>32);
  fade('#a1',t,3.6,8);fade('#a2',t,5,8);fade('#b1',t,8.2,14.4);fade('#b2',t,10,14.4);fade('#c1',t,15,22);fade('#c2',t,22.2,29.2);fade('#c3',t,29.4,99);
  ren.render(sc,cam);$('#c').dataset.t=t.toFixed(3);
};
