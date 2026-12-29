"""5톤 트럭 등장 화면 2D 견본을 코드(SVG)로 그린다. 크레딧 0. python3 make.py > truck.html"""
K='#22263a';O='#ff8a2b';OD='#d9661a'
def face(x,y,s,cap=O):
    # 가운데(x,y), 크기 s
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{K}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
<path d="M-95 150 Q-90 78 -30 72 L30 72 Q90 78 95 150Z" fill="#3f5a86"/><path d="M-30 72 L0 108 L30 72" fill="#f1f3f7"/>
<rect x="-20" y="48" width="40" height="34" fill="#e9b48c"/>
<circle cx="-66" cy="4" r="14" fill="#f3c39c"/><circle cx="66" cy="4" r="14" fill="#f3c39c"/>
<path d="M-64 -20 Q-66 64 0 70 Q66 64 64 -20Z" fill="#f8cda8"/>
<path d="M-66 -8 L-66 -30 L66 -30 L66 -8 Q52 -14 50 -28 L-50 -28 Q-52 -14 -66 -8Z" fill="#2c2a33"/>
<path d="M-70 -28 Q-68 -92 0 -92 Q68 -92 70 -28Z" fill="{cap}"/><path d="M-82 -26 Q0 -52 82 -26 Q60 -12 0 -16 Q-60 -12 -82 -26Z" fill="{OD}"/>
<path d="M-42 -1 L-18 3 M42 -1 L18 3" fill="none" stroke-width="7"/>
<ellipse cx="-28" cy="18" rx="6" ry="9" fill="{K}" stroke="none"/><ellipse cx="28" cy="18" rx="6" ry="9" fill="{K}" stroke="none"/>
<path d="M-38 34 q10 5 20 0 M18 34 q10 5 20 0" fill="none" stroke="#cf9471" stroke-width="4"/>
<path d="M-3 22 q-6 12 5 13" fill="none" stroke-width="4"/><path d="M-15 50 Q0 45 15 50" fill="none"/></g>'''
def wheel(x,y=842,r=62):
    sp=''.join(f'<circle cx="{x}" cy="{y-24}" r="5" fill="{K}" stroke="none" transform="rotate({a} {x} {y})"/>' for a in range(0,360,60))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#343847"/><circle cx="{x}" cy="{y}" r="37" fill="#cfd5e2"/><circle cx="{x}" cy="{y}" r="12" fill="#8c94a8"/>{sp}'
st=[('시작 비용',1,''),('버는 돈',5,'×2'),('몸 부담',1,''),('시간 자유',3,''),('망할 위험',1,'')]
bars=''
for i,(n,v,m) in enumerate(st):
    y=520+i*78;c='#5fd38a' if v>=4 else '#ffd24a' if v==3 else '#ff5d5d'
    bars+=f'<text x="112" y="{y+34}" font-size="38" fill="#fff">{n}</text>'
    bars+=''.join(f'<rect x="{306+j*62}" y="{y}" width="54" height="42" rx="8" fill="{c if j<v else "#3a4163"}" stroke="{K}" stroke-width="4"/>' for j in range(5))
    bars+=f'<text x="{630}" y="{y+34}" font-size="36" fill="#ffd24a">{m}</text>'
hills='<path d="M0 640 L180 520 L330 600 L560 450 L800 610 L1010 500 L1260 620 L1500 470 L1720 590 L1920 500 L1920 760 L0 760Z" fill="#5a4f86"/><path d="M0 690 Q300 590 620 670 T1240 660 T1920 640 L1920 830 L0 830Z" fill="#40406f"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" font-family="FONT" font-weight="800">
<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#2b2f63"/><stop offset=".55" stop-color="#b0658f"/><stop offset="1" stop-color="#ffb46b"/></linearGradient></defs>
<rect width="1920" height="1080" fill="url(#s)"/><circle cx="1120" cy="560" r="105" fill="#ffe2a0"/>{hills}
<rect y="740" width="1920" height="34" fill="#c5cbd9" stroke="{K}" stroke-width="5"/>{''.join(f'<rect x="{x}" y="770" width="16" height="44" fill="#8f97ab" stroke="{K}" stroke-width="4"/>' for x in range(30,1920,150))}
<rect y="812" width="1920" height="268" fill="#4a4f63"/><path d="M0 826H1920" stroke="#eef1f7" stroke-width="9"/>
<path d="M0 985H1920M0 1005H1920" stroke="#ffc933" stroke-width="10"/>
<ellipse cx="1310" cy="900" rx="590" ry="26" fill="#2f3346"/>
<g stroke="{K}" stroke-width="8" stroke-linejoin="round">
<rect x="850" y="765" width="1010" height="46" fill="#5b6177"/>
<rect x="1075" y="330" width="790" height="440" rx="12" fill="#f4f6fb"/><rect x="1075" y="330" width="790" height="50" rx="12" fill="#d5dbe8"/><rect x="1075" y="640" width="790" height="64" fill="{O}"/>
<path d="M1075 535H1865" stroke-width="6"/>{''.join(f'<rect x="{x}" y="520" width="26" height="34" rx="4" fill="#9aa3b8" stroke-width="5"/>' for x in (1160,1330,1500,1670,1800))}
<rect x="1320" y="775" width="250" height="62" rx="8" fill="#8c94a8"/>
<path d="M1055 800 L1055 420 Q1055 392 1027 392 L905 392 Q872 392 862 424 L826 590 Q820 610 820 640 L820 800Z" fill="{O}"/>
<path d="M905 392 Q960 318 1060 330 L1055 420Z" fill="{OD}"/>
<path d="M1010 440 L915 440 Q900 440 895 456 L866 590 L1010 590Z" fill="#bfe6f5"/>
<clipPath id="w"><path d="M1006 444 L917 444 Q903 444 899 458 L871 586 L1006 586Z"/></clipPath>
<path d="M1010 440 V785 M866 590 V690" stroke-width="6"/><rect x="960" y="630" width="38" height="14" rx="6" fill="{K}"/>
<rect x="812" y="690" width="58" height="42" rx="10" fill="#fff3b8"/><rect x="800" y="752" width="270" height="56" rx="10" fill="#e7ebf4"/>
<path d="M858 470 L826 462 L820 548 L846 556Z" fill="#343847"/></g>
<g clip-path="url(#w)">{face(955,536,.62)}<path d="M888 560 L906 600" stroke="{K}" stroke-width="11" stroke-linecap="round"/></g>
<path d="M812 700 L560 660 L560 800 L812 726Z" fill="#fff3b8" opacity=".35"/>
<g stroke="{K}" stroke-width="8">{wheel(935)}{wheel(1610)}{wheel(1750)}</g>
<rect x="70" y="80" width="640" height="850" rx="34" fill="#20264a" stroke="{O}" stroke-width="10"/>
<clipPath id="c"><rect x="110" y="190" width="250" height="250" rx="22"/></clipPath><rect x="110" y="190" width="250" height="250" rx="22" fill="#ffcf9d"/><g clip-path="url(#c)">{face(235,318,1.05)}</g><rect x="110" y="190" width="250" height="250" rx="22" fill="none" stroke="{O}" stroke-width="7"/>
<text x="112" y="156" font-size="62" fill="#fff">5톤 트럭</text>
<text x="392" y="240" font-size="40" fill="#ffd24a">대형 몬스터</text><text x="392" y="302" font-size="34" fill="#cdd4ee">김도현 · 44세</text><text x="392" y="370" font-size="34" fill="#cdd4ee">시작 비용</text><text x="392" y="422" font-size="42" fill="#fff">1억 1,500만 원</text>
{bars}
<text x="1880" y="1052" font-size="26" fill="#cdd4ee" text-anchor="end">가상의 인물 · 숫자는 가정</text></svg>'''
print('<!doctype html><meta charset="utf-8"><style>body{margin:0}</style>'+svg.replace('FONT',"'Noto Sans KR','Noto Sans CJK KR','NanumGothic',sans-serif"))
