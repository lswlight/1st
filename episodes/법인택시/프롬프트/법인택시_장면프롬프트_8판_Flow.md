# 법인택시 편 장면 프롬프트 8판 — Google Flow용 (2026-12-29)

대본 4판 66문장에 맞췄다. 번호는 대본 문장 번호다. 기준 그림 23장, 장면 49컷, 직접 만드는 숫자 화면 17개. **Lee가 "진행"이라고 하기 전에는 만들지 않는다.**

## Flow에서 만드는 순서
1. **기준 그림 23장**: 새 프로젝트 하나를 만들고 끝까지 그 안에서만 작업한다. 그림 모델은 Nano Banana, 가로 16:9. 쏘나타 실내(C3)와 외부(C8)는 실제 차와 비교해 Lee가 확정한 뒤 다음으로 간다.
2. **시험 2컷(3번, 22번)**: 기준 컷 1번과 20번의 시작 그림을 먼저 그리고, 3번과 22번을 아래 3·4 방법으로 만들어 얼굴, 목소리, 쏘나타 실내, 왼쪽 핸들이 두 컷에서 같은지 본다.
3. **시작 그림**: 컷마다 "붙일 그림"에 적힌 기준 그림을 모두 붙이고 「시작 그림」 프롬프트를 넣는다. "앞 컷 01.png"이 적혀 있으면 그 그림을 먼저 만들어 확정한 뒤 함께 붙인다.
4. **영상**: Frames(첫 화면) 방식으로 3번 그림을 첫 화면에 넣고 「영상」 프롬프트를 넣는다. 마지막 화면은 비운다. 모델은 Veo 3.1 Lite, 길이는 컷마다 적힌 초(최대 8초). 나레이션을 컷 길이에 맞춰 써서 말이 끝나면 0.5~1.3초만 남는다. 실제 녹음이 더 짧아 빈 시간이 생기면 편집에서 잘라 내되, 다음 컷과 이어지는 끝 동작은 남긴다.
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

## 8판에서 바뀐 것 (몽실이 2차 의견 반영)
- 46~49번의 달을 9월 초로 고침. 20·24번에 두 번 적힌 C8을 하나로 정리.
- 사건 영상에서는 아무도 입을 움직이지 않게 함(37·43·49번 동작도 고침). 들리는 말은 편집에서 넣는 서진 목소리뿐이다.
- 65번의 글자 자리 지시를 뺌.
- 크레딧: 약 490은 **영상 49컷만** 센 것이다(컷당 10). 기준 그림 23장과 시작 그림 49장은 Flow에서 0크레딧으로 알려져 있지만, 만들기 전에 화면에 뜨는 크레딧을 확인한다. 다시 만드는 컷은 별도.

## 7판에서 바뀐 것
- 2번을 1월 아침 차고지에서 8월 밤 택시 안으로 바꿨다(Lee 2026-12-29). 오프닝 1·2·3번이 같은 밤, 같은 옷, 같은 차에서 이어진다.
- 1장의 8·9·10·12·14·17번을 모두 첫 출근날 하루로 맞췄다. 옷이 컷마다 바뀌던 것을 남색 패딩+회색 니트 한 벌로 통일했다.

## 6판에서 바뀐 것
- 대본 3판(다섯 번 실패하면 재계약이 없는 1년)에 맞춰 컷 번호와 장면을 새로 짰다. 새 장면: 20·22·23·24·33·51·59번.
- 몽실이 1차 검토 반영: 모든 컷을 "날마다 입는 옷" 표에 넣음, 목소리를 밝게(실패한 장면만 조금 지친 말투), 1번은 조수석에서 찍는 구도.
- 1번의 큰 글자는 오른쪽 앞 유리 자리에 얹는다.
- 쏘나타 실내·외부 문장은 줄이거나 빼지 않는다. 빼면 컷마다 차가 달라진다.
- 말하는 컷은 자연스러운 상반신 구도, 안전띠는 바르게 맨 모습. 특정 신체 부위를 강조하는 문구는 넣지 않는다.

## 이어지는 컷 묶음 11개

| 장소·때 | 기준 컷 | 이어지는 컷 |
|---|---|---|
| 8월 밤 도심(오프닝) | 1 | 2 3 5 6 42 |
| 한강 길가 | 7 | 60 |
| 1월 낮 차고지 | 8 | 9 10 12 |
| 2월 밤 번화가 | 20 | 22 |
| 6월 학교 앞 | 31 | 32 33 |
| 8월 새벽 인천 손님 | 38 | 39 |
| 8월 아침 교대 | 40 | 41 |
| 8월 마지막 밤 | 43 | 44 |
| 9월 초 저녁 차고지 | 48 | 49 |
| 10월 밤 주택가 | 54 | 55 |
| 12월 저녁 교대 | 64 | 65 66 |

## 날마다 입는 옷

| 이야기 속 날 | 컷 | 서진 | 맞교대 기사 |
|---|---|---|---|
| 8월 사흘 남은 밤(오프닝) | 1, 2, 3, 5, 6, 7, 42 | C1h 연회색 반팔 티 |  |
| 1월 첫 출근날 | 8, 9, 10, 12, 14, 17 | C1b 남색 패딩 + 회색 니트 | C2a 갈색 패딩 |
| 1월 길을 헤맨 날 | 18 | 인물 안 보임 |  |
| 2월 밤 번화가 | 20, 22 | C1a 남색 패딩 + 크림색 목폴라 |  |
| 3월 조언 들은 날 | 23 | C1j 베이지 점퍼 + 갈색 니트 | C2e 남색 얇은 점퍼 |
| 3월 달린 날 | 24, 25 | 인물 안 보임 |  |
| 4월 근무날 | 28 | C1d 연베이지 가디건 + 흰 티 |  |
| 6월 마지막 날 | 29, 31, 32, 33 | C1e 하늘색 긴팔 셔츠 |  |
| 7월 빈 거리 | 35 | 인물 안 보임 |  |
| 7월 말 사무실 | 37 | C1f 남색 반팔 티 |  |
| 8월 인천 손님 태운 날 | 38, 39, 40, 41 | C1g 흰 반팔 셔츠 | C2b 하늘색 반팔 셔츠 |
| 8월 마지막 밤 | 43, 44 | C1m 흰·남색 줄무늬 반팔 티 |  |
| 8월분 월급날(9월 초, 아직 더움) | 46, 47 | C1i 연두색 반팔 티 |  |
| 월급날 며칠 뒤 | 48, 49 | C1f 남색 반팔 티 | C2c 회색 반팔 카라티 |
| 9월 금요일 | 50 | 인물 안 보임 |  |
| 9월 아침 교대날 | 51 | C1e 하늘색 긴팔 셔츠 | C2e 남색 얇은 점퍼 |
| 10월 단풍 길 | 53 | 인물 안 보임 |  |
| 10월 밤 근무날 | 54, 55 | C1j 베이지 점퍼 + 갈색 니트 |  |
| 12월 송년회 밤 | 56 | 인물 안 보임 |  |
| 재계약한 날(12월 마지막 주) | 59 | C1k 검은 롱패딩 + 자주색 니트 |  |
| 12월 마지막 날 | 60, 62, 63, 64, 65, 66 | C1l 검은 롱패딩 + 회색 니트 | C2d 카키색 패딩 |

## 앞 컷 끝 → 다음 컷 시작 48곳

