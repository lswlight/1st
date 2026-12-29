// AI 그림 두 장(ai_트럭.png, ai_배경.png)을 움직여 5초 영상으로 만든다. node anim_ai.js 출력.mp4
const {chromium}=require('playwright'),{execSync,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
(async()=>{
 const src=execSync('python3 make.py',{cwd:__dirname}).toString();
 const card=src.slice(src.indexOf('<rect x="70" y="80"'),src.indexOf('<text x="1880"'));
 const d=fs.mkdtempSync(path.join(os.tmpdir(),'anim'));
 for(const [a,b] of [['ai_트럭.png','t.png'],['ai_배경.png','b.png']])fs.copyFileSync(path.join(__dirname,a),path.join(d,b));
 const S=.42,X=745,Y=320,W=[[506,1266],[1907,1266],[2304,1266]],R=118; // 바퀴 가운데와 휠 반지름(원본 픽셀)
 // 카드 얼굴은 같은 그림의 기사 얼굴을 오려 쓴다
 const i=card.indexOf('<g clip-path="url(#c)">'),j=card.lastIndexOf('<rect',card.indexOf('fill="none" stroke="#ff8a2b"',i));
 const c2=card.slice(0,i)+`<g clip-path="url(#c)"><g transform="translate(110,190) scale(1.02) translate(-343,-418)"><image href="t.png" width="2688" height="1520"/></g></g>`+card.slice(j);
 fs.writeFileSync(d+'/p.html',`<!doctype html><meta charset=utf-8><style>body{margin:0;background:#666}</style><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" font-family="'Noto Sans KR','Noto Sans CJK KR',sans-serif" font-weight="800">
 <defs>${W.map(([x,y],k)=>`<clipPath id="k${k}"><circle cx="${x}" cy="${y}" r="${R}"/></clipPath>`).join('')}<filter id="f"><feGaussianBlur stdDeviation="9"/></filter></defs>
 <g id="all"><image id="bg" href="b.png" width="1920" height="1086"/>
 <g id="truck"><ellipse cx="${X+1150*S+70}" cy="932" rx="570" ry="20" fill="#1b1c2a" opacity=".55" filter="url(#f)"/><g id="body" ><g transform="translate(${X},${Y}) scale(${S})"><image href="t.png" width="2688" height="1520"/></g></g>
 <g transform="translate(${X},${Y}) scale(${S})">${W.map(([x,y],k)=>`<g class="w" data-x="${x}" data-y="${y}"><g clip-path="url(#k${k})"><image href="t.png" width="2688" height="1520"/></g></g>`).join('')}</g></g></g>
 <g id="card">${c2}</g><text x="1880" y="1010" font-size="26" fill="#fff" text-anchor="end">가상의 인물 · 숫자는 가정</text></svg>`);
 const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
 await p.goto('file://'+d+'/p.html');
 await p.evaluate(S=>{
  const $=s=>document.querySelector(s),A=s=>[...document.querySelectorAll(s)],cl=x=>Math.max(0,Math.min(1,x));
  const bars=A('#card rect[width="54"]').map(e=>[e,e.getAttribute('fill')]).filter(x=>x[1]!='#3a4163');
  window.frame=t=>{
   const e=1-Math.pow(1-cl(t/1.9),3),x=1300*(1-e),hit=cl(1-Math.abs(t-1.95)/.25);
   $('#truck').setAttribute('transform',`translate(${x},0)`);
   $('#body').setAttribute('transform',`translate(0,${t<1.9?Math.sin(t*38)*2.5:Math.sin(t*24)*1.1})`);
   A('.w').forEach(g=>g.setAttribute('transform',`rotate(${x/(186*S)*57.3} ${g.dataset.x} ${g.dataset.y})`));
   $('#bg').setAttribute('transform',`translate(${-20-60*(1-e)},-30) scale(1.06)`);
   $('#all').setAttribute('transform',`translate(${Math.sin(t*90)*8*hit},${Math.cos(t*80)*6*hit})`);
   const u=cl((t-1.9)/.45),c=u?1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2):0;
   $('#card').setAttribute('transform',`translate(${-760*(1-c)},0)`);
   bars.forEach(([r,f],k)=>{const v=cl((t-2.5-k*.12)/.12);r.setAttribute('fill',v>0?(v<1?'#ffffff':f):'#3a4163')});
  }},S);
 for(let n=0;n<150;n++){await p.evaluate(t=>frame(t),n/30);await p.screenshot({path:`${d}/${String(n).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})}
 await b.close();
 execFileSync('ffmpeg',['-y','-loglevel','error','-framerate','30','-i',`${d}/%03d.jpg`,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',process.argv[2]]);
 fs.rmSync(d,{recursive:true});
})()
