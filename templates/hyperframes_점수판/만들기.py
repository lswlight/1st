"""점수판과 티어표 화면(10초, 1920x1080, 소리 없음)을 HyperFrames 로 만든다. 크레딧 0.

  python3 만들기.py 예시_법인택시.json 결과.mp4 [작업폴더]

처음 한 번은 npm 으로 HyperFrames 와 글꼴을 받는다. Node 22.19 이상, FFmpeg, 크롬, Pillow 가 필요하다.
"""
import json, os, re, shutil, subprocess, sys
from html import escape
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

HERE, ROOT = Path(__file__).resolve().parent, Path(__file__).resolve().parents[2]
VER = "0.10.84"
GRADES = [("S", "#ff5a5f"), ("A", "#ff9f43"), ("B", "#ffd23f"), ("C", "#6ccf7a"), ("D", "#5aa9e6")]
cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path(sys.argv[2]).resolve()
work = Path(sys.argv[3] if len(sys.argv) > 3 else Path.home() / ".cache" / "hyperframes_점수판").resolve()
tool, proj = work / "tool", work / "proj"
env = {**os.environ, "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}

if not (tool / "node_modules" / "hyperframes").exists():
    tool.mkdir(parents=True, exist_ok=True)
    (tool / "package.json").write_text('{"private":true}')
    subprocess.run(["npm", "i", "--silent", f"hyperframes@{VER}", "gsap@3", "@fontsource/black-han-sans@5",
                    "@fontsource/do-hyeon@5"], cwd=tool, check=True)
shutil.rmtree(proj, ignore_errors=True)
a = proj / "a"
a.mkdir(parents=True)
shutil.copy(tool / "node_modules/gsap/dist/gsap.min.js", a)
css = ""
for name in ("black-han-sans", "do-hyeon"):
    d = tool / "node_modules/@fontsource" / name
    s = (d / "400.css").read_text()
    for f in set(re.findall(r"\./files/([\w.-]+\.woff2)", s)):
        shutil.copy(d / "files" / f, a)
    css += re.sub(r",\s*url\([^)]*\.woff\) format\('woff'\)", "", s).replace("./files/", "").replace("swap", "block")
(a / "fonts.css").write_text(css)


def face(src, name):
    im = Image.open(ROOT / src).convert("RGB")
    w, h = im.size
    k = min(w / 9, h / 11)
    x = (w - 9 * k) / 2
    im.crop((int(x), 0, int(x + 9 * k), int(11 * k))).resize((900, 1100), Image.LANCZOS).save(a / name, quality=93)


def back(src, name, size, blur, light):
    im = Image.open(ROOT / src).convert("RGB").resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    ImageEnhance.Brightness(im).enhance(light).save(a / name, quality=92)


face(cfg["그림"], "seo.jpg")
back(cfg["배경"], "bg1.jpg", (2200, 1238), 5, 1)
back(cfg["등급표_배경"], "bg2.jpg", (2400, 1350), 9, .5)

stats = cfg["점수"]
assert len(stats) == 5 and all(0 <= x["점"] <= 5 for x in stats), "점수는 다섯 줄, 0~5점"
tot = [0]
for x in stats:
    tot.append(tot[-1] + x["점"] * x.get("배수", 1))
names = [g for g, _ in GRADES]
n = names.index(cfg["등급"])
rows = "".join(f'<div class="row" id="r{g}" style="top:{70 + i * 190}px"><b style="background:{c}">{g}</b><i></i></div>'
               for i, (g, c) in enumerate(GRADES))
for j, x in enumerate(cfg.get("이미_놓인_카드", [])):
    assert x["등급"] != cfg["등급"], "같은 등급 칸에 카드가 이미 있음"
    face(x["그림"], f"p{j}.jpg")
    rows += (f'<div class="mini" style="left:210px;top:{78 + names.index(x["등급"]) * 190}px"><img src="a/p{j}.jpg">'
             f'<span>{escape(x["이름"])}<small>{x["합계"]}점</small></span></div>')
line = "".join(
    f'<div class="st" id="s{i}" style="top:{215 + i * 118}px"><span class="n">{escape(x["이름"])}<small>{escape(x.get("설명", ""))}</small></span>'
    + "".join(f'<u class="p{" on" if k < x["점"] else ""}" style="left:{400 + k * 88}px"><em></em></u>' for k in range(5))
    + f'<span class="v">{x["점"]}</span></div>' for i, x in enumerate(stats))
val = {"이름": escape(cfg["이름"]), "인물": escape(cfg.get("인물", "")), "결과글": escape(cfg["결과글"]), "등급": cfg["등급"],
       "합계": tot[-1], "점수": json.dumps([x["점"] for x in stats]), "점수줄": line, "등급표": rows,
       "합계들": "".join(f'<span class="t" id="t{i}">{v}</span>' for i, v in enumerate(tot)),
       "칸위치": 78 + n * 190, "글위치": 82 + n * 190, "카드내림": 70 + n * 190 + 88 - 540}
page = re.sub(r"\{\{(\S+?)\}\}", lambda m: str(val[m[1]]), (HERE / "틀.html").read_text(encoding="utf-8"))
(proj / "index.html").write_text(page, encoding="utf-8")
print(f'{cfg["이름"]}: 합계 {tot[-1]}점, {cfg["등급"]}등급')
subprocess.run(["npx", "--no-install", "hyperframes", "render", str(proj), "-o", str(out), "-w", "4", "-q", "looks"],
               cwd=tool, env=env, check=True, stdout=subprocess.DEVNULL)
print("완성:", out)
