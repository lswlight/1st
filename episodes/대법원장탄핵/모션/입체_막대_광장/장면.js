// 동동이가 그린 밤 광장 위에 빛 막대를 세운다. 길이는 실제 인원 비율. draw(n)은 n번 장면의 정지 화면(0~5).
// 순서: 광장 사진 → 바닥에 비친 막대(돌 무늬와 섞음) → 번지는 빛 → 막대 → 학생 뒷모습
import * as THREE from 'three';
const W=1920,H=1080,$=q=>document.querySelector(q),f=n=>n.toLocaleString();
const out=$('#c').getContext('2d'),mk=()=>{const k=document.createElement('canvas');k.width=W;k.height=H;return k};
const img=s=>{const i=new Image();i.src='a/'+s;return i},P1=img('plaza1.jpg'),P2=img('plaza2.jpg'),PP=img('people.png');
const ren=new THREE.WebGLRenderer({canvas:mk(),antialias:true,alpha:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.setClearColor(0,0);
const cam=new THREE.PerspectiveCamera(28,W/H,1,200);
const C={R:['#cf0f0a','#ff4a3a'],B:['#0a43d2','#4a90ff'],Y:['#eb9c08','#ffcf52'],Z:['#dfe6f2','#ffffff'],r:['#4a1512','#a8433a'],b:['#10234f','#3f66b0']};
const tex=(w,h,fn)=>{const k=document.createElement('canvas');k.width=w;k.height=h;fn(k.getContext('2d'),w,h);const t=new THREE.CanvasTexture(k);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t};
let g;
function text(s,h,c){const F='900 220px P',q=document.createElement('canvas').getContext('2d');q.font=F;const w=Math.ceil(q.measureText(s).width)+60;const m=new THREE.Mesh(new THREE.PlaneGeometry(h*w/290,h),new THREE.MeshBasicMaterial({transparent:true,depthTest:false,map:tex(w,290,x=>{x.font=F;x.textBaseline='middle';if(c!=='#1b1002'){x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=22;x.shadowOffsetY=6}x.fillStyle=c||'#fff';x.fillText(s,30,150)})}));m.renderOrder=9;m.name='t';return m}
// 유리 상자: 안쪽 모서리가 비쳐 두께가 보인다
function bar(x0,y,z,L,h,d,ps){let x=x0;for(const[r,c,t,th,tc,pop=0,box]of ps){const w=L*r,W2=w-Math.min(.07,w*.2),cx=x+w/2,cz=z-d/2+pop,c0=new THREE.Color(C[c][0]),c1=new THREE.Color(C[c][1]);
  const face=(hi,lo,a,sh)=>new THREE.MeshBasicMaterial({transparent:true,opacity:a,map:tex(1024,256,(k,A,B)=>{const q=k.createLinearGradient(0,0,0,B);q.addColorStop(0,'#'+c0.clone().lerp(c1,hi).getHexString());q.addColorStop(1,'#'+c0.clone().multiplyScalar(lo).getHexString());k.fillStyle=q;k.fillRect(0,0,A,B);if(sh){k.fillStyle='rgba(255,255,255,.08)';for(const[u,v]of[[.05,.15],[.24,.03],[.66,.2]]){k.beginPath();k.moveTo(A*u+60,0);k.lineTo(A*(u+v)+60,0);k.lineTo(A*(u+v)-60,B);k.lineTo(A*u-60,B);k.fill()}}})});
  const sd=face(.1,.35,.95),m=new THREE.Mesh(new THREE.BoxGeometry(W2,h,d),[sd,sd,face(1,.95,.96),sd,face(.4,.5,.9,W2>1.5),sd]);m.position.set(cx,y+h/2,cz);g.add(m);
  const e=box?.1:.05,em=new THREE.MeshBasicMaterial({color:box?'#ffffff':c1}),in_=new THREE.MeshBasicMaterial({color:c1,transparent:true,opacity:.28,depthTest:false});
  const ed=(a,b,c2,px,py,pz,mt)=>{const k=new THREE.Mesh(new THREE.BoxGeometry(a,b,c2),mt);k.position.set(cx+px,y+h/2+py,cz+pz);k.renderOrder=mt===in_?2:3;g.add(k)};
  if(W2>.3){for(const s of[-1,1]){ed(W2+e,e,e,0,s*h/2,d/2,em);ed(e,h+e,e,s*W2/2,0,d/2,em);ed(W2,.035,.035,0,s*h/2,-d/2,in_);ed(.035,h,.035,s*W2/2,0,-d/2,in_);for(const q of[-1,1])ed(.035,.035,d,s*W2/2,q*h/2,0,in_)}}
  if(t){const l=text(t,th,tc);l.position.set(cx,y+h*.54,z+pop+.06);g.add(l)}x+=w}}
const label=(s,h,x,y,z,c,right)=>{const l=text(s,h,c),w=l.geometry.parameters.width;l.position.set(right?x-w/2:x+w/2,y,z);g.add(l)};
const a=2238/20319,C1={p:[0,3.2,21.6],hz:436,bg:P1,fl:536},C2={p:[0,7.6,23.6],hz:236,bg:P2,fl:410};
// 학생: [몇 번째 사람, 가로 자리, 발 높이(화면 픽셀)]
const WHO=[[0,300,905],[1,455,872],[2,640,930],[3,770,880],[4,905,968],[5,1045,890],[6,1180,938],[7,1325,876],[8,1470,915],[9,1610,958],[10,1745,886],[11,160,955]];
const SC=[
 {h:'총회에 온 학생 <em>2,238명</em>',n:'오른쪽 끝의 흰 조각: 규탄 반대 1명, 기권·무효 10명',c:C1,who:1,go(){bar(-8,0,0,16,4.2,3,[[2227/2238,'R','탄핵 반대 2,227명',2.1],[11/2238,'Z']])}},
 {h:'그런데 전교생은 <em>20,319명</em>',n:'막대 길이 = 실제 인원 비율',c:C1,who:1,go(){bar(-8,0,0,16,4.2,3,[[a,'R','2,238명',.54,'#fff',.5],[1-a,'Y','투표 안 한 학생 18,081명',1.75,'#1b1002']]);label('온 학생',.8,-8.1,4.62,.5,'#ff8378')}},
 {h:'투표 안 한 학생의 생각은?',n:'흰 테두리 밖은 실제 조사가 아니라 가정한 것',c:C2,go(){
  bar(-8,4.55,0,16,2,2,[[a,'R','온 학생',.58,'#fff',.25,1],[20217/20319-a,'R','탄핵 반대',1.35],[1-20217/20319,'B']]);label('만약 거의 모두 탄핵 반대라면',.86,-8.15,3.98,.3);label('총회 결과 99.5%',.86,8.1,3.98,.3,'#ffc73f',1);
  bar(-8,1.05,0,16,2,2,[[a,'R','온 학생',.58,'#fff',.25,1],[.5-a,'R','탄핵 반대',1.35],[.5,'B','탄핵 찬성',1.35]]);label('만약 절반만 탄핵 반대라면',.86,-8.15,.48,.3);label('총회 결과 99.5%',.86,8.1,.48,.3,'#ffc73f',1)}},
 {h:'다른 학교도 마찬가지',n:"빨강: 총회에서 표결한 학생 · '약'은 정족수로 계산한 어림값",c:C2,go(){[['계명대',20319,2238,0],['중앙대',23840,2803,1],['서울대',16310,2410,1],['부산대',18984,3529,1],['경상국립대',23373,4737,0],['유니스트',1836,398,1]].forEach(([t,n,v,ap],i)=>{const y=.15+(5-i)*1.14;
  bar(-5.3,y,0,13.6,.9,1.1,[[v/n,'R',f(v)+'명',.5,'#fff',.1],[1-v/n,'Y','투표 안 함 '+(ap?'약 ':'')+f(ap?Math.round((n-v)/100)*100:n-v)+'명',.66,'#1b1002']]);label(t,.72,-8.7,y+.47,.1)})}},
 {h:'이 결과가 나오려면 <em>202배</em>',n:'만약 절반만 탄핵 반대라면 · 계산한 값이지 실제 조사가 아님',c:C2,go(){
  bar(-8,4.55,0,16,2,2,[[2227/10160,'R','온 2,227명',.66,'#fff',.25,1],[1-2227/10160,'r','안 온 학생',.9,'#e8b9b3']]);label('탄핵 반대 학생 10,160명 중',.86,-8.15,3.98,.3);label('2,227명이 와야 하고',.86,8.1,3.98,.3,'#ff8378',1);
  bar(-8,1.05,0,16,2,2,[[11/10159,'Z'],[1-11/10159,'b','안 온 학생',.9,'#b9cbee']]);label('나머지 학생 10,159명 중',.86,-8.15,.48,.3);label('11명만 와야 한다',.86,8.1,.48,.3,'#8fb6ff',1)}},
 {h:'투표 안 한 <em>18,081명</em>은',n:'계명대 전교생 20,319명 기준',c:C1,who:1,go(){bar(-8,0,0,16,4.2,3,[[a,'R','2,238명',.54,'#fff',.5],[1-a,'Y','찬성표도 반대표도 아니다',1.68,'#1b1002']]);label('온 학생',.8,-8.1,4.62,.5,'#ff8378')}}];
const A=mk(),B=mk(),ac=A.getContext('2d'),bc=B.getContext('2d');
function shot(s,mir){const sc=new THREE.Scene(),q=g.clone();if(mir){q.scale.y=-1;q.traverse(m=>{if(m.name==='t')m.visible=false})}sc.add(q);ren.render(sc,cam);return ren.domElement}
function draw(n){const s=SC[Math.max(0,Math.min(SC.length-1,Math.floor(n)))],c=s.c;if(!PP.complete||!c.bg.complete){return new Promise(r=>setTimeout(r,60)).then(()=>draw(n))}
  g=new THREE.Group();s.go();$('#h').innerHTML=s.h;$('#n').textContent=s.n;
  cam.position.set(...c.p);cam.rotation.set(-Math.atan((540-c.hz)/(540/Math.tan(14*Math.PI/180))),0,0);
  const D=(x,i,fl,al,op)=>{x.filter=fl||'none';x.globalAlpha=al??1;x.globalCompositeOperation=op||'source-over';x.drawImage(i,0,0,W,H);x.filter='none';x.globalAlpha=1;x.globalCompositeOperation='source-over'};
  D(out,c.bg);shot(s,1);
  // 바닥에 비친 빛: 세로로 번지게 하고 돌 무늬를 곱한다
  ac.fillStyle='#000';ac.fillRect(0,0,W,H);D(ac,ren.domElement,'blur(9px)',.75,'lighter');D(ac,ren.domElement,'blur(70px)',.8,'lighter');D(ac,c.bg,'grayscale(1) brightness(4.2) contrast(1.15)',1,'multiply');
  out.save();out.beginPath();out.rect(0,c.fl,W,H);out.clip();D(out,A,'',.95,'screen');out.restore();
  shot(s,0);bc.clearRect(0,0,W,H);D(bc,ren.domElement);
  D(out,B,'blur(60px)',.55,'screen');D(out,B,'blur(16px)',.5,'screen');D(out,B);
  if(s.who){for(const[i,x,y]of[...WHO].sort((p,q)=>p[2]-q[2])){const u=1672/12,sx=Math.max(0,109+i*132.1-62),h=(y-c.hz)*.327*190/157,w=h*124/190;   // 오려 둔 사람 한 칸
    const k=document.createElement('canvas');k.width=124;k.height=190;const q=k.getContext('2d');q.drawImage(PP,sx,0,124,190,0,0,124,190);
    const top=y-h*175/190;const r=document.createElement('canvas');r.width=124;r.height=190;const rc=r.getContext('2d');rc.drawImage(k,0,0);rc.globalCompositeOperation='source-in';const red=s===SC[0]||x<400;rc.fillStyle=red?'#ff5a48':'#ffc94d';rc.fillRect(0,0,124,190);
    out.save();out.globalAlpha=.6;out.filter='blur(7px) brightness(0)';out.translate(x,y-3);out.scale(1,-1.15);out.drawImage(k,-w/2,-h*175/190,w,h);out.restore();
    out.save();out.filter='blur(1.6px)';out.globalAlpha=.85;out.drawImage(r,x-w/2-1,top-1.5,w+2,h);out.restore();
    out.save();out.filter='brightness(.3) contrast(1.1)';out.drawImage(k,x-w/2,top,w,h);out.restore()}}}
window.draw=draw;