| 컷 | 구분 | 어떻게 |
|---|---|---|
| 1→2 | 이어짐 | 햇빛가리개의 종이에 손을 뻗음 → 계약서를 펴 봄 |
| 2→3 | 이어짐 | 계약서를 접어 넣음 → 카메라를 보고 설명 |
| 3→5 | 이어짐 | 다시 앞을 봄 → 빈 차로 달림 |
| 5→6 | 이어짐 | 속도를 줄임 → 신호 대기 |
| 6→7 | 바뀜 | 시간대가 바뀜 |
| 7→8 | 바뀜 | 달이 바뀜 · 장 카드 |
| 8→9 | 바뀜 | 장소가 바뀜 |
| 9→10 | 이어짐 | 택시 쪽으로 걸어감 → 택시 옆에서 말함 |
| 10→12 | 바뀜 | 장소가 바뀜 · 사이에 숫자 화면 11 |
| 12→14 | 바뀜 | 장소가 바뀜 · 사이에 숫자 화면 13 |
| 14→17 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 15, 16 |
| 17→18 | 바뀜 | 시간대가 바뀜 |
| 18→20 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 19 |
| 20→22 | 이어짐 | 줄이 그대로 → 줄에 선 택시 안 |
| 22→23 | 바뀜 | 달이 바뀜 · 장 카드 |
| 23→24 | 바뀜 | 시간대가 바뀜 |
| 24→25 | 바뀜 | 시간대가 바뀜 |
| 25→28 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 26, 27 |
| 28→29 | 바뀜 | 달이 바뀜 |
| 29→31 | 이어짐 | 주인 없는 휴대폰 → 되돌아가는 택시 |
| 31→32 | 이어짐 | 교문 앞에 섬 → 교문 앞에서 돌려줌 |
| 32→33 | 이어짐 | 학생이 들어감 → 같은 자리에서 선생님이 탐 |
| 33→35 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 34 · 장 카드 |
| 35→37 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 36 |
| 37→38 | 바뀜 | 달이 바뀜 |
| 38→39 | 바뀜 | 시간대가 바뀜 |
| 39→40 | 이어짐 | 서울로 들어감 → 차고지 도착 |
| 40→41 | 이어짐 | 열쇠를 내민 채 끝 → 기사가 그 열쇠를 받음 |
| 41→42 | 바뀜 | 시간대가 바뀜 |
| 42→43 | 바뀜 | 장소가 바뀜 |
| 43→44 | 이어짐 | 손님이 조용해짐 → 내린 뒤 빈 뒷자리 |
| 44→46 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 45 |
| 46→47 | 바뀜 | 시간대가 바뀜 |
| 47→48 | 바뀜 | 장소가 바뀜 |
| 48→49 | 이어짐 | 불빛에 고개를 돌림 → 기사가 차를 대고 내려 있음 |
| 49→50 | 바뀜 | 날이 바뀜 |
| 50→51 | 바뀜 | 시간대가 바뀜 |
| 51→53 | 바뀜 | 달이 바뀜 · 사이에 숫자 화면 52 |
| 53→54 | 바뀜 | 시간대가 바뀜 |
| 54→55 | 이어짐 | 손님이 떠남 → 빈 뒷자리, 서진 혼자 |
| 55→56 | 바뀜 | 달이 바뀜 |
| 56→59 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 57, 58 |
| 59→60 | 바뀜 | 시간대가 바뀜 · 장 카드 |
| 60→62 | 바뀜 | 시간대가 바뀜 · 사이에 숫자 화면 61 |
| 62→63 | 이어짐 | 차가 자리에 섬 → 세운 차 안 |
| 63→64 | 바뀜 | 시간대가 바뀜 |
| 64→65 | 이어짐 | 운전석에 앉음 → 운전석에서 말함 |
| 65→66 | 이어짐 | 미소 → 같은 표정으로 마지막 인사 |

## 기준 그림 23장

### C1a 서진 — 남색 패딩 + 크림색 목폴라 (이 사람 그림 중 가장 먼저 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a hip-length dark navy padded coat with a plain collar worn open over a cream fine-ribbed turtleneck knit in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1b 서진 — 남색 패딩 + 회색 니트 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1d 서진 — 연베이지 가디건 + 흰 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a light beige button-up cardigan worn open over a plain white T-shirt, straight blue jeans, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C1e 서진 — 하늘색 긴팔 셔츠 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves neatly rolled up to the elbows, straight blue jeans, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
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

### C1m 서진 — 흰·남색 줄무늬 반팔 티 (C1a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face. The person wears exactly the same single outfit in every view: a neat well-fitted white short-sleeve cotton T-shirt with thin navy stripes, straight black trousers, white sneakers. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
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

### C2e 맞교대 기사 — 남색 얇은 점퍼 (C2a.png을 붙여서 만든다)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. The person wears exactly the same single outfit in every view: a plain navy light zip-up jacket over a white polo shirt, dark gray trousers, black shoes. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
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
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Character sheet on a plain light gray background: front and side views plus one face close-up of a Korean high school boy, short black hair, plain summer school uniform with a white short-sleeve shirt and navy trousers with no badge. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

