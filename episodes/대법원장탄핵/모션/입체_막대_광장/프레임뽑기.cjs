// node cap.cjs 나올폴더 컷:시작:끝[:배율] ... (시작=끝이면 한 장)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[, ,o,...J]=process.argv;const P=process.env.HOME+'/.cache/hyperframes_점수판/proj3d_move';
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+P+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>ready());
await p.evaluate(()=>Promise.all([document.fonts.load('900 220px P'),document.fonts.load('700 30px P')]));
for(const j of J){const[n,a,z,k]=j.split(':').map(Number),F=Math.round((z-a)*30);for(let i=0;i<=F;i++){const f=`${o}/${n}_${String(Math.round(a*30)+i).padStart(4,'0')}.jpg`;if(fs.existsSync(f))continue;const s=Date.now();const d=await p.evaluate(([n,t,k])=>cut(n,t,k),[n,a+i/30,k||1]);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));if(!i)console.log(n,Date.now()-s,'ms')}}await b.close()})()
