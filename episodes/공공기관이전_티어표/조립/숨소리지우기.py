"""말 사이 쉬는 곳의 숨소리만 지운다. 말소리의 높이·속도·크기는 건드리지 않는다.
사용: python3 숨소리지우기.py <녹음 폴더> <나올 폴더>
0.24초 넘게 -34dB 아래인 곳을 쉬는 곳으로 보고, 앞뒤 0.06초를 남겨 부드럽게 줄인다. ㅅ·ㅎ처럼 날카로운 첫소리는 남긴다."""
import glob, os, sys, wave
import numpy as np
H = 240  # 10ms, 24kHz
def clean(x):
    n = len(x)//H; F = x[:n*H].reshape(n, H); d = 20*np.log10(np.sqrt((F**2).mean(1))+1e-7)
    S = abs(np.fft.rfft(F*np.hanning(H), axis=1))**2+1e-14; c = (S*np.fft.rfftfreq(H, 1/24000)).sum(1)/S.sum(1)
    g = np.ones(len(x)); cnt = 0; i = 0
    while i < n:
        j = i
        while j < n and d[j] < -34: j += 1
        if j-i >= 24:
            a, b = i+6, (j-6 if j < n else n)
            while b > a and d[b-1] > -55 and c[b-1] > 3500: b -= 1   # 날카로운 첫소리는 남긴다
            if b-a >= 8:
                cnt += (d[a:b] > -52).sum() >= 5; g[a*H:b*H if j < n else len(x)] = 0
        i = max(j, i+1)
    k = np.hanning(2*480+1); k /= k.sum()   # 0.02초씩 부드럽게
    return x*np.minimum(1, np.convolve(g, k, 'same')), cnt
if __name__ == '__main__':
    os.makedirs(sys.argv[2], exist_ok=True)
    for p in sorted(glob.glob(sys.argv[1]+'/*.wav')):
        w = wave.open(p); assert w.getframerate() == 24000 and w.getnchannels() == 1
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16)/32768; y, k = clean(x)
        o = wave.open(os.path.join(sys.argv[2], os.path.basename(p)), 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(24000)
        o.writeframes((np.clip(y, -1, 1)*32767).astype(np.int16).tobytes()); o.close(); print(os.path.basename(p), '숨소리 지운 곳', k)