### C7 서진의 원룸
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. ROOM LAYOUT: a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right. One wide view in the evening, nobody there, one lamp on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```

## 장면 49컷 (시험할 3번·22번과 그 기준 컷 1번·20번이 맨 앞)

### 1번 · 말 · 6초(말 4.9초) · August night

- 대사: 법인택시 1년 매출 6,000만 원, 그러면 사납금은 얼마일까요?
- 화면: 8월 밤, 길가에 세운 택시 운전석. 화면 큰 글자 「매출 6,000만 원 : 사납금은?」
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 2번으로 이어짐: 햇빛가리개의 종이에 손을 뻗음 → 계약서를 펴 봄
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내
- 이어지는 묶음: 8월 밤 도심(오프닝) (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (01.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb of a downtown Seoul street. Seo-jin sits in the driver's seat wearing her seatbelt, both hands resting on the wheel, looking straight at the camera with a calm, slightly tired look. The right third of the picture is only the dark windshield with softly blurred neon, kept clear for large text. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (01.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks into the camera and speaks; neon lights slowly shift on the glass. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "법인택시 1년 매출 6,000만 원, 그러면 사납금은 얼마일까요?" She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, she looks away from the camera and reaches up to the sun visor for a folded paper. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 3번 · 말 · 6초(말 5.1초) · August night

- 대사: 대신 달마다 정해진 매출을 다섯 번 못 채우면, 재계약은 없어요.
- 화면: 8월 밤, 길가에 세운 택시 운전석
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 5번으로 이어짐: 다시 앞을 봄 → 빈 차로 달림
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (03.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb. Seo-jin turns her head toward the camera to explain, seatbelt on, one hand on the wheel. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (03.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera with small natural nods. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, steady and honest, lips matching the words: "대신 달마다 정해진 매출을 다섯 번 못 채우면, 재계약은 없어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, she turns her face back to the road and puts both hands on the wheel. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 20번 · 영상 · 6초(말 5.5초) · February night

- 대사: 2월에는 번화가에서 기다렸는데, 빈 택시만 길게 줄을 서 있었어요.
- 화면: 2월 밤 번화가, 빈 택시들이 길게 줄지어 선 모습
- 날: 2월 밤 번화가
- 끝: 22번으로 이어짐: 줄이 그대로 → 줄에 선 택시 안
- 붙일 그림: C8 쏘나타 외부
- 이어지는 묶음: 2월 밤 번화가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (20.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: A long line of identical silver taxis with their vacant lights on waits along the curb of a downtown street; a few people walk past without stopping. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same February night downtown: white and red neon shop signs with blurred unreadable letters, a long line of waiting taxis at the curb. SEASON: February 2026, bare leafless trees, small patches of old snow, people wear thick padded coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (20.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The line of taxis does not move; people keep walking past. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the line of taxis still does not move. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 22번 · 말 · 6초(말 4.9초) · February night

- 대사: 그렇게 두 달 만에, 다섯 번의 기회 가운데 두 번을 써 버렸어요.
- 화면: 2월 밤, 길가에 세운 택시 운전석
- 날: 2월 밤 번화가
- 끝: 23번으로 장면이 바뀜
- 붙일 그림: C1a 서진 남색 패딩 + 크림색 목폴라, C3 쏘나타 실내, 앞 컷 20.png
- 이어지는 묶음: 2월 밤 번화가 (20.png을 함께 붙인다)

시작 그림 (22.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb in the line of waiting taxis, the rear seat empty. Seo-jin looks at the camera, worried but composed. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a cream fine-ribbed turtleneck knit in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same February night downtown: white and red neon shop signs with blurred unreadable letters, a long line of waiting taxis at the curb. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: February 2026, bare leafless trees, small patches of old snow, people wear thick padded coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (22.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks quietly to the camera and lowers her eyes at the end. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, a little tired and quiet, lips matching the words: "그렇게 두 달 만에, 다섯 번의 기회 가운데 두 번을 써 버렸어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 2번 · 영상 · 8초(말 7.1초) · August night

- 대사: 기사가 날마다 회사에 내던 사납금이 없어졌다는 말에, 택시 회사와 1년 계약을 했어요.
- 화면: 8월 밤, 같은 택시 운전석에서 접어 둔 계약서를 펴 보는 모습(글자 흐리게)
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 3번으로 이어짐: 계약서를 접어 넣음 → 카메라를 보고 설명
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (02.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: The taxi is still parked at the same curb, the driver's window rolled down. Seo-jin sits in the driver's seat and holds one unfolded printed contract above the steering wheel with both hands, looking down at it quietly; the text is soft and unreadable. Neon light falls on her face. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (02.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She reads for about four seconds and lets out a small breath, then folds the paper once and slides it behind the sun visor above her. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the paper is out of sight and she lowers both hands to the steering wheel. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 5번 · 영상 · 6초(말 5.1초) · August night

- 대사: 8월이 사흘 남은 밤, 80만 원이 모자란 채로 달리고 있었어요.
- 화면: 8월 밤, 빈차 등을 켜고 달리는 택시
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 6번으로 이어짐: 속도를 줄임 → 신호 대기
- 붙일 그림: C8 쏘나타 외부, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (05.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: One taxi drives alone along a wide, nearly empty Seoul avenue at 11 pm, keeping to the right-hand lane, seen from the sidewalk; the small vacant light on the roof glows and no passenger is inside. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (05.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi passes slowly from left to right; streetlights slide over its roof. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the taxi slows down toward a red light. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 6번 · 영상 · 6초(말 4.9초) · August night

- 대사: 이번 달마저 놓치면, 남은 넉 달은 단 한 번도 실패하면 안 돼요.
- 화면: 8월 밤, 신호 대기 중 조용한 호출 화면을 보는 옆모습(글자 흐리게)
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 7번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (06.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: Stopped at a red light, both hands on the wheel, Seo-jin glances at the quiet tablet in its holder; the tablet shows only a soft blurred map. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (06.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She glances at the tablet, breathes out, and looks back at the road; red light glows on her face. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 7번 · 말 · 6초(말 5.1초) · August dawn

- 대사: 저는 과연 재계약을 했을까요, 그리고 제 연봉은 얼마였을까요?
- 화면: 8월 새벽, 한강이 보이는 길가에 세운 택시 옆
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 8번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C8 쏘나타 외부
- 이어지는 묶음: 한강 길가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (07.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside the parked taxi at a riverside curb, the Han River and a long bridge behind her in pale blue dawn light, arms loosely at her sides. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same riverside curb: a low gray metal railing, the wide Han River behind it, one long concrete bridge with a row of lights on the far left. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (07.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks at the camera and speaks; her hair moves lightly in the wind. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, steady and honest, lips matching the words: "저는 과연 재계약을 했을까요, 그리고 제 연봉은 얼마였을까요?" She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 8번 · 말 · 6초(말 4.9초) · January daytime

- 대사: 저는 서른네 살 윤서진, 회사 택시를 모는 1년 계약직이에요.
- 화면: 1월 낮, 차고지에 세운 택시 운전석
- 날: 1월 첫 출근날
- 끝: 9번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 1월 낮 차고지 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (08.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot. Seo-jin sits relaxed in the driver's seat and introduces herself to the camera; other parked taxis are blurred through her window. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January day in the lot, pale winter daylight, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (08.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera with a small friendly smile. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "저는 서른네 살 윤서진, 회사 택시를 모는 1년 계약직이에요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 9번 · 영상 · 6초(말 5.3초) · January daytime

- 대사: 택시운전 자격증을 따고, 1월 첫 주에 차고지로 첫 출근을 했어요.
- 화면: 1월 낮, 자격증을 손에 들고 차고지로 처음 들어서는 모습
- 날: 1월 첫 출근날
- 끝: 10번으로 이어짐: 택시 쪽으로 걸어감 → 택시 옆에서 말함
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C8 쏘나타 외부, 앞 컷 08.png
- 이어지는 묶음: 1월 낮 차고지 (08.png을 함께 붙인다)

시작 그림 (09.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: Seo-jin walks into the company lot for the first time, holding a small plastic license card in one hand and looking at the rows of parked taxis with a hopeful smile; the card's text is too small and blurred to read. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January day in the lot, pale winter daylight, the taxi in the same parking space in the front row. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (09.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She takes a few steps into the lot, glances at the card and puts it in her coat pocket. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, she walks up to her parked taxi. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 10번 · 말 · 8초(말 7.1초) · January daytime

- 대사: 개인택시처럼 큰돈을 들여 면허를 사지 않아도, 회사에 들어가면 바로 운전대를 잡아요.
- 화면: 1월 낮, 차고지에 세운 택시 옆
- 날: 1월 첫 출근날
- 끝: 12번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C4 차고지, C8 쏘나타 외부, 앞 컷 08.png
- 이어지는 묶음: 1월 낮 차고지 (08.png을 함께 붙인다)

시작 그림 (10.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside her taxi in the company lot, one hand resting on its roof. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same January day in the lot, pale winter daylight, the taxi in the same parking space in the front row. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (10.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and pats the roof lightly. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "개인택시처럼 큰돈을 들여 면허를 사지 않아도, 회사에 들어가면 바로 운전대를 잡아요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 12번 · 영상 · 6초(말 5.5초) · January daytime

- 대사: 대신 손님에게 받은 돈은 전부 회사에 들어가고, 저는 월급을 받아요.
- 화면: 1월 낮 차고지, 미터기 버튼을 누르는 손(운전석에 앉은 채)
- 날: 1월 첫 출근날
- 끝: 14번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C3 쏘나타 실내, 앞 컷 08.png
- 이어지는 묶음: 1월 낮 차고지 (08.png을 함께 붙인다)

시작 그림 (12.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: in the middle of the rear seat looking forward; the driver is on the LEFT side of the picture, seen from behind and slightly from the right; the empty front passenger seat is on the RIGHT. Scene: The taxi is parked in the lot. Seo-jin sits in the driver's seat and presses a button on the digital meter mounted at the center of the dashboard; the meter digits are blurred. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same January day in the lot, pale winter daylight, the taxi in the same parking space in the front row. Her seatbelt is fastened. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (12.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Her right hand presses the button; the meter light goes dim. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 14번 · 영상 · 8초(말 6.9초) · January daytime

- 대사: 그런데 계약서에는 달마다 채워야 할 매출, 월 기준금 480만 원이 적혀 있었어요.
- 화면: 1월 낮 사무실, 계약서를 손가락으로 짚어 읽음(글자 흐리게)
- 날: 1월 첫 출근날
- 끝: 17번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C5 사무실

시작 그림 (14.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Over-the-shoulder close shot from slightly above. Scene: Close view at the office table: Seo-jin reads a printed contract, her index finger moving under one line; the text is blurred and unreadable. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (14.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Her finger moves slowly along the line, stops, and she nods. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 17번 · 영상 · 6초(말 5.1초) · January evening

- 대사: 택시 한 대를 둘이 나눠 몰아서, 한 주는 낮에, 한 주는 밤에 나가요.
- 화면: 1월 저녁 차고지, 앞 기사(60대 남성)가 차 열쇠를 건넴
- 날: 1월 첫 출근날
- 끝: 18번으로 장면이 바뀜
- 붙일 그림: C1b 서진 남색 패딩 + 회색 니트, C2a 맞교대 기사 갈색 패딩, C4 차고지, C8 쏘나타 외부

시작 그림 (17.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the lit company lot, Mr. Park stands beside the open driver's door of the taxi and hands one car key to Seo-jin. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a hip-length dark navy padded coat with a plain collar worn open over a medium-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a hip-length dark brown padded coat zipped up, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (17.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He places the key in her palm; both give a short polite nod. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 18번 · 영상 · 6초(말 5.1초) · January daytime

- 대사: 첫 달에는 골목을 잘 몰라서, 같은 길을 몇 번이나 돌고 돌았어요.
- 화면: 1월 낮, 눈 녹은 좁은 골목에서 천천히 돌아 나오는 택시
- 날: 1월 길을 헤맨 날
- 끝: 20번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (18.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi comes slowly out of a narrow residential alley with low brick houses, patches of old snow at the wall. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: January 2026, bare leafless trees, cold midwinter air, people wear thick padded coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (18.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi creeps forward, stops at the corner, and turns right. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 23번 · 영상 · 8초(말 7.1초) · March evening

- 대사: 맞교대 기사님이 제 운행 기록을 보더니, 기다리지 말고 시간에 맞춰 움직이라고 했어요.
- 화면: 3월 저녁 차고지, 앞 기사가 태블릿의 운행 기록을 함께 봐 줌(글자 흐리게)
- 날: 3월 조언 들은 날
- 끝: 24번으로 장면이 바뀜
- 붙일 그림: C1j 서진 베이지 점퍼 + 갈색 니트, C2e 맞교대 기사 남색 얇은 점퍼, C4 차고지, C8 쏘나타 외부

시작 그림 (23.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: Beside the taxi in the company lot, Mr. Park points at a small tablet that Seo-jin is holding; the screen shows only soft blurred lines. She listens carefully. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain navy light zip-up jacket over a white polo shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: March 2026, yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (23.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He points at the tablet and gestures toward the road; she nods. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 24번 · 영상 · 6초(말 4.9초) · March morning

- 대사: 아침에는 병원 앞으로, 저녁에는 회사 거리로 가라는 거예요.
- 화면: 3월 아침, 큰 병원 앞에서 손님을 내려 주는 택시
- 날: 3월 달린 날
- 끝: 25번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (24.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi is stopped in the drop-off lane in front of a large plain hospital building; an elderly woman in a gray cardigan has just got out of the rear right door and walks to the entrance. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: March 2026, yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (24.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The woman walks to the entrance; the rear door closes and the taxi is ready to leave. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 25번 · 영상 · 6초(말 4.9초) · March daytime

- 대사: 그 말대로 시간마다 동네를 바꿔 가며, 손님을 찾아다녔어요.
- 화면: 3월 낮, 개나리 핀 길을 달리는 택시
- 날: 3월 달린 날
- 끝: 28번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (25.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane of a Seoul riverside road lined with yellow forsythia bushes in bloom. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: March 2026, yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (25.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi passes; the yellow branches sway lightly. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 28번 · 영상 · 6초(말 4.9초) · April daytime

- 대사: 도시락 뚜껑만 열면 호출이 울렸지만, 그 소리가 반가웠어요.
- 화면: 4월 낮, 세운 차 안. 도시락 뚜껑에 손을 얹었다가 호출 소리에 내려놓음(먹는 장면 없음)
- 날: 4월 근무날
- 끝: 29번으로 장면이 바뀜
- 붙일 그림: C1d 서진 연베이지 가디건 + 흰 티, C3 쏘나타 실내

시작 그림 (28.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in a rest area. Seo-jin has a plain closed lunch box on her lap and one hand on its lid; the tablet in the holder lights up with a soft blurred glow. No food is visible. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige button-up cardigan worn open over a plain white T-shirt, straight blue jeans, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. Her seatbelt is fastened. SEASON: April 2026, cherry trees in bloom, mild spring air, people wear light clothes. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (28.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She starts to lift the lid, the tablet glows, she smiles, closes the lid and sets the box on the passenger seat. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 29번 · 영상 · 8초(말 6.9초) · June daytime

- 대사: 6월 마지막 날, 빈 뒷자리에서 휴대폰이 울렸는데, 방금 내린 학생이 두고 간 거였어요.
- 화면: 6월 낮, 빈 뒷자리에 놓인 휴대폰 화면이 빛남
- 날: 6월 마지막 날
- 끝: 31번으로 이어짐: 주인 없는 휴대폰 → 되돌아가는 택시
- 붙일 그림: C3 쏘나타 실내

시작 그림 (29.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: between the front seats looking back and down at the rear seat. Scene: Close-up of the empty rear seat: one smartphone in a plain dark case lies on the seat, screen facing up and glowing plain white, filling about one third of the frame, in bright June daylight. Nobody is in the rear seat. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. SEASON: June 2026, full green leaves, warm early-summer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (29.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The phone vibrates and its screen pulses softly. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the phone keeps glowing on the empty seat. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 31번 · 영상 · 6초(말 5.5초) · June daytime

- 대사: 그래도 미터기를 끄고, 휴대폰을 돌려주러 왔던 길을 되돌아갔어요.
- 화면: 6월 낮, 학교 앞 길가로 되돌아가는 택시
- 날: 6월 마지막 날
- 끝: 32번으로 이어짐: 교문 앞에 섬 → 교문 앞에서 돌려줌
- 붙일 그림: C8 쏘나타 외부
- 이어지는 묶음: 6월 학교 앞 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (31.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane along a tree-lined road beside a school wall, no passenger inside. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same school front: a low red-brick wall, a green iron gate and a row of leafy trees. SEASON: June 2026, full green leaves, warm early-summer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (31.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi drives past from left to right and slows down. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the taxi stops in front of the green school gate. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 32번 · 영상 · 4초(말 3.4초) · June daytime

- 대사: 학생은 캔 음료 하나를 들고 뛰어나왔어요.
- 화면: 6월 낮 학교 앞, 학생이 캔 음료를 내밀며 휴대폰을 받음
- 날: 6월 마지막 날
- 끝: 33번으로 이어짐: 학생이 들어감 → 같은 자리에서 선생님이 탐
- 붙일 그림: C1e 서진 하늘색 긴팔 셔츠, C6 학생, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 31.png
- 이어지는 묶음: 6월 학교 앞 (31.png을 함께 붙인다)

시작 그림 (32.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: The taxi is parked in front of a school gate. The high school student stands outside the driver's left window, offering one plain unlabeled drink can, while Seo-jin in the driver's seat holds out the dark smartphone to him. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves neatly rolled up to the elbows, straight blue jeans, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. The student is exactly the boy in the attached student character sheet: a Korean high school boy, short black hair, plain summer school uniform with a white short-sleeve shirt and navy trousers, no badge. CONTINUITY: the same school front: a low red-brick wall, a green iron gate and a row of leafy trees. Her seatbelt is fastened. SEASON: June 2026, full green leaves, warm early-summer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (32.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. They exchange the phone and the can; the student bows, Seo-jin laughs softly. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the student bows and runs back toward the gate. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 33번 · 영상 · 6초(말 5.3초) · June daytime

- 대사: 그런데 바로 그 학교 앞에서, 공항에 가는 선생님이 제 차에 탔어요.
- 화면: 6월 낮 학교 앞, 여행 가방을 든 선생님이 뒷자리에 탐
- 날: 6월 마지막 날
- 끝: 35번으로 장면이 바뀜
- 붙일 그림: C1e 서진 하늘색 긴팔 셔츠, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 31.png
- 이어지는 묶음: 6월 학교 앞 (31.png을 함께 붙인다)

시작 그림 (33.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium-wide shot from behind the car, slightly to its side; the driver's seat is on the car's LEFT side. Scene: In front of the same school gate, a female teacher in her 40s in a beige short-sleeve blouse with one plain navy suitcase gets into the rear right door of the stopped taxi; Seo-jin is in the driver's seat on the left, looking back with a surprised smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves neatly rolled up to the elbows, straight blue jeans, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same school front: a low red-brick wall, a green iron gate and a row of leafy trees. SEASON: June 2026, full green leaves, warm early-summer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (33.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The teacher gets in and closes the door; Seo-jin turns forward, ready to drive. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 35번 · 영상 · 6초(말 4.9초) · July daytime

- 대사: 7월이 되자 더위와 휴가 때문에, 거리가 눈에 띄게 비었어요.
- 화면: 7월 한낮, 햇볕 강한 빈 도로
- 날: 7월 빈 거리
- 끝: 37번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (35.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: Hard midday sun on a wide, almost empty Seoul street with heat shimmer; one vacant taxi waits at the curb and the sidewalks are empty. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: July 2026, dense green trees, hot midsummer air, people wear short sleeves. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (35.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Heat shimmer moves above the asphalt; nobody comes. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 37번 · 영상 · 6초(말 5.1초) · July evening

- 대사: 회사에서는 "재계약은 연말에 봅시다"라는 한마디뿐이었어요.
- 화면: 7월 말, 차고지 사무실에서 직원이 서류를 건네며 어깨를 으쓱함
- 날: 7월 말 사무실
- 끝: 38번으로 장면이 바뀜
- 붙일 그림: C1f 서진 남색 반팔 티, C5 사무실

시작 그림 (37.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the company office a male manager in his 50s in a short-sleeve shirt hands Seo-jin one sheet of paper with a light shrug; the text is blurred. Seo-jin takes it, eyes lowered. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. SEASON: July 2026, dense green trees, hot midsummer air, people wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (37.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He shrugs with his lips closed; she nods and her shoulders drop. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 38번 · 영상 · 6초(말 5.1초) · August dawn

- 대사: 마음이 급해져서, 교대 한 시간 전에 인천 가는 손님을 태웠어요.
- 화면: 8월 새벽, 교대 한 시간 전. 큰 여행 가방을 든 손님이 뒷자리에 탐
- 날: 8월 인천 손님 태운 날
- 끝: 39번으로 장면이 바뀜
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 8월 새벽 인천 손님 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (38.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium-wide shot from behind the car, slightly to its side; the driver's seat is on the car's LEFT side. Scene: Before sunrise, a traveler in his 30s with one large plain suitcase gets into the rear right door of the taxi stopped at the curb; Seo-jin is in the driver's seat on the left, looking back at him. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same August dawn, clear sky getting lighter, dry road. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (38.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He slides in and closes the door; the taxi's vacant light goes off. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 39번 · 영상 · 6초(말 5.1초) · August morning

- 대사: 요금은 컸지만, 돌아올 때는 빈 차였고 교대에 40분 늦었어요.
- 화면: 8월 동틀 무렵, 서울로 돌아오는 빈 택시
- 날: 8월 인천 손님 태운 날
- 끝: 40번으로 이어짐: 서울로 들어감 → 차고지 도착
- 붙일 그림: C8 쏘나타 외부, 앞 컷 38.png
- 이어지는 묶음: 8월 새벽 인천 손님 (38.png을 함께 붙인다)

시작 그림 (39.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: At sunrise, one empty taxi drives in the right-hand lane of a highway toward Seoul, tall apartment blocks on the horizon. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same August dawn, clear sky getting lighter, dry road. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (39.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The taxi drives on alone; warm low light spreads over the road. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the taxi drives away toward the city. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 40번 · 영상 · 6초(말 5.3초) · August morning

- 대사: 제가 늦은 만큼, 기다리던 기사님의 하루가 그대로 줄어든 거예요.
- 화면: 8월 아침 차고지, 기다리던 앞 기사에게 열쇠를 건네며 고개 숙임
- 날: 8월 인천 손님 태운 날
- 끝: 41번으로 이어짐: 열쇠를 내민 채 끝 → 기사가 그 열쇠를 받음
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C2b 맞교대 기사 하늘색 반팔 셔츠, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 8월 아침 교대 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (40.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the company lot, Seo-jin bows her head in apology and holds out the car key with both hands to Mr. Park, who has been waiting beside the car. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain light-blue short-sleeve collared shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August morning in the lot, warm low light, the taxi in the same parking space in the front row. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (40.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She bows and holds out the key; he looks at her kindly and has not taken it yet. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, she still holds the key out in her open hands. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 41번 · 영상 · 6초(말 5.1초) · August morning

- 대사: "길 막혔지?" 기사님은 그 말만 하고 웃으며 열쇠를 받아 가셨어요.
- 화면: 앞 기사가 웃으며 열쇠를 받음
- 날: 8월 인천 손님 태운 날
- 끝: 42번으로 장면이 바뀜
- 붙일 그림: C1g 서진 흰 반팔 셔츠, C2b 맞교대 기사 하늘색 반팔 셔츠, C4 차고지, C8 쏘나타 외부, 앞 컷 40.png
- 이어지는 묶음: 8월 아침 교대 (40.png을 함께 붙인다)

시작 그림 (41.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium close-up on Mr. Park at eye level. Scene: Mr. Park, with a warm smile, reaches for the car key that Seo-jin is holding out; Seo-jin's shoulder is at the left edge of the picture. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain white short-sleeve collared shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain light-blue short-sleeve collared shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same August morning in the lot, warm low light, the taxi in the same parking space in the front row. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (41.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He takes the key, waves one hand as if to say it is fine, and turns to the car. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 42번 · 영상 · 6초(말 5.3초) · August night

- 대사: 그리고 다시 8월의 마지막 사흘, 교대 시간까지 꽉 채워 달렸어요.
- 화면: 8월 밤, 네온이 흐르는 도심을 달리는 택시
- 날: 8월 사흘 남은 밤(오프닝)
- 끝: 43번으로 장면이 바뀜
- 붙일 그림: C1h 서진 연회색 반팔 티, C3 쏘나타 실내, 앞 컷 01.png
- 이어지는 묶음: 8월 밤 도심(오프닝) (01.png을 함께 붙인다)

시작 그림 (42.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: in the middle of the rear seat looking forward; the driver is on the LEFT side of the picture, seen from behind and slightly from the right; the empty front passenger seat is on the RIGHT. Scene: Seen from the rear seat, Seo-jin drives through a glowing downtown at night, both hands on the wheel, eyes on the road. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain light-gray short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same wide downtown Seoul avenue on the same August night: pink and blue neon shop signs with blurred unreadable letters on tall buildings, dry road, light traffic. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (42.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. City lights stream past; she keeps her eyes on the road. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 43번 · 영상 · 6초(말 5.3초) · August night

- 대사: 그 마지막 밤, 뒷자리에서는 길을 돌아간다며 욕까지 날아왔어요.
- 화면: 8월 밤, 뒷자리 남자 손님이 창 쪽으로 손을 휘두르며 투덜거림, 기사는 앞만 봄
- 날: 8월 마지막 밤
- 끝: 44번으로 이어짐: 손님이 조용해짐 → 내린 뒤 빈 뒷자리
- 붙일 그림: C1m 서진 흰·남색 줄무늬 반팔 티, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 8월 마지막 밤 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (43.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up. Scene: Seo-jin drives with both hands on the wheel, eyes on the road, jaw tight. In the rear seat behind her a middle-aged Korean man with short black hair, wearing a white short-sleeve dress shirt and dark gray trousers frowns and waves one hand toward the window; he does not touch her. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted white short-sleeve cotton T-shirt with thin navy stripes, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same August night on a wide downtown Seoul avenue: pink and blue neon shop signs with blurred unreadable letters, dry road. Her seatbelt is fastened. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (43.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He frowns and waves his hand with his lips closed; she keeps looking ahead and drives on steadily. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the man falls silent and looks out of the window while she keeps driving. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 44번 · 말 · 6초(말 5.5초) · August night

- 대사: 저는 한마디도 대꾸하지 않고, 목적지까지 조용히 모셔다드렸어요.
- 화면: 8월 밤, 길가에 세운 택시 운전석
- 날: 8월 마지막 밤
- 끝: 46번으로 장면이 바뀜
- 붙일 그림: C1m 서진 흰·남색 줄무늬 반팔 티, C3 쏘나타 실내, 앞 컷 43.png
- 이어지는 묶음: 8월 마지막 밤 (43.png을 함께 붙인다)

시작 그림 (44.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at the curb, the rear seat empty because the man in the white shirt has already got out. Seo-jin looks at the camera, calm but tired. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted white short-sleeve cotton T-shirt with thin navy stripes, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same August night on a wide downtown Seoul avenue: pink and blue neon shop signs with blurred unreadable letters, dry road. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: August 2026, dense green trees, hot humid summer air, people wear short sleeves. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (44.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks quietly to the camera. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, a little tired and quiet, lips matching the words: "저는 한마디도 대꾸하지 않고, 목적지까지 조용히 모셔다드렸어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 46번 · 말 · 6초(말 4.9초) · early September morning

- 대사: 그달에 받은 월급은 성과급 한 푼 없이, 고정급이 전부였어요.
- 화면: 8월분 월급날(9월 초, 아직 더움) 아침, 차고지에 세운 택시 운전석
- 날: 8월분 월급날(9월 초, 아직 더움)
- 끝: 47번으로 장면이 바뀜
- 붙일 그림: C1i 서진 연두색 반팔 티, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부

시작 그림 (46.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot in early light. Seo-jin looks at the camera with tired eyes and a small bitter smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain pale-green short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: early September 2026, trees still full and green, late-summer heat, people still wear short sleeves. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (46.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera, then looks down. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, a little tired and quiet, lips matching the words: "그달에 받은 월급은 성과급 한 푼 없이, 고정급이 전부였어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 47번 · 영상 · 6초(말 5.3초) · early September evening

- 대사: 월세와 생활비를 내고 나니, 통장에는 잔액이 거의 남지 않았어요.
- 화면: 저녁, 작은 원룸 식탁에서 노트에 적어 보는 모습(숫자 흐리게)
- 날: 8월분 월급날(9월 초, 아직 더움)
- 끝: 48번으로 장면이 바뀜
- 붙일 그림: C1i 서진 연두색 반팔 티, C7 원룸

시작 그림 (47.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Over-the-shoulder close shot from slightly above. Scene: At the small table of her studio apartment, Seo-jin writes in a plain notebook with a pen, elbow on the table; the writing is blurred. A lamp lights the table. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain pale-green short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. ROOM LAYOUT (match the attached apartment image): a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right. SEASON: early September 2026, trees still full and green, late-summer heat, people still wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (47.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She writes, stops, and rubs her forehead. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 48번 · 말 · 6초(말 4.9초) · early September evening

- 대사: 한 번만 더 놓치면 끝이라, 차라리 먼저 그만둘까 생각했어요.
- 화면: 저녁 차고지, 빈 주차 자리에서 교대할 차를 기다리며
- 날: 월급날 며칠 뒤
- 끝: 49번으로 이어짐: 불빛에 고개를 돌림 → 기사가 차를 대고 내려 있음
- 붙일 그림: C1f 서진 남색 반팔 티, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 9월 초 저녁 차고지 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (48.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture, the empty parking space is on the left. Scene: Seo-jin stands waiting beside one empty parking space in the front row of the company lot, arms folded, other parked taxis behind her, looking at the ground and then at the camera. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same early September evening in the lot, white floodlights on, the same front-row parking space. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: early September 2026, trees still full and green, late-summer heat, people still wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (48.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She raises her eyes to the camera and speaks quietly. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, a little tired and quiet, lips matching the words: "한 번만 더 놓치면 끝이라, 차라리 먼저 그만둘까 생각했어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, headlights sweep across her and she turns her head toward an arriving car. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 49번 · 영상 · 6초(말 5.1초) · early September evening

- 대사: 그때 기사님이 말했어요. "금요일은 내가 한 시간 일찍 들어올게."
- 화면: 저녁 차고지, 앞 기사가 차를 대고 내려 말을 건넴
- 날: 월급날 며칠 뒤
- 끝: 50번으로 장면이 바뀜
- 붙일 그림: C1f 서진 남색 반팔 티, C2c 맞교대 기사 회색 반팔 카라티, C4 차고지, C8 쏘나타 외부, 앞 컷 48.png
- 이어지는 묶음: 9월 초 저녁 차고지 (48.png을 함께 붙인다)

시작 그림 (49.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium close-up on Mr. Park at eye level. Scene: Mr. Park has just parked the taxi in the front-row space, stands beside its open driver's door and raises one finger to Seo-jin with a kind, closed-mouth smile; Seo-jin looks surprised. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted plain navy short-sleeve cotton T-shirt, straight black trousers, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain gray short-sleeve polo shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same early September evening in the lot, white floodlights on, the same front-row parking space. SEASON: early September 2026, trees still full and green, late-summer heat, people still wear short sleeves. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (49.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. He raises one finger and nods kindly with his lips closed; she smiles in surprise. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 50번 · 영상 · 6초(말 4.9초) · September evening

- 대사: 덕분에 금요일 퇴근 시간 손님을 처음부터 태울 수 있었어요.
- 화면: 9월 금요일 저녁, 퇴근 인파 앞에서 손님을 태우는 택시
- 날: 9월 금요일
- 끝: 51번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (50.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: Friday rush hour in a Seoul office district: people in work clothes come out of buildings and one office worker opens the rear right door of the taxi stopped at the curb. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: September 2026, green trees just starting to turn, mild air, people wear long-sleeve shirts. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (50.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The office worker gets in and closes the door; the crowd keeps walking. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 51번 · 영상 · 6초(말 5.1초) · September morning

- 대사: 저도 그날 이후로는, 교대 시간만큼은 단 한 번도 늦지 않았어요.
- 화면: 9월 아침 차고지, 먼저 도착해 기다리다가 웃으며 열쇠를 건네는 서진
- 날: 9월 아침 교대날
- 끝: 53번으로 장면이 바뀜
- 붙일 그림: C1e 서진 하늘색 긴팔 셔츠, C2e 맞교대 기사 남색 얇은 점퍼, C4 차고지, C8 쏘나타 외부

시작 그림 (51.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the company lot, Seo-jin stands beside the parked taxi, already waiting, and hands the car key to Mr. Park with a bright smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a neat well-fitted light-blue cotton long-sleeve shirt with the sleeves neatly rolled up to the elbows, straight blue jeans, white sneakers. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a plain navy light zip-up jacket over a white polo shirt, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: September 2026, green trees just starting to turn, mild air, people wear long-sleeve shirts. Time: early morning, soft low light. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (51.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She hands over the key; he laughs and takes it. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 53번 · 영상 · 6초(말 5.5초) · October daytime

- 대사: 10월에는 단풍 보러 나온 손님을 따라, 아침부터 공원 길을 돌았어요.
- 화면: 10월 낮, 은행잎 길을 달리는 택시
- 날: 10월 단풍 길
- 끝: 54번으로 장면이 바뀜
- 붙일 그림: C8 쏘나타 외부

시작 그림 (53.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car's left side. Scene: The taxi drives in the right-hand lane along a street of golden ginkgo trees; people walk on both sidewalks. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (53.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Leaves drift down as the taxi passes. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 54번 · 영상 · 8초(말 6.9초) · October night

- 대사: 밤늦게 혼자 탄 여자 손님은 내리면서, "기사님이라 마음 놓고 왔어요"라고 인사했어요.
- 화면: 10월 밤, 혼자 탄 여성 손님이 집 앞에서 내리며 인사
- 날: 10월 밤 근무날
- 끝: 55번으로 이어짐: 손님이 떠남 → 빈 뒷자리, 서진 혼자
- 붙일 그림: C1j 서진 베이지 점퍼 + 갈색 니트, C3 쏘나타 실내, C8 쏘나타 외부
- 이어지는 묶음: 10월 밤 주택가 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (54.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot. Scene: On a quiet residential street, a woman in her 20s in a beige coat has just got out and stands by the driver's left window, bowing thanks to Seo-jin, who sits in the driver's seat. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same quiet residential street: low brick houses, one warm streetlight, yellow leaves on the ground. Her seatbelt is fastened. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (54.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. The woman smiles and bows; Seo-jin nods back warmly. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the woman walks away toward her house. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 55번 · 말 · 6초(말 5.5초) · October night

- 대사: 욕을 듣던 밤도 있었는데, 그 한마디 덕분에 며칠을 힘내서 달렸어요.
- 화면: 10월 밤, 길가에 세운 택시 운전석
- 날: 10월 밤 근무날
- 끝: 56번으로 장면이 바뀜
- 붙일 그림: C1j 서진 베이지 점퍼 + 갈색 니트, C3 쏘나타 실내, 앞 컷 54.png
- 이어지는 묶음: 10월 밤 주택가 (54.png을 함께 붙인다)

시작 그림 (55.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked at a quiet curb, the rear seat empty. Seo-jin faces the camera with a soft, moved smile. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a light beige zip-up jacket worn open over a brown fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, white sneakers. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CONTINUITY: the same quiet residential street: low brick houses, one warm streetlight, yellow leaves on the ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: October 2026, yellow ginkgo leaves, cool autumn air, people wear light coats. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (55.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera warmly. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "욕을 듣던 밤도 있었는데, 그 한마디 덕분에 며칠을 힘내서 달렸어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 56번 · 영상 · 6초(말 5.5초) · December night

- 대사: 11월도 넘기고, 12월에는 송년회 손님이 새벽까지 이어졌어요.
- 화면: 12월 비 오는 밤, 와이퍼 너머로 손 드는 사람들
- 날: 12월 송년회 밤
- 끝: 59번으로 장면이 바뀜
- 붙일 그림: C3 쏘나타 실내

시작 그림 (56.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the middle of the front seats looking straight ahead through the windshield; the steering wheel is at the LEFT edge of the picture. Traffic keeps to the right, the yellow center line is on the left. Scene: Seen from inside the taxi through the wet windshield: a rainy downtown street full of year-end lights, several people at the curb raising a hand for a taxi. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: night, dark sky, streetlights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (56.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Wipers sweep; people under umbrellas raise their hands. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 59번 · 영상 · 6초(말 4.9초) · December daytime

- 대사: 그리고 12월 마지막 주, 저는 새 계약서에 이름을 적었어요.
- 화면: 12월 마지막 주 낮 사무실, 새 계약서에 이름을 적는 손과 얼굴(글자 흐리게)
- 날: 재계약한 날(12월 마지막 주)
- 끝: 60번으로 장면이 바뀜
- 붙일 그림: C1k 서진 검은 롱패딩 + 자주색 니트, C5 사무실

시작 그림 (59.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: At the table in the company office, Seo-jin signs a printed contract with a pen; the text is blurred. A female clerk in her 40s sits across from her. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a burgundy fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. OFFICE LAYOUT (match the attached office image): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (59.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She signs, puts the pen down and lets out a long breath with a relieved smile. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the movement settles into a calm, steady moment. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 60번 · 말 · 6초(말 5.1초) · December dawn

- 대사: 1년 매출 6,000만 원에서, 제 연봉은 2,800만 원쯤이었어요.
- 화면: 12월 새벽, 한강이 보이는 길가에 세운 택시 옆
- 날: 12월 마지막 날
- 끝: 62번으로 장면이 바뀜
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C8 쏘나타 외부, 앞 컷 07.png
- 이어지는 묶음: 한강 길가 (07.png을 함께 붙인다)

시작 그림 (60.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left. Scene: Seo-jin stands beside the parked taxi at the riverside curb, the Han River and a long bridge behind her in pale dawn light, hands in her coat pockets. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Take the people, clothes and season only from this text. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. CONTINUITY: the same riverside curb: a low gray metal railing, the wide Han River behind it, one long concrete bridge with a row of lights on the far left. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: dawn before sunrise, pale blue sky. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (60.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She looks at the camera, speaks, and gives a small nod. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, steady and honest, lips matching the words: "1년 매출 6,000만 원에서, 제 연봉은 2,800만 원쯤이었어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 62번 · 영상 · 6초(말 5.5초) · December daytime

- 대사: 나머지는 회사가 차를 사고, 보험을 들고, 가스를 채우는 데 들어가요.
- 화면: 12월 낮 차고지, 세차기를 지나는 택시와 가스를 채우는 택시
- 날: 12월 마지막 날
- 끝: 63번으로 이어짐: 차가 자리에 섬 → 세운 차 안
- 붙일 그림: C4 차고지, C8 쏘나타 외부

시작 그림 (62.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Slow, high wide shot over the lot. Scene: In the company lot one taxi rolls out of a small drive-through car wash while another stands at a gas pump with the nozzle connected; the drivers are too far away to recognize. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (62.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. Water drips from the washed taxi as it rolls forward. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, the washed taxi rolls to a stop in the front row. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 63번 · 말 · 6초(말 5.5초) · December daytime

- 대사: 사납금은 0원이어도, 기준금은 1년 내내 옆자리에 타고 있었어요.
- 화면: 12월 낮, 차고지에 세운 택시 운전석
- 날: 12월 마지막 날
- 끝: 64번으로 장면이 바뀜
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부

시작 그림 (63.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the company lot. Seo-jin sits in the driver's seat, turned to the camera; the front passenger seat beside her is empty. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred. Natural upper-body framing with her face as the focus. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: clear daylight, no sunset. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (63.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera, glances at the empty passenger seat, and smiles wryly. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, steady and honest, lips matching the words: "사납금은 0원이어도, 기준금은 1년 내내 옆자리에 타고 있었어요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 64번 · 영상 · 4초(말 3.0초) · December evening

- 대사: 내년에도 저는 이 열쇠를 이어받아요.
- 화면: 12월 저녁 차고지, 앞 기사에게 열쇠를 받아 운전석에 오름
- 날: 12월 마지막 날
- 끝: 65번으로 이어짐: 운전석에 앉음 → 운전석에서 말함
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C2d 맞교대 기사 카키색 패딩, C4 차고지, C8 쏘나타 외부
- 이어지는 묶음: 12월 저녁 교대 (이 묶음의 기준 컷, 먼저 만든다)

시작 그림 (64.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: Medium shot at eye level, slightly from the side. Scene: In the lit company lot, Mr. Park hands the car key to Seo-jin beside the open driver's door; both wear winter coats. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Mr. Park is exactly the man in the attached older man character sheet: a Korean man in his 60s, thinning white hair, no glasses, wearing exactly a hip-length khaki padded coat zipped up, dark gray trousers, black shoes. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. Place: Seoul, South Korea, 2026. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (64.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She takes the key, bows, and turns toward the open driver's door. Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. In the last second, she sits down in the driver's seat and closes the door. Ambient sound only, no speech, no music. No subtitles or on-screen text.
```

