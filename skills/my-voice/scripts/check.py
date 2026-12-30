"""테이크를 받아써 대본과 가장 가까운 것을 고르고 narration.wav 로 합친다."""
import difflib, re, subprocess, sys, wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

SR, GAP = 48000, 0.3
out = Path(sys.argv[1])
lines = [s.strip() for s in (out / "lines.txt").read_text(encoding="utf-8").splitlines() if s.strip()]
clean = lambda s: re.sub(r"[^0-9a-z가-힣]", "", s.lower())


def pcm(path, rate):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(rate), "-ac", "1", "-f", "s16le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768


model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
parts = []
for i, line in enumerate(lines, 1):
    takes = []
    for f in sorted(out.glob(f"{i:03d}_t*.wav")):
        seg, _ = model.transcribe(pcm(f, 16000), language="ko", condition_on_previous_text=False)
        text = " ".join(s.text.strip() for s in seg)
        takes.append((difflib.SequenceMatcher(None, clean(line), clean(text)).ratio(), f, text))
    if not takes:
        sys.exit(f"{i}번 줄 녹음이 없음")
    score, f, text = max(takes, key=lambda x: x[0])
    print(f"{'확인' if score < 0.95 else '좋음'} {i}번 [{f.name}] {score:.2f}\n  대본: {line}\n  들림: {text}", flush=True)
    w = pcm(f, SR)
    k = np.flatnonzero(np.abs(w) > 0.01)
    w = w[max(0, k[0] - SR // 20):k[-1] + SR // 8].copy()
    n = SR // 50
    w[:n] *= np.linspace(0, 1, n)
    w[-n:] *= np.linspace(1, 0, n)
    parts += [w, np.zeros(int(GAP * SR), np.float32)]
x = np.concatenate(parts[:-1])
with wave.open(str(out / "narration.wav"), "wb") as h:
    h.setnchannels(1), h.setsampwidth(2), h.setframerate(SR)
    h.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
print(f"합침: {out / 'narration.wav'} ({len(x) / SR:.1f}초)")
