// 여섯 학교의 전교생을 똑같이 100명으로 줄여 놓은 장면. draw(t)가 t초 화면을 그린다(38초). 값은 실험/학교별_100명.py
import * as THREE from 'three';
const W=1920,H=1080,$=q=>document.querySelector(q),$$=q=>[...document.querySelectorAll(q)];
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,k)=>a+(b-a)*k,io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),seg=(t,a,d,e=io)=>e(clamp((t-a)/d));
// 이름, 100명 중 표결한 사람, 그중 규탄 찬성
const S=[['계명대',11,11],['중앙대',12,11],['서울대',15,14],['부산대',19,18],['경상국립대',20,20],['유니스트',22,21]];
const ren=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.toneMapping=THREE.ACESFilmicToneMapping;ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
const sc=new THREE.Scene();sc.background=new THREE.Color('#0a0f1c');const cam=new THREE.PerspectiveCamera(30,W/H,.1,300);
sc.add(new THREE.HemisphereLight('#cfdcff','#1c202b',1.25));const key=new THREE.DirectionalLight('#fff0d4',2.6);key.position.set(-14,30,16);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-22,right:22,top:18,bottom:-18});sc.add(key);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(300,300),new THREE.MeshLambertMaterial({color:'#141b2d'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);
const geo=new THREE.LatheGeometry([[0,0],[.25,0],[.25,.22],[.13,.62],[.1,.68],[.19,.78],[.19,.9],[.1,1.03],[0,1.05]].map(p=>new THREE.Vector2(...p)),20);
const im=new THREE.InstancedMesh(geo,new THREE.MeshStandardMaterial({roughness:.42}),600);im.castShadow=true;im.frustumCulled=false;sc.add(im);
const GX=11.2,GZ=10.4,pos=S.map((_,i)=>[(i%3-1)*GX,(i<3?-.5:.5)*GZ]);
pos.forEach(([x,z])=>{const r=new THREE.Shape(),w=4.3,h=2.75,q=.5;r.moveTo(-w+q,-h);r.lineTo(w-q,-h);r.quadraticCurveTo(w,-h,w,-h+q);r.lineTo(w,h-q);r.quadraticCurveTo(w,h,w-q,h);r.lineTo(-w+q,h);r.quadraticCurveTo(-w,h,-w,h-q);r.lineTo(-w,-h+q);r.quadraticCurveTo(-w,-h,-w+q,-h);
  const m=new THREE.Mesh(new THREE.ExtrudeGeometry(r,{depth:.35,bevelSize:.08,bevelThickness:.08,bevelSegments:3}),new THREE.MeshStandardMaterial({color:'#8b5f3a',roughness:.6}));m.rotation.x=-Math.PI/2;m.position.set(x,0,z);m.receiveShadow=true;m.castShadow=true;sc.add(m)});
const Y=new THREE.Color('#ffae12'),D=new THREE.Color('#77736f'),F=new THREE.Color('#fff3d6'),C=new THREE.Color(),o=new THREE.Object3D();
const T1=[8.8,17,18.1,19.2,20.3,21.4],T2=30.2;
const near=[[pos[0][0],11,pos[0][1]+12.6],[pos[0][0],1.1,pos[0][1]]],wide=[[0,32.5,23.4],[0,0,-1.5]];
const fade=(e,t,a,b)=>{const k=seg(t,a,.5,out);e.style.opacity=k*(1-seg(t,b,.35,out));e.style.transform=`translateY(${(1-k)*26}px)`};
const V=new THREE.Vector3();
window.draw=t=>{
  const k=seg(t,15.3,2.4),d=t*.03;cam.position.set(mix(near[0][0]+Math.sin(d)*2-.5,(d-.8)*1.6,k),mix(near[0][1]-t*.05,wide[0][1],k),mix(near[0][2]-t*.05,wide[0][2]-t*.03,k));cam.lookAt(...near[1].map((v,i)=>mix(v,wide[1][i],k)));
  cam.updateMatrixWorld();
  S.forEach(([n,a,y],s)=>{for(let i=0;i<100;i++){const c=i%20,r=Math.floor(i/20),id=s*100+i,j=(4-r)*20+c;   // 앞줄부터 켠다
    const pop=s?seg(t,15.6+s*.12,.6,out):seg(t,.5+i*.012,.5,out),on=j<a?seg(t,T1[s]+j*.07,.35,out):0,more=j>=y&&j<50?seg(t,T2+s*.25+(j-y)*.025,.35,out):0;
    const hop=j<a?Math.sin(Math.PI*clamp((t-T1[s]-j*.07)/.5))*.55:0;
    o.position.set(pos[s][0]-3.8+c*.4,.43+hop+(1-pop)*3,pos[s][1]-2+r*1);o.scale.setScalar(.0001+.84*pop);o.updateMatrix();im.setMatrixAt(id,o.matrix);
    C.copy(D).lerp(Y,on);if(more)C.lerp(F,more);im.setColorAt(id,C)}
    const e=$('#s'+s);V.set(pos[s][0],1.5,pos[s][1]-2.9).project(cam);const show=s?seg(t,T1[s]-.3,.5,out):seg(t,15.9,.8,out);
    e.style.opacity=show;e.style.left=(V.x*.5+.5)*W+'px';e.style.top=(-V.y*.5+.5)*H+'px';const m=seg(t,T2+s*.25,.5,out);
    e.querySelector('.p').style.opacity=1-m;e.querySelector('.q').style.opacity=m});
  im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true;
  fade($('#a'),t,1,7.9);fade($('#b'),t,8.3,15.3);fade($('#f1'),t,8.9,15.3);fade($('#f2'),t,11,15.3);fade($('#c1'),t,16.6,23.6);fade($('#c2'),t,24,29.6);fade($('#c3'),t,29.9,99);
  fade($('#n1'),t,16.6,29.6);fade($('#n2'),t,29.9,99);$('#k3').style.opacity=seg(t,T2,.5,out);$('#k1').textContent=t<T2?'표결한 학생':'규탄 찬성';$('#k2').textContent=t<T2?'오지 않은 학생':'나머지';
  ren.render(sc,cam);$('#c').dataset.t=t.toFixed(3);
};
