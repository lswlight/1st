"""대본(한 줄에 한 문단)을 내 목소리로 읽어 줄마다 wav 로 저장한다."""
import argparse, os, shutil, time
from pathlib import Path

import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

HOME = Path(os.environ.get("MY_VOICE_HOME", Path.home() / ".my-voice"))
VOICE = Path(os.environ.get("MY_VOICE_DIR", Path(__file__).resolve().parent.parent / "voice"))

p = argparse.ArgumentParser()
p.add_argument("script")
p.add_argument("out")
p.add_argument("--takes", type=int, default=1, help="줄마다 녹음 횟수")
p.add_argument("--seed", type=int, default=1, help="첫 테이크 번호")
p.add_argument("--lines", type=int, nargs="*", help="이 줄 번호만 녹음 (1부터)")
a = p.parse_args()

ref, ref_text = VOICE / "ref.wav", VOICE / "ref.txt"
if not ref.exists() or not ref_text.exists():
    raise SystemExit(f"목소리 파일이 없음: {VOICE} 에 ref.wav 와 ref.txt 를 넣으세요")
lines = [s.strip() for s in Path(a.script).read_text(encoding="utf-8").splitlines() if s.strip()]
out = Path(a.out)
out.mkdir(parents=True, exist_ok=True)
if Path(a.script).resolve() != (out / "lines.txt").resolve():
    shutil.copy(a.script, out / "lines.txt")

torch.set_num_threads(os.cpu_count() or 4)
model = Qwen3TTSModel.from_pretrained(str(HOME / "model"), device_map="cpu", dtype=torch.float32)
prompt = model.create_voice_clone_prompt(ref_audio=str(ref), ref_text=ref_text.read_text(encoding="utf-8").strip())
for seed in range(a.seed, a.seed + a.takes):
    for i in a.lines or range(1, len(lines) + 1):
        torch.manual_seed(seed)
        t = time.time()
        w, sr = model.generate_voice_clone(text=lines[i - 1], language="Korean", voice_clone_prompt=prompt,
                                           max_new_tokens=max(150, len(lines[i - 1]) * 5))
        sf.write(out / f"{i:03d}_t{seed}.wav", w[0], sr)
        print(f"{i}번 줄 테이크{seed}: {len(w[0]) / sr:.1f}초 (작업 {time.time() - t:.0f}초)", flush=True)
