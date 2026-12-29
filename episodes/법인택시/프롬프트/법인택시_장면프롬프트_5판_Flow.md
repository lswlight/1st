# 법인택시 편 장면 프롬프트 5판 — Google Flow용 (2026-12-29)

대본 1판 63문장에 맞췄다. 기준 그림 22장, 장면 50컷, 직접 만드는 숫자 화면 13개. 2판에서 컷 사이 연속성을 고쳤다(아래 "3판에서 고친 것"). **Lee가 "진행"이라고 하기 전에는 만들지 않는다.**

## Flow에서 만드는 순서
1. **기준 그림 22장**: 새 프로젝트 하나를 만들고 끝까지 그 안에서만 작업한다. 그림 모델은 Nano Banana, 가로 16:9. 쏘나타 실내(C3)와 외부(C8)는 실제 차와 비교해 Lee가 확정한 뒤 다음으로 간다.
2. **시험 2컷(4번, 28번)**: 기준 컷 1번과 26번의 시작 그림을 먼저 그리고, 4번과 28번을 아래 3·4 방법으로 만들어 얼굴, 목소리, 쏘나타 실내, 왼쪽 핸들이 두 컷에서 같은지 본다.
3. **시작 그림**: 컷마다 "붙일 그림"에 적힌 기준 그림을 모두 붙이고 「시작 그림」 프롬프트를 넣는다. "앞 컷 01.png"이 적혀 있으면 그 그림을 먼저 만들어 확정한 뒤 함께 붙인다.
4. **영상**: Frames(첫 화면) 방식으로 3번 그림을 첫 화면에 넣고 「영상」 프롬프트를 넣는다. 마지막 화면은 비운다. 모델은 Veo 3.1 Lite, 길이는 컷마다 적힌 초.
5. 말하는 컷의 목소리가 2번 시험에서 서로 다르면, Ingredients 방식으로 바꿔 서진 캐릭터에 목소리 하나를 지정하고 3번 그림을 함께 붙인다. 이 방식은 고를 수 있는 길이가 다를 수 있다. 요금제에 목소리 지정이 없으면 멈추고 Lee에게 알린다.
6. 파일 이름은 기준 그림 `C1a.png`, 시작 그림 `01.png`, 영상 `01.mp4`처럼 컷 번호로 적어 드라이브에 올린다.

## 받은 그림마다 볼 것
- 핸들과 운전자가 차의 왼쪽인가, 쏘나타 실내·외부가 C3·C8과 같은가
- 서진 얼굴·머리·옷이 붙인 서진 그림과 같은가, 손가락은 다섯 개인가
- 계절과 시간대가 맞는가, 읽히는 이상한 글자가 없는가
- 하나라도 틀리면 영상으로 만들지 않고 그림부터 다시 그린다

## 고정한 것
- 차: 현대 쏘나타(디 엣지 모양). 실내는 C3, 외부는 C8 한 가지. 핸들은 항상 왼쪽. 현대 로고 사용, 다른 회사 로고는 넣지 않는다.
- 서진: 윤기 있고 살짝 물결치는 붉은 갈색 긴 머리, 밝은 미소. **옷은 같은 날이면 똑같이, 날이나 계절이 바뀌면 그에 맞게 바꾼다**(Lee 2026-12-29). 배정은 "날마다 입는 옷" 표.
- 말하는 컷은 모두 차를 세운 상태. 달리는 컷은 앞을 본다.
- 영상에는 자막을 넣지 않는다. 1번의 큰 글자와 숫자 화면은 편집에서 얹는다. 사건 영상의 서진 목소리도 편집에서 넣는다.

## 3판에서 고친 것 (연속성)
- 2장이 1월과 3월을 오가며 옷이 패딩과 니트로 번갈아 바뀌었다 → 19·21·25·26·27·28번을 1월로 맞춰 2장 전체가 1월.
- 30번 대사는 3월인데 그림은 4월 벚꽃이었다 → 3월 개나리 길.
- 같은 장소에서 이어지는 컷을 묶고, 장소 문장을 똑같이 넣고, 기준 컷 그림을 함께 붙이게 했다.
- 서진이 운전석에 앉은 컷은 모두 안전띠를 맨다.
- 같은 장면으로 이어지는 17곳은 앞 영상의 마지막 1초 동작을 다음 컷 시작에 맞췄다. 나머지 32곳은 달·시간대·장소가 바뀌는 전환이라 동작을 잇지 않고, 앞 영상이 차분히 멈추며 끝나게 했다.
- 47번에서 서진이 기대선 택시를 48번에서 맞교대 기사가 몰고 오는 모순(둘은 차 한 대) → 47번은 빈 주차 자리에서 기다리는 모습.
- 26번에 27번의 양복 손님이 먼저 나온다. 59번은 60번과 같은 아침으로 맞췄다.

## 4판에서 고친 것 (옷)
- 이야기를 13개의 날로 나누고 날마다 옷을 정했다. 1월에는 같은 남색 패딩에 안에 입는 니트만 바뀌고, 12월에는 검은 롱패딩이다.
- 인물 기준 그림을 옷마다 한 장으로 나눴다(서진 12장, 맞교대 기사 4장). 한 장에 옷이 여러 벌 있으면 다른 옷이 섞여 나올 수 있다.
- 이어지는 컷은 앞 컷 그림과 같은 옷이라고 못 박고, 영상 도중에도 옷이 바뀌지 않게 했다. 26·27번 양복 손님도 같은 옷이다.
- 같은 날 옷이 다르거나, 날이 바뀌었는데 바로 앞과 같은 옷이면 프롬프트가 만들어지지 않게 자동 점검을 넣었다.

## 5판에서 고친 것 (서진 느낌, Lee가 준 그림 참고)
- 머리는 살짝 물결치는 윤기 있는 붉은 갈색, 생기 있는 화장과 밝은 미소.
- 헐렁한 옷 대신 몸에 맞는 단정한 티셔츠와 셔츠, 골지 니트.
- 말하는 컷은 얼굴에 부드러운 빛, 배경은 흐리게(밤에는 도시 불빛), 얼굴과 어깨 위주.

## 이어지는 컷 묶음 13개

| 장소·때 | 기준 컷 | 이어지는 컷 |
|---|---|---|
| 8월 밤 도심(오프닝) | 1 | 3 4 6 |
| 한강 길가 | 7 | 56 57 |
| 1월 첫 출근 아침 차고지 | 2 | 10 |
| 1월 저녁 교대 | 12 | 16 25 |
| 1월 낮 길가 | 19 | 21 |
| 1월 낮 사무실 | 15 | 23 |
| 1월 밤 근무 | 26 | 27 28 |
| 5월 학교 앞 | 34 | 35 |
| 8월 새벽 인천 손님 | 39 | 40 |
| 8월 아침 교대 | 41 | 42 |
| 8월 저녁 차고지 | 47 | 48 |
| 10월 밤 주택가 | 51 | 52 |
| 12월 저녁 교대 | 61 | 62 63 |

## 날마다 입는 옷

