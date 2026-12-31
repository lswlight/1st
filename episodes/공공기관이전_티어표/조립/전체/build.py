"""공공기관 이전 티어표 전체 화면. 문장·그림·글자 → 장마다 HyperFrames 프로젝트(full/p0~p8) + 시간표(full/scenes.json) + 효과음 자리(full/sfx.json)"""
import json,os,re,shutil,sys,math
from PIL import ImageFont
S0='/tmp/claude-0/s/630899010996/scratchpad/';os.chdir(S0)
J=json.load(open('full/lines.json'));W={};[W.update(json.load(open(f'full/w{i}.json'))) for i in(0,1,2)];J.update(json.load(open('full/lines_b.json')))
F=ImageFont.truetype('font/package/dist/public/static/alternative/Pretendard-Black.ttf',100) if os.path.exists('font/package/dist/public/static/alternative/Pretendard-Black.ttf') else ImageFont.truetype(os.popen("find font -name 'Pretendard-Black.*tf'|head -1").read().strip(),100)
def fit(t,mx,w):return min(mx,int(100*w/F.getlength(t)))
def at(id,k):
    for a,b,t in W[id]:
        if k in t:return a
    raise SystemExit(f'{id} 낱말 없음: {k}')
PIC={'011':[(.5,.5,1,.5,.5,1.06),(.68,.3,1.9,.68,.28,2.1)],'018':[(.5,.5,1.02,.5,.45,1.1),(.49,.36,2.3,.49,.34,2.5)],
'020':[(.5,.5,1.0,.5,.52,1.06),(.75,.55,1.5,.72,.55,1.4)],'023':[(.5,.5,1.0,.52,.48,1.07),(.60,.27,2.0,.60,.25,2.2),(.86,.34,2.2,.84,.34,2.35)],
'027':[(.36,.5,2.1,.42,.5,1.9),(.5,.5,1.1,.5,.5,1.0),(.71,.40,2.1,.71,.38,2.3)],'032':[(.6,.4,1.0,.62,.4,1.08)],'034':[(.5,.45,1.0,.5,.45,1.08),(.58,.45,1.6,.59,.45,1.7)],
'039':[(.80,.45,1.9,.84,.44,1.75),(.42,.45,1.9,.38,.45,1.9),(.5,.5,1.1,.5,.5,1.0)],'041':[(.5,.5,1.0,.5,.5,1.07),(.44,.55,2.0,.46,.53,2.2)],
'046':[(.38,.5,1.9,.42,.5,1.8),(.70,.33,1.9,.70,.31,2.1)],'051':[(.5,.5,1.02,.5,.5,1.1),(.56,.52,2.2,.56,.5,2.4)],
'053':[(.5,.5,1.0,.5,.48,1.07),(.72,.48,1.9,.72,.46,2.05)],'057':[(.5,.5,1.0,.5,.55,1.12),(.45,.7,1.8,.5,.62,1.9)],
'061':[(.5,.5,1.0,.5,.5,1.06),(.27,.5,1.5,.29,.5,1.6)],'063':[(.18,.66,1.9,.24,.62,1.8),(.5,.5,1.1,.5,.5,1.0)],
'067':[(.6,.45,1.12,.64,.4,1.5)],'070':[(.52,.5,1.35,.5,.5,1.0)]}
IM={'020':'020_v2','023':'023_고침','063':'063_v2','067':'067_v2','남말':'인터뷰_2','둘':'인터뷰_1_v2'}
P=lambda *a:list(a)   # (나오는 낱말, 제목, 큰 글자, 큰 글자가 찍히는 낱말, 아랫줄)
A,B='A','B'
SC=[ # 장마다: (제목 카드, [장면...])
(None,[
 ('host','1','인사',dict(bg='thumbA',big=[(0,'연봉 1억 3천','y'),('그래도','그래도 떠난다?','w')])),
 ('talk','1-1','남말',dict(src='66-3')),('talk','1-2','남망',dict(src='66-5',hold=1.5)),
 ('s2','2'),('s3','3'),
 ('panel','5','A','003',[P('','한 회사 노조 설문','86.9%','86','떠날 마음이 크다')]),
 ('speech','3-1'),
 ('host','6','인사',dict(bg='061',cut=1,big=[(.1,'과연 될까?','y'),(3.3,'왜 떠날까?','w')])),('host','7','인사',dict(bg='061',board=1,cut=1))]),
('맵',[
 ('panel','8','A','002',[P('','서울 · 수도권을 떠나는 곳','174곳','174','')]),
 ('panel','9','B','053',[P('','가장 많이 모이는 세종','27곳','27','')]),
 ('panel','10','A','011',[P('','대전 · 과학기술','19곳','과학',''),P('강원','강원 · 보건 의료','18곳','보건','')]),
 ('pic','11','011'),('host','12','태블릿',dict(bg='002',big=[(0,'회사 열 곳','y'),('딱','딱 세 가지만','w')])),
 ('list','13','B','027',['평균 연봉 ×2','서울까지 거리','이전 수당'],['연봉','서울','이전']),
 ('panel','14','A','034',[P('','멀리 갈수록','수당 더 많이','수당',''),P('전라','전라도 · 경상도','월 20만 원','20','')]),
 ('board','15',[],dict(cap='옮기는 직원의 조건 순위'))]),
('D',[
 ('host','16','태블릿',dict(bg='018',big=[('공','공영홈쇼핑','y'),(2.2,'→ 경남 진주','w')])),
 ('panel','17','B','018',[P('','평균 연봉','7,628만 원','7',''),P('이사','이사 갈 곳','경남 진주','경남','')]),
 ('pic','18','018'),('panel','19','A','018',[P('','시설 비용, 노조 계산','1,287억 원','1','')]),
 ('pic','20','020',dict(tag=['한국문화관광연구원','→ 제주 서귀포'])),
 ('panel','21','B','020',[P('','평균 연봉','8,059만 원','8',''),P('신입','신입 연봉','4,390만 원','4','')]),
 ('panel','22','A','020',[P('','174곳 가운데 제주로','단 1곳','딱','')]),
 ('pic','23','023'),('list','24','B','020',['연구원도 반발','제주도도 반발'],['연구원','제조도']),
 ('host','25','태블릿',dict(bg='053',big=[(.6,'서민금융진흥원','y'),(2.0,'→ 세종','w')])),
 ('panel','26','A','053',[P('','평균 연봉','7,030만 원','7','')]),
 ('pic','27','027'),('panel','28','A','003',[P('','퇴사 · 이직 고려','43.5%','43','노조 설문, 115명 응답')]),
 ('board','29',['D'])]),
('C',[
 ('host','30','놀람',dict(bg='032',big=[('한국공항','한국공항공사','y'),('청주','→ 충북 청주','w')])),
 ('panel','31','B','032',[P('','평균 연봉','7,359만 원','7',''),P('신입','신입 연봉','4,077만 원','4','')]),
 ('plane','32'),('panel','33','A','067',[P('','충북 혁신도시, 기혼 직원','38.8%','38','가족과 함께 이사')]),
 ('pic','34','034',dict(tag=['한국지역난방공사','→ 전남광주'])),
 ('panel','35','B','034',[P('','평균 연봉','8,803만 원','8',''),P('신입','신입 연봉','3,788만 원','3','')]),
 ('panel','36','A','041',[P('','광주전남 혁신도시','36.0%','상가','비어 있는 상가')]),
 ('host','37','놀람',dict(bg='039',big=[('한국마사회','한국마사회','y'),('영천','→ 경북 영천','w')])),
 ('panel','38','B','039',[P('','평균 연봉','9,727만 원','9','')]),
 ('pic','39','039'),('panel','40','A','067',[P('','김천 혁신도시, 기혼 직원','37.0%','37','가족과 함께 이사')]),
 ('pic','41','041'),('board','42',['C'])]),
('B',[
 ('host','43','계산기',dict(bg='046',big=[('코트라','코트라','y'),(3.4,'→ 부산','w')])),
 ('panel','44','B','046',[P('','평균 연봉','1억 940만 원','1','')]),
 ('panel','45','A','046',[P('','신입 연봉','3,817만 원','3',''),P('평균과','평균과 차이','7,000만 원 넘게','7','')]),
 ('pic','46','046'),('panel','47','A','027',[P('','주말마다 서울, 한 달 기찻값','43만 5,200원','43','')]),
 ('panel','48','B','070',[P('','혼자 가면, 많아야','월 65만 원','월',''),P('그것도','2년 뒤에는','0원','2년','')]),
 ('board','49',['B'])]),
('A',[
 ('host','50','심판',dict(bg='051',big=[('예금','예금보험공사','y'),(4.3,'→ 세종','w')])),
 ('pic','51','051'),('panel','52','B','051',[P('','평균 연봉','1억 29만 원','1',''),P('신입','신입 연봉','5,131만 원','5','')]),
 ('pic','53','053'),('host','54','심판',dict(bg='057',big=[('한국은행','한국은행','y'),(1.9,'→ 세종','w')])),
 ('panel','55','A','053',[P('','평균 연봉','1억 1,034만 원','1','열 곳 가운데 2위')]),
 ('panel','56','B','057',[P('','신입 연봉','5,845만 원','5','열 곳 가운데 1위')]),
 ('pic','57','057'),('panel','58','A','057',[P('','한국은행, 언제 얼마나?','협의해서 결정','따로','')]),
 ('panel','58-1','A','070',[P('','2025년 5월, 부산 유세','“그게 됩니까?”','그게',''),P('부산','그때 나온 말은','한국은행 → 부산','부산','')]),
 ('panel','58-2','B','053',[P('','지금은','한국은행 → 세종','세종','')]),
 ('board','59',['A'])]),
('S',[
 ('host','60','설명',dict(bg='061',big=[('처음','연봉 1억 3천','y'),('바로','바로 그 회사','w')])),
 ('pic','61','061',dict(tag=['한국투자공사','→ 전북 전주'])),
 ('panel','62','A','061',[P('','평균 연봉','1억 3,140만 원','1',''),P('공공기관','공공기관 전체에서','1위','등이에요','')]),
 ('pic','63','063'),('board','64',['S']),
 ('host','65','설명',dict(bg='061',big=[('86','86.9%','y'),('바로','바로 이 회사','w')])),
 ('panel','66','A','067',[P('','떠나려는 이유 1위','집과 생활','집과',''),P('76','노조 설문, 여러 개 선택','76.8%','76','')]),
 ('talk','66-1','둘',{}),('talk','66-2','민물',{}),('talk','66-3','남말',{}),('talk','66-4','남말',dict(z=(1.18,1.24,.55,.25))),
 ('talk','66-5','남망',dict(hold=.5)),('talk','66-6','남말',dict(z=(1.1,1.2,.55,.25))),('pic','67','067',dict(quiet=1))]),
('끝',[
 ('host','b1','인사',dict(bg='002',big=[(0,'한눈에 정리','y'),('S에','S에 가까울수록 좋은 조건','w')])),
 ('brief','b2','S',['한국투자'],'연봉 1등, 수당도 많다'),('brief','b3','A',['예금','한국은행'],'연봉 1억, 서울 1시간쯤'),('brief','b4','B',['코트라'],'연봉 높고 서울은 멀다'),
 ('brief','b5','C',['공항','지역','마사회'],'연봉이나 거리가 아쉽다'),('brief','b6','D',['공영','문화','서민'],'평균 근처 연봉에 이사까지'),
 ('board','68',[],dict(all=1)),
 ('panel','69','A','070',[P('','정부 지원, 많아야','2,510만 원','2',''),P('2년','지원 기간','2년뿐','2년',''),P('아파트','아파트 특별공급','없음','빠졌','')]),
 ('pic','70','070',dict(quiet=1)),
 ('host','71','인사',dict(bg='070',big=[('따라','따라간다?','y'),('떠날','떠난다?','w')])),('host','72','인사',dict(bg='063',cut=1,big=[(.2,'전주행 기차표','y')])),('end','end')]),
]
GAP=.62;LEAD=.10;q=lambda t:round(t*30)/30
TI={'S':['한국투자공사'],'A':['예금보험공사','한국은행'],'B':['코트라'],'C':['한국공항공사','한국지역난방공사','한국마사회'],'D':['공영홈쇼핑','한국문화관광연구원','서민금융진흥원']}
TWO={'한국문화관광연구원':'한국문화<br>관광연구원','한국지역난방공사':'한국지역<br>난방공사','서민금융진흥원':'서민금융<br>진흥원','한국투자공사':'한국<br>투자공사','예금보험공사':'예금<br>보험공사','한국공항공사':'한국<br>공항공사'}
COL={'S':'#ff5a5f','A':'#ff9f43','B':'#ffd42e','C':'#7bd88f','D':'#74b9ff'}
GO={'한국투자공사':'전주','예금보험공사':'세종','한국은행':'세종','코트라':'부산','한국공항공사':'청주','한국지역난방공사':'전남광주','한국마사회':'영천','공영홈쇼핑':'진주','한국문화관광연구원':'제주','서민금융진흥원':'세종'}
MEAN={'S':'최고','A':'좋음','B':'보통','C':'아쉬움','D':'많이 아쉬움'}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
scenes=[];sfx=[];T=0;out=[]
for pi,(card,LS) in enumerate(SC):
    ps=T;html=[];js=[];n=len(LS)
    clip=lambda i,cls,a,d,inner,st='':html.append(f'<section id="{i}" class="clip {cls}" data-start="{a-ps:.4f}" data-duration="{d:.4f}" style="{st}">{inner}</section>')
    used=set();im=lambda k:(used.add(IM.get(k,k)),f'assets/{IM.get(k,k)}.jpg')[1]
    if card in('D','C','B','A','S'):
        d=q(1.5);clip(f'ch{pi}','navy',T,d+.25,f'<div class="bigT" style="color:{COL[card]}">{card}</div><div class="bigL">등급</div><div class="bigM">직원 조건 {MEAN[card]}</div>')
        js.append(f'tl.fromTo("#ch{pi} .bigT",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:.24,ease:"power4.in"}},{T-ps+.12});tl.fromTo("#ch{pi} .bigL",{{x:500,opacity:0}},{{x:0,opacity:1,duration:.3,ease:"power3.out"}},{T-ps+.34});tl.fromTo("#ch{pi} .bigM",{{x:500,opacity:0}},{{x:0,opacity:1,duration:.3,ease:"power3.out"}},{T-ps+.5});tl.to("#ch{pi} .bigT",{{scale:1.06,duration:1.4,ease:"none"}},{T-ps+.36});')
        sfx.append((T+.34,'boom'));T+=d
    c0=T;c1=None
    for si,sc in enumerate(LS):
        k,id=sc[:2];i='s'+id.replace('-','_');opt=sc[-1] if isinstance(sc[-1],dict) else {}
        lid=opt.get('src',id)
        if k=='speech':say=7.65;d=q(7.667+.2);lead=0
        elif k=='end':say=0;d=q(7);lead=0
        else:say=J[lid]['dur']-.14;lead=LEAD;d=q(lead+say+GAP+opt.get('hold',0))
        a=T;r=a-ps;last=si==n-1;dd=d if last else d+.25;w=lambda x:lead+(at(lid,x) if isinstance(x,str) else x)
        rec=dict(id=id,kind=k,start=a,dur=d,lead=lead,say=J[lid]['dur'] if lid in J else say,wav=lid if lid in J else None)
        js_=[];enter='cut' if si==0 or opt.get('cut') else 'slide'
        def cam(sel,cw,ch,s,t0,du,ease='none'):js_.append(f'cam("{sel}",{cw},{ch},{list(s[:3])},{list(s[3:])},{r+t0:.3f},{du:.3f},"{ease}");')
        def slam(sel,t,rot=-2):
            js_.append(f'tl.fromTo("{sel}",{{opacity:0,scale:1.9,rotation:{rot*3}}},{{opacity:1,scale:1,rotation:{rot},duration:.2,ease:"power4.in"}},{r+max(0,t-.16):.3f});')
        if k in('host','talk'):
            rec.update(photo=sc[2],lip=lid if sc[2] not in('둘','남망') else None,bg=(IM.get(opt['bg'],opt['bg']) if 'bg' in opt else None),z=opt.get('z') or ((1.02,1.08,.5,.3) if k=='talk' else None))
            v=f'<video class="full" src="assets/h{id}.mp4" muted playsinline data-start="{r:.4f}" data-duration="{dd:.4f}"></video>'
            if k=='talk':
                clip(i,'',a,dd,'<div class="tag iv">가상 인터뷰</div>');html.append(v.replace('<video','<video id="v'+i+'"'));html[-1],html[-2]=html[-2],html[-1];enter='cut'
            else:
                ov='';y=130
                for bi,(tt,tx,c) in enumerate(opt.get('big',[])):
                    if bi==0:tt=0
                    fs=fit(tx,210 if c=='y' else 180,1010);ov+=f'<div class="st {c}" id="{i}b{bi}" style="left:80px;top:{y}px;font-size:{fs}px">{esc(tx)}</div>';y+=int(fs*1.32)
                    js_.append(f'tl.fromTo("#{i}b{bi}",{{opacity:0,x:-160}},{{opacity:1,x:0,duration:.26,ease:"back.out(1.5)"}},{r+max(.02,w(tt)-.05):.3f});') if not(id=='1' and bi==0) else None
                    sfx.append((a+w(tt),'tok'))
                if opt.get('board'):
                    ov+='<div class="mini">'+''.join(f'<div class="row" id="{i}r{j}"><b style="background:{COL[g]}">{g}</b>'+''.join('<i>?</i>' for _ in TI[g])+'</div>' for j,g in enumerate('SABCD'))+'</div>'
                    for j in range(5):js_.append(f'tl.fromTo("#{i}r{j}",{{x:-1100}},{{x:0,duration:.3,ease:"back.out(1.2)"}},{r+.5+j*.16:.3f});');sfx.append((a+.62+j*.16,'tok'))
                html.append(v.replace('<video','<video id="v'+i+'"'));clip(i,'',a,dd,ov)
                enter='cut'
                js_.append(f'tl.fromTo("#v{i}",{{xPercent:{0 if opt.get("cut") or si==0 else 100}}},{{xPercent:0,duration:.24,ease:"power3.out"}},{r:.3f});')
        elif k=='speech':
            html.append(f'<video id="v{i}" class="full" src="assets/speech.mp4" muted playsinline data-start="{r:.4f}" data-duration="7.65"></video>');clip(i,'',a+7.6,d-7.6+(.25 if not last else 0),'','background:#0d1226');enter='cut'
        elif k=='plane':
            html.append(f'<video id="v{i}" class="full" src="assets/plane.mp4" muted playsinline data-start="{r:.4f}" data-duration="{dd:.4f}"></video>');enter='cut'
            js_.append(f'tl.fromTo("#v{i}",{{xPercent:100}},{{xPercent:0,duration:.24,ease:"power3.out"}},{r:.3f});')
        elif k=='pic':
            sh=PIC[sc[2]];m=len(sh);cuts=[0]
            # 쉼표 뒤 낱말에서 화면을 바꾼다: 문장을 고르게 나눈 때에 가장 가까운 낱말
            for j in range(1,m):
                g=lead+(say)*j/m;cuts.append(min((lead+x[0] for x in W[lid][1:]),key=lambda z:abs(z-g)))
            cuts.append(dd);inner=''
            for j in range(m):inner+=f'<div class="lay" id="{i}l{j}"><div class="cam" id="{i}c{j}"><img src="{im(sc[2])}"/></div></div>'
            for j in range(m):
                cam(f'#{i}c{j}',1920,1080,sh[j],cuts[j],cuts[j+1]-cuts[j])
                if j:js_.append(f'tl.set("#{i}l{j}",{{opacity:0}},0);tl.set("#{i}l{j}",{{opacity:1}},{r+cuts[j]:.3f});')
            if 'tag' in opt:
                f1=fit(opt['tag'][0],150,1000);inner+=f'<div class="plate" id="{i}t"><div style="font-size:{f1}px">{opt["tag"][0]}</div><div class="to" style="font-size:{int(f1*.86)}px">{opt["tag"][1]}</div></div>'
                js_.append(f'tl.fromTo("#{i}t",{{x:-1200}},{{x:0,duration:.32,ease:"back.out(1.1)"}},{r+.55:.3f});');sfx.append((a+.7,'tok'))
            clip(i,'',a,dd,inner)
        elif k in('panel','list'):
            lay,bg=sc[2],sc[3];rgt=lay=='B';inner=''
            if not rgt:
                inner+=f'<div class="cam dim" id="{i}c"><img src="{im(bg)}"/></div><div class="shade"></div>';z=PIC.get(bg,[(.5,.45,1.05,.5,.45,1.15)])[0];cam(f'#{i}c',1920,1080,(z[0],z[1],1.05,z[0],z[1],1.17),0,dd)
            else:
                inner+=f'<div class="cp" id="{i}p"><div class="cam unsk" id="{i}c"><img src="{im(bg)}"/></div></div>';z=PIC[bg][-1] if bg not in('053','051') else PIC[bg][1];cam(f'#{i}c',1000,1160,(z[0],z[1],1.1,z[0],z[1],1.25),0,dd)
                js_.append(f'tl.fromTo("#{i}p",{{x:900}},{{x:0,duration:.34,ease:"power3.out"}},{r+.05:.3f});')
            wd=1690 if not rgt else 1090
            if k=='list':
                for j,(tx,ky) in enumerate(zip(sc[4],sc[5])):
                    inner+=f'<div class="li" id="{i}n{j}" style="top:{170+j*260}px;font-size:{fit(tx,150,wd-60)}px"><span class="mark" id="{i}m{j}"></span><em>{tx}</em></div>'
                    t=w(ky) if j else .25;js_.append(f'tl.fromTo("#{i}n{j}",{{opacity:0,x:-200}},{{opacity:1,x:0,duration:.24,ease:"back.out(1.4)"}},{r+t:.3f});tl.fromTo("#{i}m{j}",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power2.out"}},{r+t+.18:.3f});');sfx.append((a+t+.08,'tok'))
            else:
                st=sc[4];tm=[0 if not s[0] else w(s[0])-.08 for s in st]+[dd]
                for j,s in enumerate(st):
                    fs=fit(s[2],330 if not rgt else 250,wd);ts=fit(s[1],112 if not rgt else 100,wd);ex=fit(s[4],110,wd) if s[4] else 0
                    hh=ts*1.25+30+fs*1.15+(ex*1.35 if s[4] else 0);top=int((1080-hh)/2)
                    inner+=f'<div class="step {"dk" if not rgt else "pp"}" id="{i}s{j}" style="top:{top}px"><div class="tt" id="{i}t{j}" style="font-size:{ts}px">{esc(s[1])}</div><div class="nn" id="{i}n{j}" style="font-size:{fs}px"><span class="mark" id="{i}m{j}"></span><em>{esc(s[2])}</em></div>'+(f'<div class="ft" id="{i}f{j}" style="font-size:{ex}px">{esc(s[4])}</div>' if s[4] else '')+'</div>'
                    tn=max(tm[j]+.22,w(s[3]))
                    if j:js_.append(f'tl.set("#{i}s{j}",{{opacity:0}},0);tl.set("#{i}s{j}",{{opacity:1}},{r+tm[j]:.3f});')
                    if j<len(st)-1:js_.append(f'tl.set("#{i}s{j}",{{opacity:0}},{r+tm[j+1]:.3f});')
                    js_.append(f'tl.fromTo("#{i}t{j}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.22,ease:"power2.out"}},{r+tm[j]+.04:.3f});');slam(f'#{i}n{j}',tn);sfx.append((a+tn+.03,'thump'))
                    if rgt:js_.append(f'tl.fromTo("#{i}m{j}",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"power2.out"}},{r+tn+.08:.3f});')
                    if s[4]:js_.append(f'tl.fromTo("#{i}f{j}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.25,ease:"power2.out"}},{r+tn+.3:.3f});')
            clip(i,'navy' if not rgt else 'paper',a,dd,inner)
        elif k=='board':
            new=sc[2];done='DCBAS'[:'DCBAS'.index(new[0])] if new else ('DCBAS' if opt.get('all') else '');inner=''
            for j,g in enumerate('SABCD'):
                inner+=f'<div class="br" id="{i}r{j}" style="top:{150+j*185}px"><b style="background:{COL[g]}">{g}<u>{MEAN[g]}</u></b>'
                for ci,c in enumerate(TI[g]):
                    if g in done or g in new:
                        inner+=f'<span class="cd" id="{i}{g}{ci}" style="left:{290+ci*533}px">{TWO.get(c,c)}</span>'
                        if g in new:
                            t=.55+ci*.62;js_.append(f'tl.fromTo("#{i}{g}{ci}",{{y:-1200,rotation:{[-9,8,-6][ci]}}},{{y:0,rotation:0,duration:.34,ease:"back.out(1.1)"}},{r+t:.3f});');sfx.append((a+t+.2,'thump'))
                inner+='</div>'
            if not opt.get('cap'):inner+=f'<div class="hd"{" style=text-align:left" if opt.get("all") else ""}>옮기는 직원의 조건 순위</div>'
            if c1 is None:c1=a
            if opt.get('cap'):
                inner+=f'<div class="cap" id="{i}cap" style="font-size:150px">옮기는 직원의<br>조건 순위</div>';slam(f'#{i}cap',w('옮기는'));sfx.append((a+w('옮기는'),'thump'))
                for j in range(5):js_.append(f'tl.fromTo("#{i}r{j}",{{x:-2000}},{{x:0,duration:.34,ease:"power3.out"}},{r+.1+j*.1:.3f});')
            if opt.get('all'):
                js_.append(f'tl.to("#{i}w",{{scale:1.4,x:0,y:0,duration:.6,ease:"power3.inOut"}},{r+w("1등")-.1:.3f});')
            if new:
                g='SABCD'.index(new[0]);js_.append(f'tl.to("#{i}r{g}",{{backgroundColor:"rgba(255,212,46,.30)",duration:.2}},{r+w(W[lid][-1][2].strip()[:2])-.1:.3f});')
            clip(i,'navy',a,dd,f'<div id="{i}w" style="position:absolute;inset:0;transform-origin:0 0">{inner}</div>')
        elif k=='brief':
            g=sc[2];inner=''.join(f'<div class="bt" style="top:{40+j*204}px;background:{COL[x]};opacity:{1 if x==g else .22}">{x}</div>' for j,x in enumerate('SABCD'))+f'<div class="bm" style="color:{COL[g]}">{g}등급 · 직원 조건 {MEAN[g]}</div>'
            for ci,(c,ky) in enumerate(zip(TI[g],sc[3])):
                inner+=f'<div class="bc" id="{i}c{ci}" style="top:{220+ci*165}px">{c} <i>→ {GO[c]}</i></div>';t=max(.12,w(ky)-.05);js_.append(f'tl.fromTo("#{i}c{ci}",{{opacity:0,x:260}},{{opacity:1,x:0,duration:.26,ease:"back.out(1.3)"}},{r+t:.3f});');sfx.append((a+t+.06,'tok'))
            fs=fit(sc[4],150,1480);t=w('연봉');inner+=f'<div class="bn" id="{i}n" style="font-size:{fs}px">{sc[4]}</div>';slam(f'#{i}n',t,0);sfx.append((a+t+.03,'thump'))
            clip(i,'navy',a,dd,inner)
        elif k=='end':
            clip(i,'',a,dd,f'<div class="cam" id="{i}c"><img src="assets/윙크.jpg"/></div><img id="{i}b" src="assets/단추.png" style="position:absolute;left:110px;top:150px;width:900px"/>');cam(f'#{i}c',1920,1080,(.5,.5,1.0,.55,.45,1.06),0,dd)
            js_.append(f'tl.fromTo("#{i}b",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"}},{r+.7:.3f});');sfx.append((a+.8,'tok'))
        elif k=='s2':
            tp=w('평생')
            for x in('002','bg002','fg002'):used.add(x)
            clip(i,'paper',a,dd,f'<div id="world"><div class="p" style="left:30px;top:30px;width:900px;height:500px"><div class="cam" id="c1"><img src="assets/002.jpg"/></div></div><div class="p" style="left:30px;top:550px;width:900px;height:500px"><div class="cam" id="c2"><img src="assets/002.jpg"/></div></div><div class="p" style="left:950px;top:30px;width:940px;height:1020px"><div class="cam" id="c3b"><img src="assets/bg002.jpg"/></div><div class="cam" id="c3f"><img src="assets/fg002.png"/></div></div></div>');enter='cut'
            js_.append(f'''const see=(x,y,w,h)=>{{const k=Math.max(1920/w,1080/h);return{{x:960-(x+w/2)*k,y:540-(y+h/2)*k,scale:k}}}};
const P1=see(39,39,882,482),P2=see(39,559,882,482),P3=see(959,150,922,519);tl.set("#world",P1,0);tl.fromTo("#world",P1,{{...P2,duration:.34,ease:"power3.inOut",immediateRender:false}},{r+.95:.3f});tl.to("#world",{{...P3,duration:.36,ease:"power3.inOut"}},{r+tp-.18:.3f});tl.to("#world",{{x:0,y:0,scale:1,duration:.5,ease:"power3.inOut"}},{r+tp+1.0:.3f});''')
            cam('#c1',882,482,(.27,.5,1.7,.25,.5,1.85),0,dd);cam('#c2',882,482,(.565,.44,2.3,.565,.40,2.6),0,dd);cam('#c3b',922,1002,(.62,.30,1.25,.60,.30,1.28),0,dd);cam('#c3f',922,1002,(.605,.29,1.32,.597,.285,1.48),0,dd)
        elif k=='s3':
            for x in('003','bg003','fg003'):used.add(x)
            t12,t0,tz=w('12월'),w('회사가')-.05,w('간다는');enter='slide'
            clip(i,'',a,t0+.03,f'<div class="cam" id="c4"><img src="assets/003.jpg"/></div><div id="glow"></div><div class="st w" id="date" style="left:90px;top:70px;font-size:200px">12월 23일</div>')
            clip('s3b','',a+t0,tz-t0+.05,'<div id="shake" style="position:absolute;inset:0"><div class="cam" id="c5b"><img src="assets/bg003.jpg"/></div><svg id="lines" viewBox="0 0 1920 1120">LINES</svg><div class="cam" id="c5f"><img src="assets/fg003.png"/></div></div><div id="flash"></div>')
            te=w('나왔어요');clip('s3c','paper',a+tz,te-tz+.05,''.join(f'<div class="p sk" id="q{x+1}" style="left:{l}px;top:30px;width:{ww}px;height:1020px"><div class="cam unsk" id="d{x+1}"><img src="assets/003.jpg"/></div></div>' for x,(l,ww) in enumerate([(-70,700),(650,620),(1290,700)])))
            clip('s3d','',a+te,dd-te,'<div class="cam" id="c6"><img src="assets/003.jpg"/></div>')
            cam('#c4',1920,1080,(.84,.33,1.45,.93,.33,1.75),0,t0+.1,'power1.in');[js_.append(f'tl.set("#glow",{{opacity:{o}}},{r+.3*x:.3f});') for x,o in enumerate([.9,.45,1,.55,.95,.5,1])]
            js_.append(f'tl.set("#date",{{opacity:0}},0);tl.fromTo("#date",{{opacity:1,scale:2.1,rotation:-9}},{{opacity:1,scale:1,rotation:-3,duration:.2,ease:"power4.in",immediateRender:false}},{r+t12-.12:.3f});');sfx.append((a+t12+.06,'thump'))
            cam('#c5b',1920,1080,(.5,.34,1.5,.49,.34,1.6),t0,tz-t0+.05,'power2.out');cam('#c5f',1920,1080,(.475,.36,1.62,.465,.35,2.0),t0,tz-t0+.05,'power3.out')
            js_.append(f'tl.fromTo("#flash",{{opacity:.8}},{{opacity:0,duration:.16,ease:"none"}},{r+t0:.3f});[[-22,14],[18,-12],[-13,-8],[9,7],[-5,3],[0,0]].forEach((s,i)=>tl.set("#shake",{{x:s[0],y:s[1]}},{r+t0:.3f}+i*.066));for(let i=0;i<14;i++)tl.set("#lines",{{rotation:[0,2,-1.5][i%3],scale:[1,1.04,.98][i%3]}},{r+t0:.3f}+i*.1);');sfx.append((a+t0,'boom'))
            for x in(1,2,3):js_.append(f'tl.fromTo("#q{x}",{{y:{-1150 if x%2 else 1150}}},{{y:0,duration:.2,ease:"back.out(1.2)"}},{r+tz+(x-1)*.24:.3f});');sfx.append((a+tz+(x-1)*.24,'whoosh'))
            for x,(z,cw) in enumerate([((.20,.5,1.5,.20,.47,1.68),682),((.45,.42,1.6,.45,.39,1.8),602),((.70,.5,1.5,.70,.48,1.68),682)]):cam(f'#d{x+1}',cw,1002,z,tz,te-tz+.05)
            cam('#c6',1920,1080,(.45,.5,1.22,.5,.5,1.0),te,dd-te,'power2.out')
        if enter=='slide' and not opt.get('quiet'):js_.append(f'tl.fromTo("#{i}",{{xPercent:100}},{{xPercent:0,duration:.24,ease:"power3.out"}},{r:.3f});')
        elif opt.get('quiet'):js_.append(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.25,ease:"none"}},{r:.3f});')
        if si and k!='talk' and not opt.get('quiet') and not opt.get('cut') and k not in('speech','s2'):sfx.append((a+.08,'whoosh'))
        scenes.append(rec);js+=js_;T=q(T+d)
    if card in MEAN and c1:clip(f'chip{pi}','',c0,c1-c0,f'<div class="chip"><b style="background:{COL[card]}">{card}</b>직원 조건 {MEAN[card]}</div>')
    out.append((ps,T-ps,html,js,used))
