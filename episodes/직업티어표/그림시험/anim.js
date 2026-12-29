// 견본 그림(make.py)을 움직여 5초 영상으로 만든다. 크레딧 0. node anim.js 출력.mp4
const {chromium}=require('playwright'),{execSync,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
(async()=>{
 let h=execSync('python3 make.py',{cwd:__dirname}).toString();
 h=h.replace('<ellipse cx="1310"','<g id="truck"><ellipse cx="1310"').replace('<rect x="70" y="80"','</g><g id="card"><rect x="70" y="80"').replace('<text x="1880"','</g><text x="1880"');
 const d=fs.mkdtempSync(path.join(os.tmpdir(),'anim')),b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
 await p.setContent(h);
 await p.evaluate(()=>{
  const q=s=>[...document.querySelectorAll(s)],T=q('#truck')[0],C=q('#card')[0],S=q('svg')[0];
  const bolts=q('#truck circle[r="5"]').map(e=>[e,e.getAttribute('transform').match(/[\d.]+/g).map(Number)]);
  const bars=q('#card rect[width="54"]').map((e,i)=>[e,e.getAttribute('fill'),i]).filter(x=>x[1]!='#3a4163');
  const cl=x=>Math.max(0,Math.min(1,x));
  window.frame=t=>{
   const k=1-Math.pow(1-cl(t/1.7),3),x=1250*(1-k),hit=cl(1-Math.abs(t-1.75)/.25);
   T.setAttribute('transform',`translate(${x},${t<1.7?Math.sin(t*40)*3:Math.sin(t*26)*1.4})`);
   bolts.forEach(([e,[a,cx,cy]])=>e.setAttribute('transform',`rotate(${a+x/62*57.3} ${cx} ${cy})`));
   S.style.transform=`translate(${Math.sin(t*90)*9*hit}px,${Math.cos(t*80)*7*hit}px) scale(${1+.02*hit})`;
   const u=cl((t-1.7)/.45),c=u?1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2):0;
   C.setAttribute('transform',`translate(${-760*(1-c)},0)`);
   bars.forEach(([e,f],i)=>{const v=cl((t-2.3-i*.13)/.12);e.setAttribute('fill',v>0?(v<1?'#ffffff':f):'#3a4163')});
  }});
 const F=30,N=150;
 for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/F);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})}
 await b.close();
 execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',''+F,'-i',`${d}/%03d.jpg`,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',process.argv[2]]);
 fs.rmSync(d,{recursive:true});
})()