### 65번 · 말 · 8초(말 6.9초) · December evening

- 대사: 차 걱정은 없지만 기준금 걱정은 있는 연봉 2,800만 원, 여러분이라면 하시겠어요?
- 화면: 12월 저녁, 차고지에 세운 택시 운전석
- 날: 12월 마지막 날
- 끝: 66번으로 이어짐: 미소 → 같은 표정으로 마지막 인사
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 64.png
- 이어지는 묶음: 12월 저녁 교대 (64.png을 함께 붙인다)

시작 그림 (65.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up. Scene: The taxi is parked in the lit company lot. Seo-jin sits in the driver's seat with her seatbelt on and looks straight at the camera. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (65.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and tilts her head slightly at the end. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "차 걱정은 없지만 기준금 걱정은 있는 연봉 2,800만 원, 여러분이라면 하시겠어요?" She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, she keeps looking at the camera with a small smile. Quiet ambient sound, no music. No subtitles or on-screen text.
```

### 66번 · 말 · 6초(말 4.9초) · December evening

- 대사: 다음 편에서도 우리 곁에 있는 직업의 1년을 정산해 볼게요.
- 화면: 12월 저녁, 차고지에 세운 택시 운전석
- 날: 12월 마지막 날
- 끝: 영상 끝
- 붙일 그림: C1l 서진 검은 롱패딩 + 회색 니트, C4 차고지, C3 쏘나타 실내, C8 쏘나타 외부, 앞 컷 64.png
- 이어지는 묶음: 12월 저녁 교대 (64.png을 함께 붙인다)

시작 그림 (66.png)
```
Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9. Camera: at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver. Medium close-up. Scene: The taxi is parked in the lit company lot. Seo-jin, seatbelt on, smiles at the camera, one hand on the wheel. Seo-jin is exactly the woman in the attached woman character sheet: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face, wearing exactly a knee-length black padded coat worn open over a light-gray fine-ribbed crew-neck knit sweater in a neat regular fit, straight black trousers, black ankle boots. Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition. The attached previous shot shows only the look of this place and its light; take the framing from this text. Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it. Place: Seoul, South Korea, 2026. CAR INTERIOR (match the attached car interior image, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car's LEFT side and the front passenger seat is on the RIGHT; one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console. CAR EXTERIOR (match the attached car exterior image, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body. LOT LAYOUT (match the attached taxi lot image): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground. CONTINUITY: the same December evening in the lot, white floodlights on, the taxi in the same parking space in the front row. Her seatbelt is fastened. LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred with glowing city lights. Natural upper-body framing with her face as the focus. SEASON: December 2026, bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground. Time: early evening after sunset, dark blue sky, lights on. No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.
```
영상 (66.mp4)
```
The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. She speaks to the camera and gives a small goodbye nod. The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, cheerful and lively, lips matching the words: "다음 편에서도 우리 곁에 있는 직업의 1년을 정산해 볼게요." She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. In the last second, the movement settles into a calm, steady moment. Quiet ambient sound, no music. No subtitles or on-screen text.
```

## 직접 만드는 패널 17개 (크레딧 0)

| 번호 | 대사 | 화면 |
|---|---|---|
| 4 | 8월이 오기 전에, 벌써 세 번을 놓쳤어요. | 동그라미 다섯 칸 가운데 세 칸이 빨갛게 참: 실패 3 / 5 (화면 자막: 재계약 조건은 가정) |
| 11 | 차 가격과 보험료, 가스비와 세차비는 모두 회사가 내요. | 회사가 내는 것: 차 가격 · 보험료 · 가스비 · 세차비 |
| 13 | 사납금은 법으로 금지돼서, 지금은 0원이에요. | 날마다 내던 사납금 → 0원 (화면 자막: 2020년부터 법으로 금지) |
| 15 | 기준금을 넘긴 달에는, 넘긴 금액의 60%가 성과급으로 붙어요. | 월 매출이 480만 원을 넘으면: 고정급 + 넘긴 금액의 60% (화면 자막: 가정, 회사마다 다름) |
| 16 | 못 채운 달은 고정급만 나오고, 그렇게 다섯 번이면 끝이에요. | 못 채운 달 = 고정급만 · 빈 동그라미 다섯 칸 (화면 자막: 재계약 조건은 가정) |
| 19 | 1월 매출은 430만 원, 첫 번째 실패였어요. | 1월 매출 430만 원 / 기준금 480만 원 · 실패 1 / 5 |
| 21 | 2월은 440만 원, 두 번째 실패였어요. | 2월 매출 440만 원 / 기준금 480만 원 · 실패 2 / 5 |
| 26 | 3월 매출은 520만 원, 처음으로 기준금을 넘겼어요. | 3월 매출 520만 원 / 기준금 480만 원 · 성공 |
| 27 | 월급 명세서에는 성과급 24만 원이 찍혔어요. | 월급 명세서: 고정급 / 성과급 24만 원 |
| 30 | 기준금까지 6만 원이 모자랐고, 교대 시간은 다가오고 있었어요. | 6월 마지막 날: 기준금까지 6만 원 |
| 34 | 6월 매출은 480만 원, 기준금에 딱 닿았어요. | 6월 매출 480만 원 / 기준금 480만 원 · 성공 |
| 36 | 7월은 40만 원이 모자라서, 세 번째 실패였어요. | 7월 매출 440만 원 / 기준금 480만 원 · 실패 3 / 5 |
| 45 | 그래도 30만 원이 모자랐어요. 네 번째 실패였어요. | 8월 매출 450만 원 / 기준금 480만 원 · 실패 4 / 5 |
| 52 | 9월 매출은 520만 원, 실패는 네 번에서 멈췄어요. | 9월 매출 520만 원 / 기준금 480만 원 · 성공 · 실패는 그대로 4 / 5 |
| 57 | 12월에는 성과급만 96만 원이 붙었어요. | 12월 매출 640만 원 → 넘긴 160만 원 × 60% = 성과급 96만 원 |
| 58 | 못 채운 달은 네 번, 다섯 번째는 오지 않았어요. | 열두 달 막대: 430·440·520·500·520·480·440·450·520·520·540·640 + 기준금 선 480 (화면 자막: 예시 계산) |
| 61 | 제가 번 돈의 절반이 안 돼요. | 고정급 약 2,588만 + 성과급 240만 = 연봉 약 2,828만 원 · 매출의 47% (화면 자막: 세전, 수당 제외, 가정) |
