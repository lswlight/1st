import torch,soundfile as sf,time,sys
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained('m',device_map='cpu',dtype=torch.float32)
T='일억 넘게 주고 산 개인택시 면허, 이대로 휴지조각이 될까요?'
B='성인 여성, 20대 후반에서 30대 초반. 표준 한국어, 또렷한 발음. '
V=[B+'가늘고 맑고 가벼운 높은 목소리. 세련되고 매력적이며 여유 있는 유튜브 진행자. 살짝 미소 띤 말투, 숨결이 조금 섞임. 굵거나 낮은 울림이 없음.',
B+'부드럽고 촉촉한 높은 톤. 가까이에서 말하듯 숨결이 섞인 감미롭고 매혹적인 목소리. 느긋하고 자신 있는 말투. 끝을 살짝 올림.',
B+'밝고 투명한 높은 톤의 세련된 아나운서형 진행자. 얇고 깨끗한 음색, 도도하고 자신감 있는 말투, 궁금증을 일으키는 억양.',
'An elegant, alluring Korean woman around 30. Light, slender, silky high-pitched adult voice with airy head resonance, no chesty or deep tone. Relaxed, playful confidence, a subtle smile, natural conversational Korean.']
for i,v in enumerate(V,1):
    t=time.time();torch.manual_seed(10+i);w,sr=m.generate_voice_design(text=T,instruct=v,language='Korean');sf.write(f'v{i}.wav',w[0],sr);print(i,round(len(w[0])/sr,2),round(time.time()-t),flush=True)
