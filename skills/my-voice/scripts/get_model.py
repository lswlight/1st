"""ModelScope(Qwen 공식 배포처)에서 모델을 받고 sha256 으로 확인한다. 표준 라이브러리와 curl 만 쓴다."""
import hashlib, json, os, subprocess, sys

REPO = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
BASE = "https://www.modelscope.cn"


def sha(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main(out):
    listing = subprocess.run(
        ["curl", "-sSL", "--fail", "-m", "60", f"{BASE}/api/v1/models/{REPO}/repo/files?Recursive=true"],
        capture_output=True, text=True, check=True).stdout
    for f in json.loads(listing)["Data"]["Files"]:
        name = f["Path"]
        if f["Type"] != "blob" or name.startswith("."):
            continue
        if name.startswith("/") or ".." in name.split("/"):
            sys.exit(f"이상한 파일 경로: {name}")
        path = os.path.join(out, name)
        if os.path.exists(path) and os.path.getsize(path) == f["Size"] and sha(path) == f["Sha256"]:
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        subprocess.run(["curl", "-sSL", "--fail", "--retry", "3", "-o", path,
                        f"{BASE}/models/{REPO}/resolve/master/{name}"], check=True)
        if sha(path) != f["Sha256"]:
            sys.exit(f"파일이 원본과 다름: {name}")
        print("받음", name, flush=True)


main(sys.argv[1])