CSS=open('full/style.css').read();import numpy as np
g=np.random.default_rng(1);Ls=''
for i in range(90):
    a=i/90*2*math.pi+g.uniform(-.03,.03);r=g.uniform(560,760);w_=g.uniform(.006,.02);p=lambda R,A:f'{960+R*1.25*math.cos(A):.0f},{560+R*.86*math.sin(A):.0f}';Ls+=f'<polygon points="{p(r,a)} {p(1700,a-w_)} {p(1700,a+w_)}"/>'
import cv2
os.makedirs('full/a',exist_ok=True)
def asset(n):
    f=f'full/a/{n}.jpg'
    if n.startswith('fg'):
        if not os.path.exists(f'full/a/{n}.png'):shutil.copy(f'hf/{n}.png',f'full/a/{n}.png')
        return f'{n}.png'
    if not os.path.exists(f):
        if n.startswith('bg'):shutil.copy(f'hf/demo/assets/{n}.jpg',f)
        else:cv2.imwrite(f,cv2.resize(cv2.imread(f'img/{n}.png'),(1672,941)),[1,93])
    return f'{n}.jpg'
for pi,(ps,du,html,js,used) in enumerate(out):
    D=f'full/p{pi}';os.makedirs(D+'/assets',exist_ok=True)
    def ln(src,n):
        t=f'{D}/assets/{n}'
        if os.path.lexists(t):os.remove(t)
        try:os.link(src,t)
        except OSError:shutil.copy(src,t)
    for n in used:b=asset(n);ln('full/a/'+b,b)
    ln('hf/node_modules/gsap/dist/gsap.min.js','gsap.min.js');ln('font/package/dist/web/static/woff2/Pretendard-Black.woff2','P.woff2')
    if pi==len(out)-1:
        cv2.imwrite('full/a/윙크.jpg',cv2.resize(cv2.imread('host/윙크.png'),(1672,941)),[1,93]);ln('full/a/윙크.jpg','윙크.jpg');ln('/home/user/1st/episodes/사이버캡_택시/화면/재료/구독좋아요_단추.png','단추.png')
    for s in scenes:
        if ps<=s['start']<ps+du-1e-6 and s.get('photo') and os.path.exists(f'full/v/h{s["id"]}.mp4'):ln(f'full/v/h{s["id"]}.mp4',f'h{s["id"]}.mp4')
    if pi==0:ln('out/인트로_유세발언_국제신문.mp4','speech.mp4')
    if any('plane.mp4' in h for h in html):ln('gem/plane.mp4','plane.mp4')
    shutil.copy('hf/demo/hyperframes.json',D+'/')
    open(D+'/index.html','w').write(f'''<!doctype html><html lang="ko"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{du:.4f}" data-width="1920" data-height="1080">
{chr(10).join(html).replace('LINES',Ls)}
</div><script>
window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
const at=(w,h,x,y,z)=>{{const k=Math.max(w/1672,h/941)*z,c=(v,m)=>Math.min(0,Math.max(m,v));return{{x:c(w/2-x*1672*k,w-1672*k),y:c(h/2-y*941*k,h-941*k),scale:k}}}};
const cam=(s,w,h,a,b,t,d,e)=>tl.fromTo(s,at(w,h,...a),{{...at(w,h,...b),duration:d,ease:e||"none"}},t);
{chr(10).join(js)}
window.__timelines["main"]=tl;</script></body></html>''')
json.dump(scenes,open('full/scenes.json','w'),ensure_ascii=False,indent=0);json.dump(sorted(sfx),open('full/sfx.json','w'))
json.dump([[a,b] for a,b,*_ in out],open('full/parts.json','w'));print('전체',T,[round(b,1) for a,b,*_ in out])
