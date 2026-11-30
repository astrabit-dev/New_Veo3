> **"같은 사람이 계속 나오는 영상"을 만드는 가장 확실한 방법은 설명이 아니라 사진입니다.**

## 무엇이 달라졌나

Veo 3.1 시절에는 참조 이미지가 최대 3장이었습니다. Omni 1.2 Flash는 최대 6장을 받습니다. 구성 규칙은 다음과 같습니다.

- 캐릭터 1명당 최대 3장
- 캐릭터는 최대 2명
- 나머지는 제품, 의상, 배경, 소품에 씁니다
- 얼굴, 의상, 패키지 글자, 브랜드 색이 카메라 각도가 바뀌어도 유지됩니다

## 참조 세트 설계 예시

### 1인 캐릭터 영상

| 장 | 무엇을 | 팁 |
| --- | --- | --- |
| 1 | 정면 얼굴 클로즈업 | 눈과 입이 잘 보이게 |
| 2 | 3/4 측면 상반신 | 실제 영상에서 가장 많이 쓰일 각도 |
| 3 | 전신 | 의상과 비율 고정 |
| 4 | 소품(가방, 컵) | 선택 |
| 5 | 배경 | 선택 |
| 6 | 색 레퍼런스(무드보드) | 선택 |

### 제품 광고

| 장 | 무엇을 |
| --- | --- |
| 1~2 | 제품 정면·측면 (라벨 글자가 읽히는 해상도) |
| 3 | 제품을 든 손 또는 사용 장면 |
| 4 | 패키지 박스 |
| 5 | 브랜드 컬러가 담긴 배경 |
| 6 | 로고 파일 |

## 좋은 참조 이미지의 조건

1. **해상도가 높을수록 좋습니다.** 공식 문서는 이미지-투-비디오에서 고해상도 이미지를 쓰라고 권합니다.
2. **얼굴이 가려지지 않아야 합니다.** 마스크, 선글라스, 손으로 가린 얼굴은 재현이 흔들립니다.
3. **조명이 고르게 들어와야 합니다.** 한쪽만 강하게 빛나는 사진은 영상에서도 그 그림자가 따라옵니다.
4. **글자가 선명해야 합니다.** 라벨을 유지하려면 라벨이 정면으로, 크게 찍혀 있어야 합니다.
5. **배경이 단순한 편이 좋습니다.** 배경까지 복잡하면 의도하지 않은 요소가 영상에 섞입니다.

## 참조 이미지를 쓰는 프롬프트 문장

참조 이미지를 넣는 것만으로는 부족합니다. **어떤 역할인지** 문장으로 알려 주세요.

- `The person in the reference images walks into the frame and sits down.`
- `Keep the face, hairstyle, and jacket exactly as in the reference images.`
- `The product label must match the reference image exactly.`
- `Use the third reference image only as a background.`
- `The person shown in the reference image enters the scene.` (연장할 때)

## 일관성 유지 4단계

1. **캐릭터 시트를 먼저 만듭니다.** 같은 인물을 정면·측면·전신으로 3장 준비합니다. AI로 만들었다면 같은 세션에서 뽑아 얼굴이 흔들리지 않게 합니다.
2. **첫 컷을 기준 컷으로 정합니다.** 가장 잘 나온 한 컷을 저장하고, 이후 모든 컷에 그 컷의 마지막 프레임을 첫 프레임으로 넣습니다.
3. **의상과 소품을 고정합니다.** 컷마다 옷이 바뀌면 관객은 다른 사람으로 인식합니다. 참조 이미지에 의상 사진을 반드시 포함하세요.
4. **색보정은 마지막에 합니다.** 컷마다 색이 다르면 편집기에서 통일합니다. 생성 단계에서 색을 다 맞추려 하면 비용이 급격히 늘어납니다.

## 자주 하는 실수

| 실수 | 결과 | 해결 |
| --- | --- | --- |
| 참조 이미지를 6장 꽉 채움 | 모델이 우선순위를 잃음 | 핵심 3장만 쓰고 나머지는 비움 |
| 서로 다른 조명의 사진을 섞음 | 얼굴이 컷마다 달라짐 | 같은 촬영 세션의 사진 사용 |
| 참조에 없는 소품을 프롬프트로 추가 | 소품이 사라지거나 형태가 흔들림 | 소품도 참조 이미지에 포함 |
| 11초 이상에서 참조 영상 여러 개 요청 | 오류 또는 무시 | 10초 이하로 나눠 생성 |

## 상업 작업에서의 주의

- 실존 인물의 사진을 참조로 쓰는 것은 **초상권** 문제입니다. 본인 동의 없이 광고에 쓰지 마세요. 82장의 딥페이크 규제 설명과 같은 원칙입니다.
- 유명 브랜드 로고가 담긴 참조 이미지는 상표 문제가 됩니다. 실제 납품물에는 자체 제작 로고를 쓰세요.
- 아동 이미지는 특별히 조심해야 합니다. 공식 정책상 제한되는 경우가 많습니다(98장).

### 참고한 공식 문서

- Gemini API — Subject reference / Image to video (최대 6장, 캐릭터당 3장): https://aistudio.google.com/docs/omni
- Google Cloud — Generate videos from references (Gemini Omni 참조 이미지·영상 지원 범위): [Google Cloud — 참조 이미지로 영상 생성](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references)
- Google Blog — Gemini Omni 1.2 Flash (reference adherence 개선): [Google Blog — Gemini Omni 1.2 Flash 소개](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