| 이야기 속 날 | 컷 | 서진 | 맞교대 기사 |
|---|---|---|---|
| 1월 자격증 받은 날 | 9 | C1a 남색 패딩 + 크림색 목폴라 |  |
| 1월 첫 출근날(낮) | 2, 8, 14, 15, 19, 21, 23 | C1b 남색 패딩 + 회색 니트 |  |
| 1월 밤 근무날 | 12, 16, 25, 27, 28 | C1c 남색 패딩 + 진녹색 니트 | C2a 갈색 패딩 |
| 4월 근무날 | 32 | C1d 연베이지 가디건 + 흰 티 |  |
| 5월 휴대폰 돌려준 날 | 35 | C1e 하늘색 긴팔 셔츠 |  |
| 7월 말 사무실 | 38 | C1f 남색 반팔 티 |  |
| 8월 인천 손님 태운 날 | 39, 41, 42 | C1g 흰 반팔 셔츠 | C2b 하늘색 반팔 셔츠 |
| 8월 마지막 사흘(오프닝과 같은 때) | 1, 4, 6, 7, 43 | C1h 연회색 반팔 티 |  |
| 8월분 월급날 | 45, 46 | C1i 연두색 반팔 티 |  |
| 월급날 며칠 뒤 | 47, 48 | C1f 남색 반팔 티 | C2c 회색 반팔 카라티 |
| 10월 밤 근무날 | 51, 52 | C1j 베이지 점퍼 + 갈색 니트 |  |
| 12월 한강 새벽 | 56, 57 | C1k 검은 롱패딩 + 자주색 니트 |  |
| 12월 마지막 장면 날 | 60, 61, 62, 63 | C1l 검은 롱패딩 + 회색 니트 | C2d 카키색 패딩 |

## 앞 컷 끝 → 다음 컷 시작 49곳

| 컷 | 구분 | 어떻게 |
|---|---|---|
| 1→2 | 바뀜 | 달이 바뀜 |
| 2→3 | 바뀜 | 달이 바뀜 |
| 3→4 | 이어짐 | 택시가 길가에 섬 → 세운 택시 안에서 말함 |
| 4→6 | 이어짐 | 다시 앞을 봄 → 신호 대기 |
| 6→7 | 바뀜 | 시간대가 바뀜 |
| 7→8 | 바뀜 | 달이 바뀜 · 장 카드 |
| 8→9 | 바뀜 | 시간대가 바뀜 |
| 9→10 | 바뀜 | 장소가 바뀜 |
| 10→11 | 바뀜 | 시간대가 바뀜 |
| 11→12 | 바뀜 | 시간대가 바뀜 |
| 12→14 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 13 |
| 14→15 | 이어짐 | 사무실 쪽으로 돌아섬 → 사무실 안 |
| 15→16 | 바뀜 | 시간대가 바뀜 · 장 카드 |
| 16→19 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 17, 18 |
| 19→21 | 이어짐 | 열린 창 쪽을 봄 → 창 밖에서 본 얼굴 |
| 21→23 | 바뀜 | 장소가 바뀜 · 사이에 숫자 화면 22 |
| 23→25 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 24 |
| 25→26 | 이어짐 | 출발 자세 → 밤거리로 나감 |
| 26→27 | 이어짐 | 양복 손님 앞에 섬 → 그 손님이 뒷자리에 있음 |
| 27→28 | 이어짐 | 손님이 조용해짐 → 내린 뒤 빈 뒷자리 |
| 28→29 | 바뀜 | 달이 바뀜 · 장 카드 |
| 29→30 | 바뀜 | 달이 바뀜 |
| 30→32 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 31 |
| 32→33 | 바뀜 | 달이 바뀜 |
| 33→34 | 이어짐 | 주인 없는 휴대폰 → 되돌아가는 택시 |
| 34→35 | 이어짐 | 교문 앞에 섬 → 교문 앞에서 돌려줌 |
| 35→36 | 바뀜 | 달이 바뀜 |
| 36→38 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 37 |
| 38→39 | 바뀜 | 달이 바뀜 |
| 39→40 | 바뀜 | 시간대가 바뀜 |
| 40→41 | 이어짐 | 서울로 들어감 → 차고지 도착 |
| 41→42 | 이어짐 | 열쇠를 내민 채 끝 → 기사가 그 열쇠를 받음 |
| 42→43 | 바뀜 | 시간대가 바뀜 |
| 43→45 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 44 |
| 45→46 | 바뀜 | 시간대가 바뀜 |
| 46→47 | 바뀜 | 장소가 바뀜 |
| 47→48 | 이어짐 | 불빛에 고개를 돌림 → 기사가 차를 대고 내려 있음 |
| 48→49 | 바뀜 | 달이 바뀜 |
| 49→50 | 바뀜 | 달이 바뀜 · 장 카드 |
| 50→51 | 바뀜 | 시간대가 바뀜 |
| 51→52 | 이어짐 | 손님이 떠남 → 빈 뒷자리, 서진 혼자 |
| 52→53 | 바뀜 | 달이 바뀜 |
| 53→56 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 54, 55 |
| 56→57 | 이어짐 | 내리려 함 → 차 옆에 서 있음 |
| 57→59 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 58 |
| 59→60 | 이어짐 | 차가 자리에 섬 → 세운 차 안 |
| 60→61 | 바뀜 | 시간대가 바뀜 |
| 61→62 | 이어짐 | 운전석에 앉음 → 운전석에서 말함 |
| 62→63 | 이어짐 | 미소 → 같은 표정으로 마지막 인사 |

## 기준 그림 22장

### C1a 서진 — 남색 패딩 + 크림색 목폴라 (이 사람 그림 중 가장 먼저 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a hip-length dark navy padded coat with a plain collar worn open over a cream fine-ribbed turtleneck knit in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1b 서진 — 남색 패딩 + 회색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1c 서진 — 남색 패딩 + 진녹색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1d 서진 — 연베이지 가디건 + 흰 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a light beige button-up cardigan worn open over a plain white T-shirt, straight blue jeans, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1e 서진 — 하늘색 긴팔 셔츠 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves down, straight blue jeans, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1f 서진 — 남색 반팔 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1g 서진 — 흰 반팔 셔츠 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1h 서진 — 연회색 반팔 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1i 서진 — 연두색 반팔 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted plain pale-green short-sleeve cotton T-shirt, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1j 서진 — 베이지 점퍼 + 갈색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1k 서진 — 검은 롱패딩 + 자주색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a knee-length black padded coat worn open over a burgundy fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1l 서진 — 검은 롱패딩 + 회색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C2a 맞교대 기사 — 갈색 패딩 (이 사람 그림 중 가장 먼저 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. The person wears exactly the same single outfit in every view: a hip-length dark brown padded coat zipped up, dark gray trousers, black shoes. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C2b 맞교대 기사 — 하늘색 반팔 셔츠 (C2a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. The person wears exactly the same single outfit in every view: a plain light-blue short-sleeve collared shirt, dark gray trousers, black shoes. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C2c 맞교대 기사 — 회색 반팔 카라티 (C2a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. The person wears exactly the same single outfit in every view: a plain gray short-sleeve polo shirt, dark gray trousers, black shoes. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C2d 맞교대 기사 — 카키색 패딩 (C2a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. The person wears exactly the same single outfit in every view: a hip-length khaki padded coat zipped up, dark gray trousers, black shoes. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C3 쏘나타 택시 실내(고정)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. CAR INTERIOR: the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. Sheet with three clean views of exactly the same interior, nobody inside: from the front passenger seat looking left at the driver's seat, from the middle of the rear seat looking forward, and from between the front seats looking at the rear seat. Clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C8 쏘나타 택시 외부(고정)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. CAR EXTERIOR: the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. Sheet with four clean views of exactly the same car, nobody inside: front left three-quarter, rear right three-quarter, driver's left side, straight front. Clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C4 차고지
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. LOT LAYOUT: an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Two clean views, nobody there: one in clear daylight, one in the evening with floodlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C5 회사 사무실
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. OFFICE LAYOUT: a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. One wide view, nobody there, daylight. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C6 학생
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Character sheet on a plain light gray background: front and side views plus one face close-up of a Korean high school boy, short black hair, plain navy school uniform with no badge. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C7 서진의 원룸
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. ROOM LAYOUT: a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right. One wide view in the evening, nobody there, one lamp on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

