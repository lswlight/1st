import json,urllib.request,base64,wave,sys
T=["완성된 표예요. 그런데 일등 회사에서도, 떠나겠다는 사람이 이렇게 많아요.",
"그럼 열 곳을 한눈에 정리해 볼게요. 에스에 가까울수록, 옮기는 직원의 조건이 좋아요.",
"에스는 한국투자공사. 연봉은 일등, 수당도 제일 많은 쪽이에요. 전주로 가요.",
"에이는 예금보험공사와 한국은행. 연봉이 일억 원을 넘고, 서울까지 한 시간쯤이에요.",
"비는 코트라. 연봉은 높은데, 부산이라 서울이 멀어요.",
"씨는 공항공사, 지역난방공사, 마사회. 연봉이나 거리가 하나씩 아쉬워요.",
"디는 공영홈쇼핑, 문화관광연구원, 서민금융진흥원. 연봉은 평균 근처인데, 이사까지 해야 해요."]
json.dump(T,open('brief/t.json','w'),ensure_ascii=False)
for m in sys.argv[1:]:
    b={"contents":[{"parts":[{"text":"또렷하고 친근한 설명 말투로, 문장과 문장 사이를 또렷이 쉬면서 읽어 주세요:\n\n"+"\n\n".join(T)}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Laomedeia"}}}}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"x"})
    try:j=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:print(m,e.code,e.read().decode()[:700]);continue
    p=j['candidates'][0]['content']['parts'][0]['inlineData'];d=base64.b64decode(p['data']);print(m,p['mimeType'],len(d)/48000,j.get('usageMetadata'))
    if d[:4]==b'RIFF':open(f'brief/{m}.wav','wb').write(d);continue
    w=wave.open(f'brief/{m}.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes(d);w.close()
