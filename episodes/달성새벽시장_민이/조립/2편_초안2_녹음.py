"""2편 초안 2에 더한 민이 말 22줄: 녹음 → 쉬는 곳에서 잘라 1.1배 → r00.wav… (Gemini TTS, Laomedeia)"""
import json,urllib.request,base64,wave,sys,subprocess,numpy as np,os
from concurrent.futures import ThreadPoolExecutor
G=[["평일에는 서른 곳쯤, 일요일에는 이백 곳 안팎이 모이는 시장이거든요.","그럼 토요일은, 그 사이 어디쯤일까요?","이라 씨를 따라, 눈 온 새벽 시장을 같이 걸어 볼게요.","바삭하게 튀긴 열빙어도, 쟁반마다 수북하고요.","그런데 유난히, 사람이 몰린 집이 있었어요.","동글동글, 길쭉길쭉. 콩국에 곁들이는 도넛이었네요."],
["꼬치를 소스에 푹 담갔다가, 불을 한 번 더 입혀요.","하나 말고, 통에 담고, 또 하나 말고. 손이 쉬지를 않으세요.","아예 트럭째 나와서, 길가에서 바비큐를 굽는 집도 있고요.","메추리구이, 드셔 보셨어요? 만나기 쉽지 않은데, 여기 있었네요.","빵을 한가득 실은 수레도, 그냥 못 지나가죠.","추운 날이라, 해장국 간판이 유난히 반갑죠."],
["배를 채웠으면, 이제 장을 볼 차례예요.","배추에 나물까지, 그릇마다 소복하게 담겼어요.","자, 그럼 수요일과 나란히 놓고 볼까요?","수요일은 더 이른 시간이긴 했지만, 길이 이렇게 비어 있었어요.","토요일에는 천막이 길게 이어지고, 솥마다 사람들이 둘러서 있었죠.","서른 곳과 이백 곳 사이. 토요일은, 천천히 깨어나는 시장이었어요."],
["여기까지만 봐도, 수요일과는 꽤 다르죠? 그런데 아직 절반이에요.","비닐 천막 안에서는, 뜨끈한 국밥으로 몸을 녹이고요.","한쪽에는, 겨울옷을 줄줄이 걸어 둔 자리도 있었고요.","난로 하나 켜 놓고, 귤을 소복하게 쌓아 둔 자리도 보이네요."],
["그 옆에서는 배추전이 노릇노릇 익어 가고요.","바삭하게 튀긴 열빙어도, 쟁반마다 수북하고요.","숯불 대신 토치로, 염통꼬치에 불맛을 입히는 집도 있었어요."]]
json.dump(G,open('lines3.json','w'),ensure_ascii=False)
def go(i):
    b={"contents":[{"parts":[{"text":"따뜻하고 친근하게, 옆 사람에게 이야기를 들려주듯 읽어 주세요. 문장과 문장 사이는 1초쯤 또렷이 쉬어 주세요:\n\n"+"\n\n".join(G[i])}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Laomedeia"}}}}}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"x"})
    try:j=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:return print(i,e.code,e.read().decode()[:300])
    d=base64.b64decode(j['candidates'][0]['content']['parts'][0]['inlineData']['data'])
    if d[:4]==b'RIFF':open(f'm{i}.wav','wb').write(d)
    else:
        w=wave.open(f'm{i}.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes(d);w.close()
if not os.path.exists('m3.wav') or len(sys.argv)>1:
    with ThreadPoolExecutor(3) as e: list(e.map(go,[int(x) for x in sys.argv[1:]] or range(len(G))))
for i in range(len(G)):   # 소리가 있는 덩어리와 그 사이 쉼을 적는다
    w=wave.open(f'm{i}.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);h=sr//50;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));v=r>r.max()*.03;P=[];s=None
    for k in range(len(v)):
        if v[k]:
            if s is None: s=k
            e=k
        elif s is not None and k-e>10: P.append((s/50,(e+1)/50));s=None
    if s is not None:P.append((s/50,(e+1)/50))
    print(i,len(x)/sr,' '.join(f'{a:.2f}-{b:.2f}' for a,b in P))
