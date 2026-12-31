"""'가상 학교 두 곳' 장면(대본 3판 45~49번, 38초, 소리 없음)을 HyperFrames 로 만든다. 크레딧 0.

  python3 가상학교.py 결과.mp4 [작업폴더]
사람 모양 1개는 전교생의 1%. 값은 ../실험/결과.txt 의 두 경우(98.9% 골고루 참석, 50%에 참석률 차이)다.
"""
import os,random,re,shutil,subprocess,sys
from pathlib import Path
out=Path(sys.argv[1]).resolve();work=Path(sys.argv[2] if len(sys.argv)>2 else Path.home()/".cache/hyperframes_점수판").resolve()
tool,proj=work/"tool",work/"proj_school"
env={**os.environ,"DO_NOT_TRACK":"1","HYPERFRAMES_NO_TELEMETRY":"1"}
if not (tool/"node_modules/hyperframes").exists():
    tool.mkdir(parents=True,exist_ok=True);(tool/"package.json").write_text('{"private":true}')
    subprocess.run(["npm","i","--silent","hyperframes@0.10.84","gsap@3","@fontsource/black-han-sans@5","@fontsource/do-hyeon@5"],cwd=tool,check=True)
shutil.rmtree(proj,ignore_errors=True);a=proj/"a";a.mkdir(parents=True)
shutil.copy(tool/"node_modules/gsap/dist/gsap.min.js",a);css=""
for n in ("black-han-sans","do-hyeon"):
    d=tool/"node_modules/@fontsource"/n;s=(d/"400.css").read_text()
    for f in set(re.findall(r"\./files/([\w.-]+\.woff2)",s)): shutil.copy(d/"files"/f,a)
    css+=re.sub(r",\s*url\([^)]*\.woff\) format\('woff'\)","",s).replace("./files/","").replace("swap","block")
(a/"fonts.css").write_text(css)
R=random.Random(7);Y,G="#ffd23f","#98a2b8"
def man(cls,x,y,c,extra=""):
    return f'<svg class="m {cls}" style="left:{x}px;top:{y}px;color:{c}" {extra} viewBox="0 0 36 72"><circle cx="18" cy="11" r="10"/><path d="M6 24h24a5 5 0 0 1 5 5v19a4 4 0 0 1-7 2v18a4 4 0 0 1-8 1V52h-4v17a4 4 0 0 1-8-1V50a4 4 0 0 1-7-2V29a5 5 0 0 1 5-5z"/></svg>'