## 장면 50컷 (시험할 4번·28번과 그 기준 컷 1번·26번이 맨 앞)

### 1번 · 말 · 6초 · August night

- 대사: 법인택시 1년 매출 6,000만 원, 그럼 사납금은 얼마일까요?
- 화면: 밤, 길가에 세운 택시 운전석. 화면 큰 글자 「매출 6,000만 원 : 사납금은?」
- 날: 8월 마지막 사흘(오프닝과 같은 때)
- 끝: 2번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 8월 밤 도심(오프닝) (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (01.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up. Scene: The taxi is parked at the curb of a downtown Seoul street. Seo-jin sits in the driver's seat wearing her seatbelt, both hands resting on the wheel, looking straight at the camera with a calm, slightly tired look. The left half of the picture is dark empty windshield and blurred neon, kept clear for large text. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (01.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks into the camera and speaks; neon lights slowly shift on the glass. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "법인택시 1년 매출 6,000만 원, 그럼 사납금은 얼마일까요?" The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 4번 · 말 · 6초 · August night

- 대사: 사납금은 없어도, 회사에는 달마다 채워야 하는 기준금이 있거든요.
- 화면: 밤, 길가에 세운 택시 운전석
- 날: 8월 마지막 사흘(오프닝과 같은 때)
- 끝: 6번으로 이어짐: 다시 앞을 봄 → 신호 대기
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (04.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb. Seo-jin turns her head toward the camera to explain, seatbelt on, one hand on the wheel. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (04.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera with small natural nods. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "사납금은 없어도, 회사에는 달마다 채워야 하는 기준금이 있거든요." The camera stays still. In the last second, she turns her face back to the road and puts both hands on the wheel. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 26번 · 영상 · 6초 · January night

- 대사: 밤 열 시가 넘으면 할증이 붙어서, 밤에 나가는 주가 매출은 더 좋아요.
- 화면: 밤 열 시, 네온 거리로 나서는 택시
- 끝: 27번으로 이어짐: 양복 손님 앞에 섬 → 그 손님이 뒷자리에 있음
- 붙일 그림: C8 쏘나타 외부
- 이어지는 묶음: 1월 밤 근무 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (26.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi pulls out into a bright downtown street full of neon at 10 pm, keeping to the right-hand lane; a middle-aged Korean man with short black hair, wearing a black wool overcoat over a dark gray suit and white shirt stands at the curb ahead. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same January night downtown: white and red neon shop signs with blurred unreadable letters, dry road. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (26.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi moves forward and joins the slow traffic. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the man in the black overcoat raises his hand and the taxi stops beside him. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 28번 · 말 · 6초 · January night

- 대사: 그럴 땐 대꾸하지 않고, 목적지까지만 조용히 가요.
- 화면: 밤, 길가에 세운 택시 운전석
- 날: 1월 밤 근무날
- 끝: 29번으로 장면이 바뀜
- 붙일 그림: C1c 서진 남색 패딩 + 진녹색 니트, C3 쏘나타 실내, 앞 컷 26.png
- 이어지는 묶음: 1월 밤 근무 (26.png을 함께 붙인다)

시작 그림 (28.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb, the rear seat empty because the man in the black overcoat has already got out. Seo-jin looks at the camera, calm but tired. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same January night downtown: white and red neon shop signs with blurred unreadable letters, dry road. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (28.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks quietly to the camera. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "그럴 땐 대꾸하지 않고, 목적지까지만 조용히 가요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 2번 · 영상 · 6초 · January morning

- 대사: 사납금이 없어졌다는 말을 믿고, 저는 회사 택시 운전대를 잡았어요.
- 화면: 낮, 회사 차고지. 배정받은 택시에 처음 오르는 뒷모습
- 날: 1월 첫 출근날(낮)
- 끝: 3번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 1월 첫 출근 아침 차고지 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (02.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium-wide shot from behind the car, slightly to its side; the driver's seat is on the car's LEFT side. Scene: Seo-jin, seen from behind, opens the driver's door on the LEFT side of a parked taxi in the company lot and is about to sit down for the first time. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January morning in the lot, thin frost on the cars, soft low light. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (02.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She opens the door and lowers herself into the driver's seat, then touches the wheel. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 3번 · 영상 · 6초 · August night

- 대사: 그리고 8월 마지막 주, 밤 열한 시에도 저는 빈 차로 달리고 있었어요.
- 화면: 8월 밤, 빈차 등을 켜고 달리는 택시
- 끝: 4번으로 이어짐: 택시가 길가에 섬 → 세운 택시 안에서 말함
- 붙일 그림: C8 쏘나타 외부, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (03.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: One taxi drives alone along a wide, nearly empty Seoul avenue at 11 pm, keeping to the right-hand lane, seen from the sidewalk; the small vacant light on the roof glows and no passenger is inside. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (03.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi passes slowly from left to right; streetlights slide over its roof. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the taxi slows down and pulls over to the curb. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 6번 · 영상 · 6초 · August night

- 대사: 호출은 조용했고, 다음 날도, 그다음 날도 나가야 했어요.
- 화면: 밤, 신호 대기 중 조용한 호출 화면을 보는 옆모습(화면 글자 흐리게)
- 날: 8월 마지막 사흘(오프닝과 같은 때)
- 끝: 7번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (06.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: Stopped at a red light, both hands on the wheel, Seo-jin glances at the quiet tablet in its holder; the tablet shows only a soft blurred map. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (06.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She glances at the tablet, breathes out, and looks back at the road; red light glows on her face. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 7번 · 말 · 8초 · August dawn

- 대사: 사납금 없는 회사 택시로 6,000만 원을 벌면, 제 연봉은 얼마일까요?
- 화면: 새벽, 한강이 보이는 길가에 세운 택시 옆
- 날: 8월 마지막 사흘(오프닝과 같은 때)
- 끝: 8번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C8 쏘나타 외부
- 이어지는 묶음: 한강 길가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (07.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside the parked taxi at a riverside curb, the Han River and a long bridge behind her in pale blue dawn light, arms loosely at her sides. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same riverside curb: a low gray metal railing, the wide Han River behind it, one long concrete bridge with a row of lights on the far left. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (07.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks at the camera and speaks; her hair moves lightly in the wind. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "사납금 없는 회사 택시로 6,000만 원을 벌면, 제 연봉은 얼마일까요?" The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 8번 · 말 · 6초 · January daytime

- 대사: 저는 서른네 살 윤서진, 회사 택시를 모는 월급쟁이예요.
- 화면: 낮, 차고지에 세운 택시 운전석
- 날: 1월 첫 출근날(낮)
- 끝: 9번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부

시작 그림 (08.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot. Seo-jin sits relaxed in the driver's seat and introduces herself to the camera; other parked taxis are blurred through her window. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (08.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera with a small friendly smile. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "저는 서른네 살 윤서진, 회사 택시를 모는 월급쟁이예요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 9번 · 영상 · 6초 · January morning

- 대사: 택시운전 자격을 따고, 1월에 첫 출근을 했어요.
- 화면: 겨울 아침, 시험장을 나와 자격증을 확인하는 모습
- 날: 1월 자격증 받은 날
- 끝: 10번으로 장면이 바뀜
- 붙일 그림: C1a 서진 남색 패딩 + 크림색 목폴라

시작 그림 (09.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: Seo-jin stands outside a plain public building, looking down at a small plastic card in her hand with quiet relief; the card's text is too small and blurred to read. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a cream fine-ribbed turtleneck knit in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (09.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She turns the card once, smiles a little and puts it in her coat pocket. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 10번 · 영상 · 6초 · January morning

- 대사: 차고지에는 몰 사람이 없어서 서 있는 택시가 많았어요.
- 화면: 겨울, 차고지에 줄지어 서 있는 빈 택시들
- 끝: 11번으로 장면이 바뀜
- 붙일 그림: C4 차고지, C8 쏘나타 외부, 앞 컷 02.png
- 이어지는 묶음: 1월 첫 출근 아침 차고지 (02.png을 함께 붙인다)

시작 그림 (10.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Slow, high wide shot over the lot. Scene: Two long rows of identical parked taxis with thin frost on their windshields; nobody is there and every car is empty. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January morning in the lot, thin frost on the cars, soft low light. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (10.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The camera drifts slowly along the silent rows; breath-like mist moves over the ground. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 11번 · 영상 · 6초 · January daytime

- 대사: 기사들이 벌이가 더 나은 택배와 배달로 떠났기 때문이에요.
- 화면: 택시 옆으로 지나가는 배달 오토바이와 택배 트럭
- 끝: 12번으로 장면이 바뀜
- 붙일 그림: C4 차고지, C8 쏘나타 외부

시작 그림 (11.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: Street in front of the taxi company gate: a delivery motorcycle and a small plain white delivery truck drive past in the right-hand lane while idle taxis stand behind the fence. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (11.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The motorcycle and the truck pass from left to right; the taxis behind them do not move. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 12번 · 영상 · 6초 · January evening

- 대사: 택시 한 대를 둘이 나눠 몰아서, 한 주는 낮에, 한 주는 밤에 나가요.
- 화면: 이른 저녁, 앞 기사(60대 남성)가 차 열쇠를 건넴
- 날: 1월 밤 근무날
- 끝: 14번으로 장면이 바뀜
- 붙일 그림: C1c 서진 남색 패딩 + 진녹색 니트, C2a 맞교대 기사 갈색 패딩, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 1월 저녁 교대 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (12.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the lit company lot, Mr. Park stands beside the open driver's door of the taxi and hands one car key to Seo-jin. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a hip-length dark brown padded coat zipped up, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January evening in the lot, white floodlights on, the taxi in the same parking space in the front row. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (12.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He places the key in her palm; both give a short polite nod. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 14번 · 말 · 8초 · January daytime

- 대사: 개인택시처럼 큰돈을 들여 면허를 사지 않아도 되는 게 가장 큰 장점이에요.
- 화면: 낮, 차고지에 세운 택시 옆
- 날: 1월 첫 출근날(낮)
- 끝: 15번으로 이어짐: 사무실 쪽으로 돌아섬 → 사무실 안
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C8 쏘나타 외부

시작 그림 (14.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside her taxi in the company lot, one hand resting on its roof. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (14.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and pats the roof lightly. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "개인택시처럼 큰돈을 들여 면허를 사지 않아도 되는 게 가장 큰 장점이에요." The camera stays still. In the last second, she turns toward the office building. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 15번 · 영상 · 6초 · January daytime

- 대사: 회사 직원이라 4대 보험이 되고, 1년을 채우면 퇴직금도 나와요.
- 화면: 낮, 차고지 사무실에서 서류를 받아 드는 옆모습(글자 흐리게)
- 날: 1월 첫 출근날(낮)
- 끝: 16번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C5 사무실
- 이어지는 묶음: 1월 낮 사무실 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (15.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the small company office, Seo-jin stands at the counter and receives a few sheets of paper from a female clerk in her 40s; the text on the paper is blurred. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. CONTINUITY: the same January day in the office, pale daylight from the back window. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (15.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The clerk hands over the papers; Seo-jin takes them with both hands and looks through them. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 16번 · 영상 · 6초 · January evening

- 대사: 대신 손님에게 받은 돈은 전부 회사에 들어가요.
- 화면: 교대 시간, 미터기 마감 버튼을 누르는 손(운전석에 앉은 채)
- 날: 1월 밤 근무날
- 끝: 19번으로 장면이 바뀜
- 붙일 그림: C1c 서진 남색 패딩 + 진녹색 니트, C3 쏘나타 실내, 앞 컷 12.png
- 이어지는 묶음: 1월 저녁 교대 (12.png을 함께 붙인다)

시작 그림 (16.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: in the middle of the rear seat looking forward; the driver is on the LEFT side of the picture, seen from behind and slightly from the right; the empty front passenger seat is on the RIGHT. Scene: The taxi is parked in the lot. Seo-jin sits in the driver's seat and presses a button on the digital meter mounted at the center of the dashboard; the meter digits are blurred. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same January evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (16.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Her right hand presses the button; the meter light goes dim. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 19번 · 말 · 8초 · January daytime

- 대사: 그 자리에 들어온 게 월 기준금이에요. 저희 회사는 480만 원이에요.
- 화면: 낮, 길가에 세운 택시 운전석
- 날: 1월 첫 출근날(낮)
- 끝: 21번으로 이어짐: 열린 창 쪽을 봄 → 창 밖에서 본 얼굴
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C3 쏘나타 실내
- 이어지는 묶음: 1월 낮 길가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (19.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at a quiet curb with the driver's window open. Seo-jin faces the camera, serious, one hand raised slightly as she explains. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same quiet curb: a plain gray stone wall and one bare tree beside the parked taxi. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (19.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera with a small hand gesture. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "그 자리에 들어온 게 월 기준금이에요. 저희 회사는 480만 원이에요." The camera stays still. In the last second, she stays seated and turns her face toward her open window. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 21번 · 말 · 4초 · January daytime

- 대사: 못 넘기면 고정급만 받아요.
- 화면: 낮, 길가에 세운 택시 운전석
- 날: 1월 첫 출근날(낮)
- 끝: 23번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 19.png
- 이어지는 묶음: 1월 낮 길가 (19.png을 함께 붙인다)

시작 그림 (21.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: The taxi is parked at a quiet curb with the driver's window open. Seo-jin looks at the camera with a flat, honest expression. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same quiet curb: a plain gray stone wall and one bare tree beside the parked taxi. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (21.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She says one short line and presses her lips together. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "못 넘기면 고정급만 받아요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 23번 · 영상 · 8초 · January daytime

- 대사: 그런데 아직도 빼는 회사가 있다고 해서, 계약서의 그 줄부터 읽었어요.
- 화면: 차고지 사무실, 근로계약서를 손가락으로 짚어 읽음(글자 흐리게)
- 날: 1월 첫 출근날(낮)
- 끝: 25번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C5 사무실, 앞 컷 15.png
- 이어지는 묶음: 1월 낮 사무실 (15.png을 함께 붙인다)

시작 그림 (23.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Over-the-shoulder close shot from slightly above. Scene: Close view at the office table: Seo-jin reads a printed contract, her index finger moving under one line; the text is blurred and unreadable. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. CONTINUITY: the same January day in the office, pale daylight from the back window. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (23.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Her finger moves slowly along the line, stops, and she nods. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 25번 · 말 · 6초 · January evening

- 대사: 그래서 하루를 쉬면, 쉰 만큼 기준금이 멀어져요.
- 화면: 저녁, 차고지에 세운 택시 운전석
- 날: 1월 밤 근무날
- 끝: 26번으로 이어짐: 출발 자세 → 밤거리로 나감
- 붙일 그림: C1c 서진 남색 패딩 + 진녹색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 12.png
- 이어지는 묶음: 1월 저녁 교대 (12.png을 함께 붙인다)

시작 그림 (25.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the lit company lot. Seo-jin sits in the driver's seat, turned to the camera. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (25.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and lets out a small sigh at the end. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "그래서 하루를 쉬면, 쉰 만큼 기준금이 멀어져요." The camera stays still. In the last second, she faces forward and puts both hands on the wheel. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 27번 · 영상 · 6초 · January night

- 대사: 대신 뒷자리에서 욕이 날아오는 밤도 있어요.
- 화면: 밤, 달리는 택시 안. 뒷자리 남자 손님이 창 쪽으로 손을 휘두르며 투덜거림, 기사는 앞만 봄
- 날: 1월 밤 근무날
- 끝: 28번으로 이어짐: 손님이 조용해짐 → 내린 뒤 빈 뒷자리
- 붙일 그림: C1c 서진 남색 패딩 + 진녹색 니트, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 26.png
- 이어지는 묶음: 1월 밤 근무 (26.png을 함께 붙인다)

시작 그림 (27.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up. Scene: Seo-jin drives with both hands on the wheel, eyes on the road, jaw tight. In the rear seat behind her a middle-aged Korean man with short black hair, wearing a black wool overcoat over a dark gray suit and white shirt grumbles and waves one hand toward the window; he does not touch her. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a dark green fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same January night downtown: white and red neon shop signs with blurred unreadable letters, dry road. Her seatbelt is fastened. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (27.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He mutters and waves his hand; she keeps looking ahead and drives on steadily. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the man falls silent and looks out of the window while she keeps driving. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 29번 · 영상 · 6초 · February daytime

- 대사: 처음 두 달은 길도 손님도 낯설어서 기준금을 못 채웠어요.
- 화면: 겨울 낮, 골목을 돌아 나오는 택시
- 끝: 30번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (29.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi comes slowly out of a narrow residential alley with low brick houses, patches of old snow at the wall. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: February 2026, bare leafless trees, small patches of old snow, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (29.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi creeps forward, stops at the corner, and turns right. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 30번 · 영상 · 6초 · March daytime

- 대사: 3월에는 매출이 520만 원까지 올랐어요.
- 화면: 3월, 개나리 핀 길을 달리는 택시
- 끝: 32번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (30.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane of a Seoul riverside road lined with yellow forsythia bushes in bloom. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: March 2026, yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (30.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi passes; the yellow branches sway lightly. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 32번 · 영상 · 6초 · April daytime

- 대사: 도시락 뚜껑만 열면 호출이 울렸지만, 그 소리가 반가웠어요.
- 화면: 낮, 세운 차 안. 도시락 뚜껑에 손을 얹었다가 호출 소리에 내려놓음(먹는 장면 없음)
- 날: 4월 근무날
- 끝: 33번으로 장면이 바뀜
- 붙일 그림: C1d 서진 연베이지 가디건 + 흰 티, C3 쏘나타 실내

시작 그림 (32.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in a rest area. Seo-jin has a plain closed lunch box on her lap and one hand on its lid; the tablet in the holder lights up with a soft blurred glow. No food is visible. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige button-up cardigan worn open over a plain white T-shirt, straight blue jeans, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. Her seatbelt is fastened. SEASON: April 2026, cherry trees in bloom, mild spring air, people wear light clothes. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (32.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She starts to lift the lid, the tablet glows, she smiles, closes the lid and sets the box on the passenger seat. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 33번 · 영상 · 8초 · May daytime

- 대사: 5월에는 빈 뒷자리에서 휴대폰이 울렸어요. 방금 내린 학생이 두고 간 거예요.
- 화면: 5월 낮, 빈 뒷자리에 놓인 휴대폰 화면이 빛남
- 끝: 34번으로 이어짐: 주인 없는 휴대폰 → 되돌아가는 택시
- 붙일 그림: C3 쏘나타 실내

시작 그림 (33.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: between the front seats looking back and down at the rear seat. Scene: Close-up of the empty rear seat: one smartphone in a plain dark case lies on the seat, screen facing up and glowing plain white, filling about one third of the frame, in bright May daylight. Nobody is in the rear seat. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. SEASON: May 2026, fresh green leaves, warm spring air, people wear light clothes. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (33.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The phone vibrates and its screen pulses softly. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the phone keeps glowing on the empty seat. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 34번 · 영상 · 6초 · May daytime

- 대사: 미터기를 끄고 왔던 길을 한참 되돌아갔어요.
- 화면: 학교 앞 길가로 되돌아가는 택시
- 끝: 35번으로 이어짐: 교문 앞에 섬 → 교문 앞에서 돌려줌
- 붙일 그림: C8 쏘나타 외부
- 이어지는 묶음: 5월 학교 앞 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (34.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane along a tree-lined road beside a school wall, no passenger inside. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same school front: a low red-brick wall, a green iron gate and a row of leafy trees. SEASON: May 2026, fresh green leaves, warm spring air, people wear light clothes. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (34.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi drives past from left to right and slows down. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the taxi stops in front of the green school gate. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 35번 · 영상 · 8초 · May daytime

- 대사: 학생은 캔 음료 하나를 들고 뛰어나왔어요. 그날 매출은 줄었지만, 기분은 좋았어요.
- 화면: 학교 앞, 학생이 캔 음료를 내밀며 휴대폰을 받음
- 날: 5월 휴대폰 돌려준 날
- 끝: 36번으로 장면이 바뀜
- 붙일 그림: C1e 서진 하늘색 긴팔 셔츠, C6 학생, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 34.png
- 이어지는 묶음: 5월 학교 앞 (34.png을 함께 붙인다)

시작 그림 (35.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: The taxi is parked in front of a school gate. The high school student stands outside the driver's left window, offering one plain unlabeled drink can, while Seo-jin in the driver's seat holds out the dark smartphone to him. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves down, straight blue jeans, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. The student is exactly the boy in the attached student character sheet: a Korean high school boy, short black hair, plain navy school uniform, no badge. CONTINUITY: the same school front: a low red-brick wall, a green iron gate and a row of leafy trees. Her seatbelt is fastened. SEASON: May 2026, fresh green leaves, warm spring air, people wear light clothes. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (35.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. They exchange the phone and the can; the student bows, Seo-jin laughs softly. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 36번 · 영상 · 8초 · July daytime

- 대사: 그런데 7월이 되자 거리가 비었어요. 더위와 휴가로 사람들이 나오지 않았기 때문이에요.
- 화면: 한여름 낮, 햇볕 강한 빈 도로
- 끝: 38번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (36.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: Hard midday sun on a wide, almost empty Seoul street with heat shimmer; one vacant taxi waits at the curb and the sidewalks are empty. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: July 2026, dense green trees, hot midsummer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (36.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Heat shimmer moves above the asphalt; nobody comes. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 38번 · 영상 · 6초 · July evening

- 대사: 회사에서는 "다음 달엔 채웁시다" 한마디였지만, 어깨가 무거웠어요.
- 화면: 7월 말, 차고지 사무실에서 직원이 어깨를 으쓱하며 서류를 건넴
- 날: 7월 말 사무실
- 끝: 39번으로 장면이 바뀜
- 붙일 그림: C1f 서진 남색 반팔 티, C5 사무실

시작 그림 (38.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the company office a male manager in his 50s in a short-sleeve shirt hands Seo-jin one sheet of paper with a light shrug; the text is blurred. Seo-jin takes it, eyes lowered. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. SEASON: July 2026, dense green trees, hot midsummer air, people wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (38.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He shrugs and says something briefly; she nods and her shoulders drop. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 39번 · 영상 · 8초 · August dawn

- 대사: 8월의 어느 새벽, 교대를 한 시간 앞두고 인천까지 가는 손님이 탔어요.
- 화면: 8월 새벽, 교대 한 시간 전. 큰 여행 가방을 든 손님이 뒷자리에 탐
- 날: 8월 인천 손님 태운 날
- 끝: 40번으로 장면이 바뀜
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 8월 새벽 인천 손님 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (39.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium-wide shot from behind the car, slightly to its side; the driver's seat is on the car's LEFT side. Scene: Before sunrise, a traveler in his 30s with one large plain suitcase gets into the rear right door of the taxi stopped at the curb; Seo-jin is in the driver's seat on the left, looking back at him. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same August dawn, clear sky getting lighter, dry road. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (39.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He slides in and closes the door; the taxi's vacant light goes off. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 40번 · 영상 · 8초 · August morning

- 대사: 요금은 컸지만, 돌아오는 길은 빈 차였고 교대에 40분이나 늦었어요.
- 화면: 동틀 무렵, 서울로 돌아오는 빈 택시
- 끝: 41번으로 이어짐: 서울로 들어감 → 차고지 도착
- 붙일 그림: C8 쏘나타 외부, 앞 컷 39.png
- 이어지는 묶음: 8월 새벽 인천 손님 (39.png을 함께 붙인다)

시작 그림 (40.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: At sunrise, one empty taxi drives in the right-hand lane of a highway toward Seoul, tall apartment blocks on the horizon. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same August dawn, clear sky getting lighter, dry road. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (40.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi drives on alone; warm low light spreads over the road. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the taxi drives away toward the city. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 41번 · 영상 · 6초 · August morning

- 대사: 제가 늦은 만큼, 기다리던 기사님의 하루가 줄어든 거예요.
- 화면: 아침 차고지, 기다리던 앞 기사에게 열쇠를 건네며 고개 숙임
- 날: 8월 인천 손님 태운 날
- 끝: 42번으로 이어짐: 열쇠를 내민 채 끝 → 기사가 그 열쇠를 받음
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C2b 맞교대 기사 하늘색 반팔 셔츠, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 8월 아침 교대 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (41.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the company lot, Seo-jin bows her head in apology and holds out the car key with both hands to Mr. Park, who has been waiting beside the car. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain light-blue short-sleeve collared shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August morning in the lot, warm low light, the taxi in the same parking space in the front row. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (41.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She bows and holds out the key; he looks at her kindly and has not taken it yet. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, she still holds the key out in her open hands. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 42번 · 영상 · 6초 · August morning

- 대사: "길 막혔지?" 기사님은 그 말만 하고 열쇠를 받아 가셨어요.
- 화면: 앞 기사가 웃으며 열쇠를 받음
- 날: 8월 인천 손님 태운 날
- 끝: 43번으로 장면이 바뀜
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C2b 맞교대 기사 하늘색 반팔 셔츠, C4 차고지, C8 쏘나타 외부, 앞 컷 41.png
- 이어지는 묶음: 8월 아침 교대 (41.png을 함께 붙인다)

시작 그림 (42.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium close-up on Mr. Park at eye level. Scene: Mr. Park, with a warm smile, reaches for the car key that Seo-jin is holding out; Seo-jin's shoulder is at the left edge of the picture. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain light-blue short-sleeve collared shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August morning in the lot, warm low light, the taxi in the same parking space in the front row. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (42.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He takes the key, waves one hand as if to say it is fine, and turns to the car. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 43번 · 영상 · 6초 · August night

- 대사: 그달 마지막 사흘은 교대 시간까지 꽉 채워 달렸어요.
- 화면: 8월 밤, 네온이 흐르는 도심을 달리는 택시
- 날: 8월 마지막 사흘(오프닝과 같은 때)
- 끝: 45번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내

시작 그림 (43.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: in the middle of the rear seat looking forward; the driver is on the LEFT side of the picture, seen from behind and slightly from the right; the empty front passenger seat is on the RIGHT. Scene: Seen from the rear seat, Seo-jin drives through a glowing downtown at night, both hands on the wheel, eyes on the road. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (43.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. City lights stream past; she keeps her eyes on the road. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 45번 · 말 · 6초 · August morning

- 대사: 그달 월급은 성과급 없이, 고정급 216만 원이었어요.
- 화면: 아침, 차고지에 세운 택시 운전석
- 날: 8월분 월급날
- 끝: 46번으로 장면이 바뀜
- 붙일 그림: C1i 서진 연두색 반팔 티, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부

시작 그림 (45.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot in early light. Seo-jin looks at the camera with tired eyes and a small bitter smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain pale-green short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (45.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera, then looks down. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "그달 월급은 성과급 없이, 고정급 216만 원이었어요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 46번 · 영상 · 6초 · August evening

- 대사: 월세와 생활비를 내고 나니, 통장 잔액이 거의 없었어요.
- 화면: 8월 말 저녁, 작은 원룸 식탁에서 노트에 적어 보는 모습(숫자 흐리게)
- 날: 8월분 월급날
- 끝: 47번으로 장면이 바뀜
- 붙일 그림: C1i 서진 연두색 반팔 티, C7 원룸

시작 그림 (46.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Over-the-shoulder close shot from slightly above. Scene: At the small table of her studio apartment, Seo-jin writes in a plain notebook with a pen, elbow on the table; the writing is blurred. A lamp lights the table. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain pale-green short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. ROOM LAYOUT (match the attached apartment image): a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (46.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She writes, stops, and rubs her forehead. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 47번 · 말 · 4초 · August evening

- 대사: 그만둘까 생각한 것도 그때예요.
- 화면: 저녁 차고지, 빈 주차 자리에서 교대할 차를 기다리며
- 날: 월급날 며칠 뒤
- 끝: 48번으로 이어짐: 불빛에 고개를 돌림 → 기사가 차를 대고 내려 있음
- 붙일 그림: C1f 서진 남색 반팔 티, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 8월 저녁 차고지 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (47.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture, the empty parking space is on the left. Scene: Seo-jin stands waiting beside one empty parking space in the front row of the company lot, arms folded, other parked taxis behind her, looking at the ground and then at the camera. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August evening in the lot, white floodlights on, the same front-row parking space. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (47.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She raises her eyes to the camera and says one short line. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "그만둘까 생각한 것도 그때예요." The camera stays still. In the last second, headlights sweep across her and she turns her head toward an arriving car. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 48번 · 영상 · 8초 · August evening

- 대사: 그때 앞 기사님이 먼저 말했어요. "금요일은 내가 한 시간 일찍 들어올게."
- 화면: 저녁 차고지, 앞 기사가 평소보다 이르게 들어와 차에서 내리며 손짓
- 날: 월급날 며칠 뒤
- 끝: 49번으로 장면이 바뀜
- 붙일 그림: C1f 서진 남색 반팔 티, C2c 맞교대 기사 회색 반팔 카라티, C4 차고지, C8 쏘나타 외부, 앞 컷 47.png
- 이어지는 묶음: 8월 저녁 차고지 (47.png을 함께 붙인다)

시작 그림 (48.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium close-up on Mr. Park at eye level. Scene: Mr. Park has just parked the taxi in the front-row space, stands beside its open driver's door and speaks kindly to Seo-jin, raising one finger; Seo-jin looks surprised. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain gray short-sleeve polo shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August evening in the lot, white floodlights on, the same front-row parking space. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (48.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He speaks and raises one finger; she smiles in surprise. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 49번 · 영상 · 6초 · September evening

- 대사: 덕분에 금요일 퇴근 손님을 처음부터 태울 수 있었어요.
- 화면: 금요일 저녁, 퇴근 인파 앞에서 손님을 태우는 택시
- 끝: 50번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (49.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: Friday rush hour in a Seoul office district: people in work clothes come out of buildings and one office worker opens the rear right door of the taxi stopped at the curb. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: September 2026, green trees just starting to turn, mild air, people wear long-sleeve shirts. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (49.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The office worker gets in and closes the door; the crowd keeps walking. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 50번 · 영상 · 4초 · October daytime

- 대사: 찬 바람이 불자 거리에 손님이 돌아왔어요.
- 화면: 가을, 은행잎 길을 달리는 택시
- 끝: 51번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (50.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane along a street of golden ginkgo trees; people walk on both sidewalks. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (50.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Leaves drift down as the taxi passes. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 51번 · 영상 · 8초 · October night

- 대사: 밤늦게 혼자 탄 손님이 내리면서, "기사님이라 마음 놓고 왔어요"라고 했어요.
- 화면: 가을 밤, 혼자 탄 여성 손님이 집 앞에서 내리며 인사
- 날: 10월 밤 근무날
- 끝: 52번으로 이어짐: 손님이 떠남 → 빈 뒷자리, 서진 혼자
- 붙일 그림: C1j 서진 베이지 점퍼 + 갈색 니트, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 10월 밤 주택가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (51.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: On a quiet residential street, a woman in her 20s in a beige coat has just got out and stands by the driver's left window, bowing thanks to Seo-jin, who sits in the driver's seat. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same quiet residential street: low brick houses, one warm streetlight, yellow leaves on the ground. Her seatbelt is fastened. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (51.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The woman smiles and bows; Seo-jin nods back warmly. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the woman walks away toward her house. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 52번 · 말 · 6초 · October night

- 대사: 무서운 밤도 있었는데, 그 한마디로 며칠을 달렸어요.
- 화면: 밤, 길가에 세운 택시 운전석
- 날: 10월 밤 근무날
- 끝: 53번으로 장면이 바뀜
- 붙일 그림: C1j 서진 베이지 점퍼 + 갈색 니트, C3 쏘나타 실내, 앞 컷 51.png
- 이어지는 묶음: 10월 밤 주택가 (51.png을 함께 붙인다)

시작 그림 (52.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at a quiet curb, the rear seat empty. Seo-jin faces the camera with a soft, moved smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same quiet residential street: low brick houses, one warm streetlight, yellow leaves on the ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (52.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera warmly. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "무서운 밤도 있었는데, 그 한마디로 며칠을 달렸어요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 53번 · 영상 · 6초 · December night

- 대사: 12월에는 송년회 손님이 새벽까지 이어졌어요.
- 화면: 12월 비 오는 밤, 와이퍼 너머로 손 드는 사람들
- 끝: 56번으로 장면이 바뀜
- 붙일 그림: C3 쏘나타 실내

시작 그림 (53.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the middle of the front seats looking straight ahead through the windshield; the steering wheel is at the LEFT edge of the picture. Traffic keeps to the right, the yellow center line is on the left. Scene: Seen from inside the taxi through the wet windshield: a rainy downtown street full of year-end lights, several people at the curb raising a hand for a taxi. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (53.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Wipers sweep; people under umbrellas raise their hands. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 56번 · 말 · 6초 · December dawn

- 대사: 같은 차로 같은 시간을 달려도, 월급은 달마다 달랐어요.
- 화면: 새벽, 한강이 보이는 길가에 세운 택시 운전석
- 날: 12월 한강 새벽
- 끝: 57번으로 이어짐: 내리려 함 → 차 옆에 서 있음
- 붙일 그림: C1k 서진 검은 롱패딩 + 자주색 니트, C3 쏘나타 실내, 앞 컷 07.png
- 이어지는 묶음: 한강 길가 (07.png을 함께 붙인다)

시작 그림 (56.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at a riverside curb, the Han River in pale dawn light outside. Seo-jin looks at the camera, thoughtful. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a burgundy fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Take the people, clothes and season only from this text. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same riverside curb: a low gray metal railing, the wide Han River behind it, one long concrete bridge with a row of lights on the far left. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (56.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera calmly. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "같은 차로 같은 시간을 달려도, 월급은 달마다 달랐어요." The camera stays still. In the last second, she unfastens her seatbelt and reaches for the door. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 57번 · 말 · 6초 · December dawn

- 대사: 1년 매출 6,000만 원에서, 제 연봉은 2,800만 원쯤이었어요.
- 화면: 새벽, 한강이 보이는 길가에 세운 택시 옆
- 날: 12월 한강 새벽
- 끝: 59번으로 장면이 바뀜
- 붙일 그림: C1k 서진 검은 롱패딩 + 자주색 니트, C8 쏘나타 외부, 앞 컷 07.png
- 이어지는 묶음: 한강 길가 (07.png을 함께 붙인다)

시작 그림 (57.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside the parked taxi at the riverside curb, the Han River and a long bridge behind her in pale dawn light, hands in her coat pockets. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a burgundy fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Take the people, clothes and season only from this text. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same riverside curb: a low gray metal railing, the wide Han River behind it, one long concrete bridge with a row of lights on the far left. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (57.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks at the camera, speaks, and gives a small nod. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "1년 매출 6,000만 원에서, 제 연봉은 2,800만 원쯤이었어요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 59번 · 영상 · 6초 · December morning

- 대사: 나머지는 회사가 차를 사고, 보험을 들고, 가스를 채우는 데 들어가요.
- 화면: 차고지, 세차기를 지나는 택시와 충전하는 택시들
- 끝: 60번으로 이어짐: 차가 자리에 섬 → 세운 차 안
- 붙일 그림: C4 차고지, C8 쏘나타 외부

시작 그림 (59.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Slow, high wide shot over the lot. Scene: In the company lot one taxi rolls out of a small drive-through car wash while another stands at a gas pump with the nozzle connected; the drivers are too far away to recognize. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (59.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Water drips from the washed taxi as it rolls forward. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, the washed taxi rolls to a stop in the front row. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 60번 · 말 · 8초 · December morning

- 대사: 사납금은 0원이었지만, 기준금은 열두 달 내내 옆자리에 타고 있었어요.
- 화면: 아침, 차고지에 세운 택시 운전석
- 날: 12월 마지막 장면 날
- 끝: 61번으로 장면이 바뀜
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부

시작 그림 (60.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot. Seo-jin sits in the driver's seat, turned to the camera; the front passenger seat beside her is empty. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. The framing centers on her face and shoulders. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (60.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera, glances at the empty passenger seat, and smiles wryly. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "사납금은 0원이었지만, 기준금은 열두 달 내내 옆자리에 타고 있었어요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 61번 · 영상 · 4초 · December evening

- 대사: 오늘도 저는 열쇠를 이어받아요.
- 화면: 저녁 차고지, 앞 기사에게 열쇠를 받아 운전석에 오름
- 날: 12월 마지막 장면 날
- 끝: 62번으로 이어짐: 운전석에 앉음 → 운전석에서 말함
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C2d 맞교대 기사 카키색 패딩, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 12월 저녁 교대 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (61.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the lit company lot, Mr. Park hands the car key to Seo-jin beside the open driver's door; both wear winter coats. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a hip-length khaki padded coat zipped up, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (61.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She takes the key, bows, and turns toward the open driver's door. Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. In the last second, she sits down in the driver's seat and closes the door. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 62번 · 말 · 8초 · December evening

- 대사: 차 걱정은 없고 기준금 걱정은 있는 연봉 2,800만 원, 여러분이라면 하시겠어요?
- 화면: 저녁, 차고지에 세운 택시 운전석
- 날: 12월 마지막 장면 날
- 끝: 63번으로 이어짐: 미소 → 같은 표정으로 마지막 인사
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 61.png
- 이어지는 묶음: 12월 저녁 교대 (61.png을 함께 붙인다)

시작 그림 (62.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up. Scene: The taxi is parked in the lit company lot. Seo-jin sits in the driver's seat with her seatbelt on and looks straight at the camera; the left half of the picture is dark and empty, kept clear for text. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (62.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and tilts her head slightly at the end. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "차 걱정은 없고 기준금 걱정은 있는 연봉 2,800만 원, 여러분이라면 하시겠어요?" The camera stays still. In the last second, she keeps looking at the camera with a small smile. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 63번 · 말 · 6초 · December evening

- 대사: 다음 편에서도 우리 곁에 있는 직업의 1년을 정산해 볼게요.
- 화면: 저녁, 차고지에 세운 택시 운전석
- 날: 12월 마지막 장면 날
- 끝: 영상 끝
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 61.png
- 이어지는 묶음: 12월 저녁 교대 (61.png을 함께 붙인다)

시작 그림 (63.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the lit company lot. Seo-jin, seatbelt on, smiles at the camera, one hand on the wheel. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. The framing centers on her face and shoulders. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (63.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and gives a small goodbye nod. The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "다음 편에서도 우리 곁에 있는 직업의 1년을 정산해 볼게요." The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

## 직접 만드는 패널 13개 (크레딧 0)

| 번호 | 대사 | 화면 |
|---|---|---|
| 5 | 월말까지 사흘 남았는데, 80만 원이 모자랐어요. | 달력에 남은 사흘 + 모자란 금액 80만 원 |
| 13 | 차 가격과 보험료, 가스비와 세차비는 모두 회사가 내요. | 회사가 내는 것: 차 가격 · 보험료 · 가스비 · 세차비 |
| 17 | 예전에는 날마다 정해진 사납금을 내고, 모자라면 기사가 자기 돈으로 메웠어요. | 옛 사납금: 하루 번 돈 → 정해진 돈을 회사에 → 모자라면 기사 돈으로 |
| 18 | 지금은 그렇게 못 해요. 법으로 사납금은 0원이에요. | 사납금 0원 (화면 자막: 2020년부터 금지) |
| 20 | 기준금을 넘기면, 넘긴 금액의 60%가 성과급으로 붙어요. | 고정급 + (월 매출 − 480만 원)의 60% (화면 자막: 가정 — 회사마다 다름) |
| 22 | 모자란 만큼 월급에서 빼는 건 불법이에요. | 기준금에 모자란 돈을 월급에서 빼기 = 불법 |
| 24 | 한 달에 26일을 나가면, 하루 18만 5천 원은 찍어야 기준금에 닿아요. | 근무표: 한 달 26일 · 하루 10시간 · 480만 ÷ 26일 ≈ 하루 18만 5천 원 (화면 자막: 가정) |
| 31 | 월급 명세서에 처음으로 성과급 24만 원이 찍혔어요. | 월급 명세서: 고정급 / 성과급 24만 원 |
| 37 | 7월은 기준금에서 40만 원이 모자랐어요. | 7월 매출 440만 원 / 기준금 480만 원 |
| 44 | 그래도 30만 원이 모자란 채로 8월이 끝났어요. | 8월 매출 450만 원 / 기준금 480만 원 → 모자람 30만 원 |
| 54 | 한 달 매출 640만 원, 성과급만 96만 원이 붙었어요. | 12월 매출 640만 원 → 넘긴 160만 원 × 60% = 성과급 96만 원 |
| 55 | 열두 달 가운데 기준금을 못 채운 달은 네 번이었어요. | 열두 달 막대: 430·440·520·500·520·480·440·450·520·520·540·640 + 기준금 선 480 (화면 자막: 예시 계산) |
| 58 | 제가 번 돈의 절반이 안 돼요. | 고정급 약 2,588만 + 성과급 240만 = 연봉 약 2,828만 원 · 매출의 47% (화면 자막: 세전, 수당 제외, 가정) |
