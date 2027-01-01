// 전교생 수만큼 의자가 있는 경기장. 의자 1개 = 학생 1명, 줄이지 않은 실제 인원. draw(n)은 n번 장면의 정지 화면이다.
import * as THREE from 'three';
const W=1920,H=1080,$=q=>document.querySelector(q);let sd=7;const rnd=()=>((sd=(sd*16807)%2147483647)/2147483647);
const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.toneMapping=THREE.ACESFilmicToneMapping;
const sc=new THREE.Scene();sc.background=new THREE.Color('#0d0c0e');const cam=new THREE.PerspectiveCamera(32,W/H,.5,900);
sc.add(new THREE.HemisphereLight('#fff0d8','#3a332e',1.5));const key=new THREE.DirectionalLight('#fff0d2',2);key.position.set(-50,120,90);sc.add(key);
// 학교: 이름, 전교생, 표결한 학생, 규탄 찬성, 전교생 수가 어림값인지, 규탄 반대(나머지는 기권·무효)
const S=[['계명대',20319,2238,2227,0,1],['중앙대',23840,2803,2521,1,7],['서울대',16310,2410,2310,1,31],['부산대',18984,3529,3487,1,14],['경상국립대',23373,4737,4684,0,15],['유니스트',1836,398,391,1,2]];
const A0=58,B0=36,SP=.86,ROW=1.02,RISE=.62,MAX=24000,gapN=18;
const at=(r,th)=>[(A0+r*ROW)*Math.cos(th),1.6+r*RISE,(B0+r*ROW)*Math.sin(th)];
function seats(N){const o=[];for(let r=0;o.length<N;r++){const a=A0+r*ROW,b=B0+r*ROW,M=720;let acc=0,next=0;for(let i=0;i<M&&o.length<N;i++){const t0=i/M*Math.PI*2-Math.PI/2,ds=Math.hypot(a*Math.sin(t0),b*Math.cos(t0))*Math.PI*2/M;acc+=ds;while(next<acc){const th=t0+Math.PI*2/M*(1-(acc-next)/ds),s=((th+Math.PI/2)/(Math.PI*2)*gapN+.5)%1;if(s>.035&&s<.965&&o.length<N){let d=th+Math.PI/2;if(d>Math.PI)d-=Math.PI*2;o.push({r,th,d:Math.abs(d)})}next+=SP}}}o.rows=o[o.length-1].r+1;return o}
// 계단
let stand;function build(R){if(stand)sc.remove(stand);const pr=[[-.9,0],[-.9,1.5]];for(let r=0;r<R;r++)pr.push([r*ROW-.5,1.5+r*RISE],[r*ROW+.5,1.5+r*RISE]);pr.push([R*ROW+.4,1.5+R*RISE+1.6],[R*ROW+1,1.5+R*RISE+1.6],[R*ROW+1,0]);
  const n=200,v=[],ix=[];pr.forEach(([o,y])=>{for(let i=0;i<=n;i++){const t=i/n*Math.PI*2;v.push((A0+o)*Math.cos(t),y,(B0+o)*Math.sin(t))}});for(let p=0;p<pr.length-1;p++)for(let i=0;i<n;i++){const a=p*(n+1)+i,b=a+n+1;ix.push(a,b,a+1,b,b+1,a+1)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setIndex(ix);const q=g.toNonIndexed();q.computeVertexNormals();stand=new THREE.Mesh(q,new THREE.MeshLambertMaterial({color:'#4a4441',side:THREE.DoubleSide}));sc.add(stand)}
const fld=new THREE.Mesh(new THREE.CircleGeometry(1,120),new THREE.MeshLambertMaterial({color:'#56624a'}));fld.rotation.x=-Math.PI/2;fld.scale.set(A0-2,B0-2,1);sc.add(fld);
const gnd=new THREE.Mesh(new THREE.PlaneGeometry(900,900),new THREE.MeshLambertMaterial({color:'#17161a'}));gnd.rotation.x=-Math.PI/2;gnd.position.y=-.1;sc.add(gnd);
const inst=(g,m)=>{const i=new THREE.InstancedMesh(g,m,MAX);i.frustumCulled=false;sc.add(i);i.setColorAt(0,new THREE.Color());return i};
const sg=new THREE.BoxGeometry(.56,.1,.5);{const b=new THREE.BoxGeometry(.56,.5,.09);b.translate(0,.25,-.25);const p=[...sg.attributes.position.array,...b.attributes.position.array],nn=[...sg.attributes.normal.array,...b.attributes.normal.array],ii=[...sg.index.array,...[...b.index.array].map(x=>x+24)];sg.setAttribute('position',new THREE.Float32BufferAttribute(p,3));sg.setAttribute('normal',new THREE.Float32BufferAttribute(nn,3));sg.deleteAttribute('uv');sg.setIndex(ii)}
const chair=inst(sg,new THREE.MeshLambertMaterial()),kid=inst(new THREE.LatheGeometry([[0,0],[.25,0],[.24,.4],[.13,.68],[.1,.72],[.19,.84],[.19,.97],[.1,1.1],[0,1.12]].map(p=>new THREE.Vector2(...p)),12),new THREE.MeshLambertMaterial()),sign=inst(new THREE.BoxGeometry(.46,.34,.04),new THREE.MeshLambertMaterial({}));
const Y=new THREE.Color('#e5231a'),G=new THREE.Color('#1467ff'),E=new THREE.Color('#ffc21a'),Z=new THREE.Color('#ffffff'),YP=Y,GP=G,C=new THREE.Color(),D=new THREE.Color('#4a4441'),o=new THREE.Object3D();let cur=-1,P,K,line;
function school(k){const[,N]=S[k];if(cur===k)return;cur=k;P=seats(N);build(P.rows);const c=S[k][2],tr=Math.max(8,Math.round(Math.sqrt(c)*.48)),w=c*SP/tr/2;
  P.forEach(p=>{p.key=Math.max(p.d*(B0+12)*1.15/w,p.r/tr*.98);p.u=rnd()});[...P].sort((a,b)=>a.key-b.key).forEach((p,i)=>{p.n=i;if(i===c)K=p.key});
  // 온 학생 자리를 두르는 흰 테두리
  if(line)sc.remove(line);const tb=K*w/((B0+12)*1.15),rb=Math.min(P.rows-.4,K*tr/.98),q=[],put=(r,d)=>{const v=at(r,-Math.PI/2+d);q.push(new THREE.Vector3(v[0],v[1]+1.3,v[2]))};
  for(let i=0;i<=30;i++)put(-.6,-tb+2*tb*i/30);for(let i=1;i<=12;i++)put(-.6+(rb+.6)*i/12,tb);for(let i=1;i<=30;i++)put(rb,tb-2*tb*i/30);for(let i=1;i<12;i++)put(rb-(rb+.6)*i/12,-tb);
  const cv=new THREE.CatmullRomCurve3(q,true,'catmullrom',.02);line=new THREE.Mesh(new THREE.TubeGeometry(cv,400,.42,8,true),new THREE.MeshBasicMaterial({color:'#ffffff'}));sc.add(line)}
// 장면: 학교, 빈자리의 생각(null이면 빈 의자, 숫자면 전교생 가운데 탄핵 반대인 사람), 카메라
const near=[[0,13.5,-5],[0,7.1,-46]],wide=[[0,128,172],[0,0,-21]];
const SC=[[0,null,near],[0,null,wide],[0,20217,wide],[0,10160,wide],[1,null,wide],[2,null,wide],[3,null,wide],[4,null,wide],[5,null,wide]];
const f=n=>n.toLocaleString('en')+'명';
window.draw=x=>{const n=clampI(Math.round(x));const[k,op,[cp,cl]]=SC[n];school(k);line.visible=op!==null;const[name,N,v,y,ap,ob]=S[k];cam.position.set(...cp);cam.lookAt(...cl);
  const rest=P.filter(p=>p.n>=v).sort((a,b)=>a.u-b.u),yes=new Set(op===null?[]:rest.slice(0,op-y).map(p=>p.n)),not={has:i=>i<v-y};   // 찬성하지 않은 학생은 눈에 띄게 앞줄 가운데에 모은다
  P.forEach((p,i)=>{const q=at(p.r,p.th),in_=p.n<v,g=in_||op!==null;o.position.set(...q);o.lookAt(0,q[1],q[2]*.25);o.scale.setScalar(1);o.updateMatrix();chair.setMatrixAt(i,o.matrix);chair.setColorAt(i,C.copy(g?D:E));
    o.scale.setScalar(g?1:0.0001);o.updateMatrix();kid.setMatrixAt(i,o.matrix);C.copy(in_?(p.n<ob?G:not.has(p.n)?Z:Y):yes.has(p.n)?YP:GP);kid.setColorAt(i,C);
    o.scale.setScalar(in_?1:0.0001);o.translateY(1.32);o.translateX((p.u-.5)*.12);o.updateMatrix();sign.setMatrixAt(i,o.matrix);sign.setColorAt(i,p.n<ob?G:not.has(p.n)?Z:Y)});
  [chair,kid,sign].forEach(m=>{m.count=N;m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true});
  const T=n===0?`규탄 찬성 <em>${f(y)}</em>`:n===1?`빈 의자 <em>${(N-v).toLocaleString('en')}개</em>`:n===2?`만약 빈자리도 <em>같은 생각</em>이라면?`:n===3?`만약 <em>절반만</em> 같은 생각이라면?`:`${name} <em>${f(v)}</em>`;
  $('#h').innerHTML=T;$('#s').innerHTML=n===0?`온 학생 ${f(v)} · 꽉 찬 관중석`:n===1?`계명대 전교생 ${f(N)} 가운데 온 학생은 ${f(v)}`:n<4?'총회 결과는 똑같이 <b>99.5%</b>':`전교생 ${ap?'약 ':''}${f(ap?Math.round(N/100)*100:N)} 가운데 표결한 학생`;
  const L=op===null?[['#f0342a','탄핵 반대(규탄 찬성)',f(y)],['#2f7bff','규탄 반대',f(ob)],['#ffffff','기권·무효',f(v-y-ob)],['#ffc21a','미투표',(ap?'약 ':'')+f(ap?Math.round((N-v)/100)*100:N-v)]]:[['#f0342a','탄핵 반대',''],['#2f7bff','탄핵 찬성',''],['box','실제로 온 학생 2,238명','']];
  $('#h').style.setProperty('--e',n===0||n===2||n===3?'#ff5244':'#ffc73f');
  $('#k').innerHTML=L.map(([c,t,q])=>`<span><i ${c==='box'?'class="x"':`style="background:${c}"`}></i>${t}${q?` <b>${q}</b>`:''}</span>`).join('');
  $('#n').textContent=op!==null?'테두리 밖은 실제 조사가 아니라 가정한 것':`의자 1개 = 학생 1명${ap?' · 전교생은 정족수로 계산한 어림값':''}`;
  ren.render(sc,cam);$('#c').dataset.t=x.toFixed(3)};
const clampI=n=>Math.min(SC.length-1,Math.max(0,n));
