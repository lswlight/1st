"""2편 민이 녹음(Gemini TTS, Laomedeia). 대사_2편_토요일.txt의 민이·목소리 줄을 장마다 한 번에 읽힌다. python3 tts2.py → n0.wav…"""
import json,urllib.request,base64,wave,sys
from concurrent.futures import ThreadPoolExecutor
p='/home/user/1st/episodes/달성새벽시장_민이/대본/대사_2편_토요일.txt';G=[]
for l in open(p):
    if l.startswith('## '): G.append([])
    elif l.startswith(('민이|','목소리|')): G[-1].append(l.split('|')[1])
json.dump(G,open('lines.json','w'),ensure_ascii=False)
def go(i):
    b={"contents":[{"parts":[{"text":"따뜻하고 친근하게, 옆 사람에게 이야기를 들려주듯 읽어 주세요. 문장과 문장 사이는 1초쯤 또렷이 쉬어 주세요:\n\n"+"\n\n".join(G[i])}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Laomedeia"}}}}}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"x"})
    try:j=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:return print(i,e.code,e.read().decode()[:500])
    d=base64.b64decode(j['candidates'][0]['content']['parts'][0]['inlineData']['data'])
    if d[:4]==b'RIFF':open(f'n{i}.wav','wb').write(d)
    else:
        w=wave.open(f'n{i}.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes(d);w.close()
    print(i,len(G[i]),len(d)/48000,j.get('usageMetadata',{}).get('totalTokenCount'))
with ThreadPoolExecutor(3) as e: list(e.map(go,[int(x) for x in sys.argv[1:]] or range(len(G))))