def school(k,yes,go):
    """yes: 탄핵 반대인 자리, go: 총회에 간 자리"""
    slot=lambda i:(398+i%10*42,66+i//10*78);seat=lambda i:(40+i%20*39.6,402+i//20*63)
    h="".join(man("slot",*slot(i),"#3d4760") for i in range(20))
    for i in range(100):
        c=Y if i in yes else G;h+=man(f"g{k} gh"+(f" e{k}" if i in go else ""),*seat(i),c)
    for n,i in enumerate(go):
        (sx,sy),(x,y)=slot(n),seat(i);h+=man(f"w{k}",x,y,Y if i in yes else G,f'data-x="{sx-x:.1f}" data-y="{sy-y:.1f}"')
    win="".join(f'<i style="left:{36+c*92}px;top:{44+r*128}px"></i>' for r in range(3) for c in range(4))
    return f'''<section class="sc" id="S{k}"><div class="hall"><small>총회 결과</small><b id="r{k}">?</b></div>
<div class="roof"><span>가상 학교 {k}</span></div><div class="yard"></div>{h}
<div class="doors"><div class="d l" id="l{k}">{win}</div><div class="d r" id="d{k}">{win}</div></div><div class="q" id="q{k}">?</div>
<div class="tag" id="t{k}">전교생 가운데 <b>{'98.9%' if k==1 else '절반만'}</b> 탄핵 반대</div></section>'''
odd=R.randrange(100);y1=set(range(100))-{odd};go1=R.sample(sorted(y1),20)
y2=set(R.sample(range(100),50));go2=R.sample(sorted(y2),20)
stars="".join(f'<i class="star" style="left:{R.randrange(1920)}px;top:{R.randrange(420)}px;opacity:{R.uniform(.2,.8):.2f}"></i>' for _ in range(70))
page=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>가상 학교 두 곳</title><link rel="stylesheet" href="a/fonts.css"><script src="a/gsap.min.js"></script><style>
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1920px;height:1080px;overflow:hidden;background:#0d1220}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Do Hyeon";color:#fff;background:linear-gradient(#0b1020,#27304a 75%,#1a2133)}}
.star{{position:absolute;width:4px;height:4px;border-radius:2px;background:#fff}}
#world{{position:absolute;inset:0}}
.sc{{position:absolute;top:150px;width:860px;height:860px}}#S1{{left:60px}}#S2{{left:1000px}}
.hall{{position:absolute;left:0;top:0;width:860px;height:272px;background:#1b2338;border:5px solid #55617f;border-radius:28px}}
.hall small{{position:absolute;left:50px;top:46px;font-size:46px}}.hall b{{position:absolute;left:46px;top:108px;font:400 108px/1 "Black Han Sans";white-space:nowrap}}
.roof{{position:absolute;left:-14px;top:304px;width:888px;height:84px;background:#7d5a4a;clip-path:polygon(5% 0,95% 0,100% 100%,0 100%);text-align:center}}.roof span{{font-size:54px;line-height:84px}}
.yard{{position:absolute;left:0;top:388px;width:860px;height:458px;background:#10172a;border:5px solid #7d5a4a}}
.m{{position:absolute;width:29px;height:58px;overflow:visible}}.m *{{fill:currentColor}}
.doors{{position:absolute;left:5px;top:393px;width:850px;height:448px;overflow:hidden}}.d{{position:absolute;top:0;width:425px;height:448px;background:#c9a58a}}.d.l{{left:0;border-right:4px solid #8d6a56}}.d.r{{left:425px;border-left:4px solid #8d6a56}}.d i{{position:absolute;width:64px;height:88px;background:#ffe9a8;border:7px solid #8d6a56;border-radius:6px}}
.q{{position:absolute;left:0;width:860px;top:430px;text-align:center;font:400 360px/1.05 "Black Han Sans";color:#fff;-webkit-text-stroke:22px #1b2338;paint-order:stroke fill}}
.tag{{position:absolute;left:0;top:722px;width:860px;height:118px;text-align:center;font-size:48px;line-height:112px;white-space:nowrap}}.tag b{{font:400 88px/1 "Black Han Sans";color:{Y};vertical-align:-14px;margin:0 8px}}
.big{{position:absolute;left:0;width:1920px;top:28px;text-align:center;font:400 92px/1.1 "Black Han Sans";white-space:nowrap}}
.sign{{position:absolute;left:890px;width:140px;height:140px;border-radius:70px;background:#fff;color:#1b2338;text-align:center;}}.sign i{{position:absolute;left:34px;width:72px;height:17px;border-radius:8px;background:#1b2338}}.sign i:nth-child(1){{top:44px}}.sign i:nth-child(2){{top:79px}}.sign i:nth-child(3){{left:16px;top:62px;width:108px;transform:rotate(-58deg)}}
#key{{position:absolute;left:60px;bottom:18px;font-size:34px}}#key i{{display:inline-block;width:26px;height:26px;border-radius:13px;margin:0 10px 0 26px;vertical-align:-2px}}
#note{{position:absolute;right:60px;bottom:18px;font-size:32px;color:#c9d1e2}}
</style></head><body><div id="root" data-composition-id="root" data-start="0" data-duration="38" data-width="1920" data-height="1080" data-fps="30" data-motion-blur="on">
{stars}<div id="world">{school(1,y1,go1)}{school(2,y2,go2)}<div class="sign" id="eq" style="top:216px"><i></i><i></i></div><div class="sign" id="ne" style="top:660px"><i></i><i></i><i></i></div></div>
<div class="big" id="b1">총회 결과는 똑같다</div><div class="big" id="b2">학생들 생각도 똑같을까?</div><div class="big" id="n1">골고루 왔다</div><div class="big" id="n2">반대하는 학생이 훨씬 많이 왔다</div><div class="big" id="b3">누가 왔느냐가 달랐다</div>
<div id="key"><i style="background:{Y};margin-left:0"></i>탄핵 반대<i style="background:{G}"></i>그 밖의 생각</div>
<div id="note">조건을 정해 놓고 돌린 가상 계산 · 사람 1개 = 전교생의 1%</div></div>
<script>
const tl=gsap.timeline({{paused:true}}),E='power3.out';
gsap.set('.q,.tag,.sign,.big,#key',{{opacity:0}});gsap.set('.gh,.w1,.w2',{{opacity:0}});
// 45번 0~8초: 두 학교와 같은 결과
tl.fromTo('#S1',{{x:-1000}},{{x:0,duration:.9,ease:'back.out(1.1)'}},.2);
tl.fromTo('#S2',{{x:1000}},{{x:0,duration:.9,ease:'back.out(1.1)'}},.9);
const c={{v:0}},show=()=>{{for(const k of [1,2])document.getElementById('r'+k).textContent=c.v>0?c.v.toFixed(1)+'%':'?'}};
tl.fromTo(c,{{v:0}},{{v:98.9,duration:2,ease:'power2.out',onUpdate:show,immediateRender:false}},3.4);
tl.to('#r1,#r2',{{scale:1.12,duration:.18,yoyo:true,repeat:1,transformOrigin:'0 50%'}},5.4);
tl.fromTo('#eq',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.45,ease:'back.out(2)'}},5.6);
tl.fromTo('#b1',{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.4,ease:E}},5.7);
// 46번 8~14초: 물음표
tl.to('#b1',{{opacity:0,duration:.25}},8);tl.fromTo('#b2',{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.4,ease:E}},8.3);
tl.fromTo('#q1,#q2',{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.55,stagger:.35,ease:'back.out(2)'}},9);
tl.to('#q1,#q2',{{rotation:7,duration:.6,yoyo:true,repeat:5,ease:'sine.inOut'}},10.2);
tl.to('#world',{{scale:1.03,duration:5.6,ease:'none'}},8.3);
function open(k,o,T){{
 tl.to('#world',{{scale:1,duration:.5}},T);tl.to('#S'+o,{{opacity:.28,duration:.5}},T);
 tl.to('#eq',{{opacity:0,duration:.3}},T);tl.to('#b2',{{opacity:0,duration:.3}},T);
 tl.to('#q'+k,{{opacity:0,scale:1.6,duration:.3}},T+.5);
 tl.to('#l'+k,{{x:-430,duration:.9,ease:'power3.inOut'}},T+.7);tl.to('#d'+k,{{x:430,duration:.9,ease:'power3.inOut'}},T+.7);
 tl.set('.w'+k,{{opacity:1}},T+.7);tl.set('.g'+k,{{opacity:1}},T+.7);tl.to('#key',{{opacity:1,duration:.4}},T+1.3);
 tl.fromTo('#t'+k,{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:E}},T+2.7);
 document.querySelectorAll('.e'+k).forEach(e=>tl.set(e,{{opacity:.16}},T+4.5));
 document.querySelectorAll('.w'+k).forEach((e,i)=>{{const t=T+4.5+i*.09;
  tl.to(e,{{x:+e.dataset.x,duration:.75,ease:'power2.inOut'}},t);tl.to(e,{{y:+e.dataset.y-26,duration:.55,ease:'power2.out'}},t);tl.to(e,{{y:+e.dataset.y,duration:.2,ease:'power2.in'}},t+.55);}});
 tl.fromTo('#n'+k,{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.4,ease:E}},T+4.7);tl.to('#n'+k,{{opacity:0,duration:.3}},T+8);
 tl.to('#r'+k,{{color:'{Y}',scale:1.12,duration:.2,transformOrigin:'0 50%'}},T+7.05);tl.to('#r'+k,{{scale:1,duration:.2}},T+7.25);
}}
open(1,2,14);
tl.to('#S2',{{opacity:1,duration:.5}},22);open(2,1,22);
// 49번 30~38초: 나란히 비교
tl.to('#S1',{{opacity:1,duration:.6}},30);
tl.fromTo('#ne',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.45,ease:'back.out(2)'}},31.2);
tl.to('#t1 b,#t2 b',{{scale:1.12,duration:.2,yoyo:true,repeat:1,display:'inline-block'}},31.4);
tl.fromTo('#eq',{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:'back.out(2)',immediateRender:false}},33);
tl.to('.hall',{{borderColor:'{Y}',duration:.4}},33);
tl.fromTo('#b3',{{opacity:0,y:-60}},{{opacity:1,y:0,duration:.45,ease:E}},34.3);
tl.set({{}},{{}},38);
window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;
</script></body></html>'''
(proj/"index.html").write_text(page,encoding="utf-8")
subprocess.run(["npx","--no-install","hyperframes","render",str(proj),"-o",str(out),"-w","4","-q","looks"],cwd=tool,env=env,check=True,stdout=subprocess.DEVNULL)
print("완성:",out)
