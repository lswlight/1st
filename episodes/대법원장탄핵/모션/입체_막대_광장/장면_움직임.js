// 동동이가 그린 밤 광장 위에 빛 막대를 세운다. 길이는 실제 인원 비율. 움직이는 판: cut(번호,초,배율)이 그 컷의 한 순간을 그린다. 정지 화면 판은 장면.js.
// 순서: 광장 사진 → 바닥에 비친 막대(돌 무늬와 섞음) → 번지는 빛 → 막대 → 학생 뒷모습
import * as THREE from 'three';
let K=1;const W=1920,H=1080,$=q=>document.querySelector(q),f=n=>n.toLocaleString();
const out=$('#c').getContext('2d'),mk=()=>{const k=document.createElement('canvas');k.width=W;k.height=H;return k};
const img=s=>{const i=new Image();i.src='a/'+s;return i},P1=img('plaza1.jpg'),P2=img('plaza2.jpg'),PP=img('people.png');
const ren=new THREE.WebGLRenderer({canvas:mk(),antialias:true,alpha:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.setClearColor(0,0);
const cam=new THREE.PerspectiveCamera(28,W/H,1,200);
const C={R:['#cf0f0a','#ff4a3a'],B:['#0a43d2','#4a90ff'],Y:['#eb9c08','#ffcf52'],Z:['#dfe6f2','#ffffff'],r:['#4a1512','#a8433a'],b:['#10234f','#3f66b0'],y:['#4d3608','#9a7a34'],N:['#3d4a60','#b4c2da'],z:['#3a4150','#7c879c']};
const tex=(w,h,fn)=>{const k=document.createElement('canvas');k.width=w;k.height=h;fn(k.getContext('2d'),w,h);const t=new THREE.CanvasTexture(k);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t};
let g;
function text(s,h,c){const F='900 220px P',q=document.createElement('canvas').getContext('2d');q.font=F;const w=Math.ceil(q.measureText(s).width)+60;const m=new THREE.Mesh(new THREE.PlaneGeometry(h*w/290,h),new THREE.MeshBasicMaterial({transparent:true,depthTest:false,map:tex(w,290,x=>{x.font=F;x.textBaseline='middle';if(c!=='#1b1002'){x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=22;x.shadowOffsetY=6}x.fillStyle=c||'#fff';x.fillText(s,30,150)})}));m.renderOrder=9;m.name='t';return m}
// 유리 상자: 안쪽 모서리가 비쳐 두께가 보인다
function bar(x0,y,z,L,h,d,ps){let x=x0;for(const[r,c,t,th,tc,pop=0,box]of ps){if(L*r<.004)continue;const w=L*r,W2=w-Math.min(.07,w*.2),cx=x+w/2,cz=z-d/2+pop,c0=new THREE.Color(C[c][0]),c1=new THREE.Color(C[c][1]);
  const face=(hi,lo,a,sh)=>new THREE.MeshBasicMaterial({transparent:true,opacity:a,map:tex(1024,256,(k,A,B)=>{const q=k.createLinearGradient(0,0,0,B);q.addColorStop(0,'#'+c0.clone().lerp(c1,hi).getHexString());q.addColorStop(1,'#'+c0.clone().multiplyScalar(lo).getHexString());k.fillStyle=q;k.fillRect(0,0,A,B);if(sh){k.fillStyle='rgba(255,255,255,.08)';for(const[u,v]of[[.05,.15],[.24,.03],[.66,.2]]){k.beginPath();k.moveTo(A*u+60,0);k.lineTo(A*(u+v)+60,0);k.lineTo(A*(u+v)-60,B);k.lineTo(A*u-60,B);k.fill()}}})});
  const sd=face(.1,.35,.95),m=new THREE.Mesh(new THREE.BoxGeometry(W2,h,d),[sd,sd,face(1,.95,.96),sd,face(.4,.5,.9,W2>1.5),sd]);m.position.set(cx,y+h/2,cz);g.add(m);
  const e=box?.1:.05,em=new THREE.MeshBasicMaterial({color:box?'#ffffff':c1}),in_=new THREE.MeshBasicMaterial({color:c1,transparent:true,opacity:.28,depthTest:false});
  const ed=(a,b,c2,px,py,pz,mt)=>{const k=new THREE.Mesh(new THREE.BoxGeometry(a,b,c2),mt);k.position.set(cx+px,y+h/2+py,cz+pz);k.renderOrder=mt===in_?2:3;g.add(k)};
  if(W2>.3){for(const s of[-1,1]){ed(W2+e,e,e,0,s*h/2,d/2,em);ed(e,h+e,e,s*W2/2,0,d/2,em);ed(W2,.035,.035,0,s*h/2,-d/2,in_);ed(.035,h,.035,s*W2/2,0,-d/2,in_);for(const q of[-1,1])ed(.035,.035,d,s*W2/2,q*h/2,0,in_)}}
  if(t){let l=text(t,th,tc);const lw=l.geometry.parameters.width;if(lw>w*.97)l.scale.setScalar(w*.97/lw);if(w>th*1.1){l.position.set(cx,y+h*.54,z+pop+.06);g.add(l)}}x+=w}}
const label=(s,h,x,y,z,c,right,o=1)=>{if(o<=0)return;const l=text(s,h,c),w=l.geometry.parameters.width;l.material.opacity=o;l.position.set(right?x-w/2:x+w/2,y,z);g.add(l)};
const a=2238/20319,C1={p:[0,3.2,21.6],hz:436,bg:P1,fl:536},C2={p:[0,7.6,23.6],hz:236,bg:P2,fl:410};
// 학생: [몇 번째 사람, 가로 자리, 발 높이(화면 픽셀)]
const WHO=[[0,300,905],[1,455,872],[2,640,930],[3,770,880],[4,905,968],[5,1045,890],[6,1180,938],[7,1325,876],[8,1470,915],[9,1610,958],[10,1745,886],[11,160,955]];

const E=(t,a,b)=>{const p=Math.max(0,Math.min(1,(t-a)/(b-a)));return 1-Math.pow(1-p,3)},S=(t,a,b)=>{const p=Math.max(0,Math.min(1,(t-a)/(b-a)));return p*p*(3-2*p)},D1='#1b1002';
const big=ps=>bar(-8,0,0,16,4.2,3,ps),UP=4.55,DN=1.05,two=(y,ps)=>bar(-8,y,0,16,2,2,ps),me=[a,'R','온 학생',.58,'#fff',.25,1];
const LA=(o)=>label('만약 거의 모두 탄핵 반대라면',.86,-8.15,3.98,.3,'#fff',0,o),LB=o=>label('만약 절반만 탄핵 반대라면',.86,-8.15,.48,.3,'#fff',0,o);
const RS=(o)=>{label('총회 결과 99.5%',.86,8.1,3.98,.3,'#ffc73f',1,o);label('총회 결과 99.5%',.86,8.1,.48,.3,'#ffc73f',1,o)},q=20217/20319;
const schools=(grow,lit)=>[['계명대',20319,2238,0],['중앙대',23840,2803,1],['서울대',16310,2410,1],['부산대',18984,3529,1],['경상국립대',23373,4737,0],['유니스트',1836,398,1]].forEach(([t,n,v,ap],i)=>{const y=.15+(5-i)*1.14,p=grow(i),[R,Y,tc]=lit(i);if(p<=0)return;
  bar(-5.3,y,0,13.6*p,.9,1.1,[[v/n,R,p>.9?f(v)+'명':'',.5,'#fff',.1],[1-v/n,Y,p>.7?'투표 안 함 '+(ap?'약 ':'')+f(ap?Math.round((n-v)/100)*100:n-v)+'명':'',.66,tc]]);label(t,.72,-8.7,y+.47,.1,R==='r'?'#8d93a3':'#fff',0,p)});
// 컷 번호 → [카메라, 학생을 세울지, 앞줄을 빨갛게 비출지, 그리기(초)]
const CUT={
 41:[C1,0,0,()=>{}],
 43:[C1,1,2,t=>bar(-8,0,0,16*E(t,0,1.7),4.2,3,[[1,'N']])],
 44:[C1,1,1,t=>{const p=S(t,.2,1.9);big([[2227/2238*p,'R','탄핵 반대 2,227명',2.1],[11/2238*p,'Z'],[1-p,'N']])}],
 46:[C1,1,0,t=>{const r=1+(a-1)*S(t,.9,2.9);big([[r,'R',r<a+.02?'2,238명':'',.54,'#fff',.5*(1-r)/(1-a)],[1-r,'Y',r<.45?'투표 안 한 학생 18,081명':'',1.75,D1]]);label('온 학생',.8,-8.1,4.62,.5,'#ff8378',0,S(t,2.7,3.1))}],
 47:[C1,1,0,()=>{big([[a,'R','2,238명',.54,'#fff',.5],[1-a,'Y','?',3.2,D1]])}],
 48:[C2,0,0,t=>{const w=S(t,.5,1)*(1-S(t,2.9,3.6)),u=.5+.42*Math.sin(t*3.1),v=.5+.42*Math.sin(t*2.6+2),k=1-a;for(const[y,m]of[[UP,u],[DN,v]])two(y,w>.02?[me,[k*m*w,'R'],[k*(1-m)*w,'B'],[k*(1-w),'Y']]:[me,[k,'Y','?',1.6,D1]])}],
 49:[C2,0,0,t=>{const p=S(t,.9,2.6),k=1-a;two(UP,[me,[(q-a)*p,'R',p>.5?'탄핵 반대':'',1.35],[(1-q)*p,'B'],[k*(1-p),'Y']]);two(DN,[me,[k,'y','?',1.6,D1]]);LA(S(t,0,.5))}],
 50:[C2,0,0,t=>{const p=S(t,.9,2.6),k=1-a;two(UP,[[a,'R','온 학생',.58,'#fff',.25,1],[q-a,'R','탄핵 반대',1.35],[1-q,'B']]);two(DN,[me,[(.5-a)*p,'R',p>.6?'탄핵 반대':'',1.35],[.5*p,'B',p>.5?'탄핵 찬성':'',1.35],[k*(1-p),'Y']]);LA(1);LB(S(t,0,.5))}],
 51:[C2,0,0,t=>{two(UP,[me,[q-a,'R','탄핵 반대',1.35],[1-q,'B']]);two(DN,[me,[.5-a,'R','탄핵 반대',1.35],[.5,'B','탄핵 찬성',1.35]]);LA(1);LB(1);RS(S(t,3.9,4.5))}],
 52:[C2,0,0,()=>{two(UP,[me,[q-a,'r','탄핵 반대',1.35,'#c99a95'],[1-q,'b']]);two(DN,[me,[.5-a,'r','탄핵 반대',1.35,'#c99a95'],[.5,'b','탄핵 찬성',1.35,'#9db2dd']]);LA(1);LB(1);RS(1)}],
 53:[C2,0,0,t=>schools(i=>E(t,.1+i*.28,.9+i*.28),()=>['R','Y',D1])],
 54:[C2,0,0,()=>schools(()=>1,i=>i>3?['R','Y',D1]:['r','y',D1])],
 55:[C2,0,0,()=>schools(()=>1,()=>['R','y',D1])],
 56:[C2,0,0,()=>{two(UP,[me,[q-a,'r'],[1-q,'b']]);two(DN,[me,[.5-a,'R','탄핵 반대',1.35],[.5,'B','탄핵 찬성',1.35]]);LB(1)}],
 57:[C2,0,0,t=>{const p=S(t,.6,2.4),k=2227/10160,m=11/10159;two(UP,[[k*p,'R',p>.9?'온 2,227명':'',.66,'#fff',.25,1],[1-k*p,'r','안 온 학생',.9,'#e8b9b3']]);two(DN,[[m*p,'Z'],[1-m*p,'b','안 온 학생',.9,'#b9cbee']]);label('탄핵 반대 학생 10,160명 중',.86,-8.15,3.98,.3);label('2,227명이 와야 하고',.86,8.1,3.98,.3,'#ff8378',1,S(t,2,2.5));label('나머지 학생 10,159명 중',.86,-8.15,.48,.3);label('11명만 와야 한다',.86,8.1,.48,.3,'#8fb6ff',1,S(t,2.5,3))}],
 59:[C1,1,0,()=>{big([[a,'R','2,238명',.54,'#fff',.5],[1-a,'Y','18,081명은 모른다',1.75,D1]]);label('온 학생',.8,-8.1,4.62,.5,'#ff8378')}],
 67:[C1,1,3,()=>{big([[a,'R','2,238명',.54,'#fff',.5],[1-a,'y']]);label('온 학생',.8,-8.1,4.62,.5,'#ff8378')}],
 68:[C1,1,0,()=>{big([[a,'r','',.54,'#fff',.5],[1-a,'Y','탄핵 찬성일까?',1.75,D1]])}],
 69:[C1,1,0,()=>{big([[a,'r','',.54,'#fff',.5],[1-a,'Y','찬성표도 반대표도 아니다',1.68,D1]])}],
 71:[C1,1,1,t=>{const p=S(t,.5,2.6),L=2032/2238;big([[p,'R',p>.7?'총회에 온 2,238명':'',1.9],[1-p,'N']]);const m=new THREE.Mesh(new THREE.BoxGeometry(.1,5,.1),new THREE.MeshBasicMaterial({color:'#ffffff'}));m.position.set(-8+16*L,2.5,.4);g.add(m);label('정해진 인원 2,032명',.78,-8+16*L+.1,5.3,.4,'#fff',1)}]};
const A=mk(),B=mk(),ac=A.getContext('2d'),bc=B.getContext('2d');
function shot(s,mir){const sc=new THREE.Scene(),q=g.clone();if(mir){q.scale.y=-1;q.traverse(m=>{if(m.name==='t')m.visible=false})}sc.add(q);ren.render(sc,cam);return ren.domElement}
let last=0;
window.cut=(n,t,k=1)=>{if(k!==last){last=K=k;for(const x of[out,ac,bc]){x.canvas.width=W*k;x.canvas.height=H*k;x.setTransform(k,0,0,k,0,0)}ren.setPixelRatio(k);ren.setSize(W,H,false)}
  const[c,who,red,go]=CUT[n],s={c,who,red};g=new THREE.Group();go(t);
  cam.position.set(...c.p);cam.rotation.set(-Math.atan((540-c.hz)/(540/Math.tan(14*Math.PI/180))),0,0);
  const D=(x,i,fl,al,op)=>{x.filter=fl||'none';x.globalAlpha=al??1;x.globalCompositeOperation=op||'source-over';x.drawImage(i,0,0,W,H);x.filter='none';x.globalAlpha=1;x.globalCompositeOperation='source-over'};
  D(out,c.bg);shot(s,1);
  // 바닥에 비친 빛: 세로로 번지게 하고 돌 무늬를 곱한다
  ac.fillStyle='#000';ac.fillRect(0,0,W,H);D(ac,ren.domElement,'blur('+9*K+'px)',.75,'lighter');D(ac,ren.domElement,'blur('+70*K+'px)',.8,'lighter');D(ac,c.bg,'grayscale(1) brightness(4.2) contrast(1.15)',1,'multiply');
  out.save();out.beginPath();out.rect(0,c.fl,W,H);out.clip();D(out,A,'',.95,'screen');out.restore();
  shot(s,0);bc.clearRect(0,0,W,H);D(bc,ren.domElement);
  D(out,B,'blur('+60*K+'px)',.55,'screen');D(out,B,'blur('+16*K+'px)',.5,'screen');D(out,B);
  if(s.who){for(const[i,x,y]of[...WHO].sort((p,q)=>p[2]-q[2])){const u=1672/12,sx=Math.max(0,109+i*132.1-62),h=(y-c.hz)*.327*190/157,w=h*124/190;   // 오려 둔 사람 한 칸
    const k=document.createElement('canvas');k.width=124;k.height=190;const q=k.getContext('2d');q.drawImage(PP,sx,0,124,190,0,0,124,190);
    const top=y-h*175/190;const r=document.createElement('canvas');r.width=124;r.height=190;const rc=r.getContext('2d');rc.drawImage(k,0,0);rc.globalCompositeOperation='source-in';const near=x<400;rc.fillStyle=s.red===2?'#c4d0e6':s.red===1||near?'#ff5a48':s.red===3?'#4a3c1e':'#ffc94d';rc.fillRect(0,0,124,190);
    out.save();out.globalAlpha=.6;out.filter='blur('+7*K+'px) brightness(0)';out.translate(x,y-3);out.scale(1,-1.15);out.drawImage(k,-w/2,-h*175/190,w,h);out.restore();
    out.save();out.filter='blur('+1.6*K+'px)';out.globalAlpha=.85;out.drawImage(r,x-w/2-1,top-1.5,w+2,h);out.restore();
    out.save();out.filter='brightness(.3) contrast(1.1)';out.drawImage(k,x-w/2,top,w,h);out.restore()}};g.traverse(m=>{m.geometry?.dispose();for(const q of[].concat(m.material||[])){q.map?.dispose();q.dispose()}});return out.canvas.toDataURL('image/jpeg',.95)};
window.ready=()=>[P1,P2,PP].every(i=>i.complete);
