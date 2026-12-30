"""직업별 영상을 모두 만들어 한 편으로 이어 붙임. 소리 없음, 크레딧 0.
사용: PRETENDARD=<글꼴 폴더> python3 전체.py <작업 폴더> <나올 파일.mp4> [다시 만들 부분 이름 ...]
이름을 주면 그 부분만 다시 만들고 나머지는 작업 폴더에 있는 것을 씀."""
import os, subprocess, sys
PARTS = ['오프닝', '쿠팡', '트럭', '법인택시', '배달', '개인택시', '마무리']
if __name__ == '__main__':
    d, o, only = sys.argv[1], sys.argv[2], sys.argv[3:]; here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(d, exist_ok=True)
    for i, p in enumerate(PARTS):
        f = f'{d}/{i}.mp4'
        if not os.path.exists(f) or p in only: subprocess.run([sys.executable, f'{here}/{p}.py', f], check=True)
    open(f'{d}/list.txt', 'w').write(''.join(f"file '{i}.mp4'\n" for i in range(len(PARTS))))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/list.txt', '-c', 'copy', '-movflags', '+faststart', o], check=True)
