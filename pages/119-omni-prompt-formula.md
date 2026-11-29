# 119. Gemini Omni 프롬프트 공식 — 공식 가이드의 6요소

> **이 책의 8요소 공식은 창작자의 언어였습니다. 이 장은 Google이 공식 문서에 적어 둔 구조를 그대로 옮겨, 둘을 하나로 합칩니다.**

---

## 공식 문서가 말하는 프롬프트의 해부

Google Cloud의 영상 생성 프롬프트 가이드는 프롬프트를 다음 요소로 나눕니다.

| 요소 | 질문 | 예시 |
| --- | --- | --- |
| 주체(Subject) | 누가, 무엇이 중심인가 | 은색 머리카락의 40대 여성, 손에 든 세라믹 머그 |
| 행동(Action) | 무엇을 하는가 | 천천히 걸으며 머그를 들어 올린다, 김이 피어오른다 |
| 장면·맥락(Scene) | 어디서, 언제 | 비 온 뒤 새벽 골목, 젖은 아스팔트에 반사된 가로등 |
| 스타일·미학(Style) | 어떤 느낌인가 | 시네마틱, 따뜻한 색온도, 얕은 심도, 35mm 필름 그레인 |
| 오디오(Audio) | 어떤 소리인가 | 잔잔한 피아노, 멀리서 개 짖는 소리, 대사 없음 |
| 네거티브(Negative) | 무엇이 없어야 하는가 | 자막, 로고, 워터마크, 추가 인물 |

Google DeepMind의 Omni 프롬프트 가이드는 여기에 다섯 가지 질문을 더합니다.

- **프레이밍** — 와이드, 미디엄, 클로즈업 중 무엇인가. 카메라가 부드럽게 흐르는가, 갑자기 달려가는가.
- **스타일** — 사실적인가, 영화적인가. 접지된가, 웅장한가.
- **조명** — 빛이 어디서 오는가. 햇빛, 가로등, 화면 밖 광원. 선명한가, 따뜻한가, 몽환적인가.
- **장소** — 어떤 배경인가. 모든 디테일을 다 쓰지 않아도 Omni가 의도를 따라 채웁니다.
- **행동** — 누가 무엇을 하며 어떻게 상호작용하는가.

## 6요소를 한 문단으로 합치는 법

공식 문서는 요소를 전부 넣으라고 하지 않습니다. 필요한 것만 쓰되, **문장을 나누어 쓰는 것**을 권합니다. 특히 오디오는 별도 문장으로 쓰는 편이 정확합니다.

```
A woman in her forties with silver-streaked hair walks slowly through a rain-soaked alley at dawn,
holding a ceramic mug. Steam rises from the mug.
Shot as a medium tracking shot with shallow depth of field. Cinematic, warm color temperature, 35mm film grain.
Sound design: quiet piano, distant dog bark, footsteps on wet asphalt. No dialogue.
No on-screen text, no logos.
```

이 문장은 다음처럼 구성되어 있습니다.

1. 주체 + 행동 (두 문장)
2. 프레이밍 + 스타일
3. 오디오(별도 문장)
4. 네거티브

## 이 책의 8요소와 연결하기

| 이 책의 8요소 | 공식 6요소에서의 자리 |
| --- | --- |
| 캐릭터(Character) | 주체 |
| 행동(Action) | 행동 |
| 카메라 앵글(Camera Angle) | 프레이밍 |
| 조명(Lighting) | 장면 + 스타일 |
| 장르·스타일(Genre/Style) | 스타일·미학 |
| 모션(Motion) | 행동 + 프레이밍 |
| 환경(Environment) | 장면·맥락 |
| 색상 팔레트(Color Palette) | 스타일·미학 |

즉 8요소는 6요소를 더 잘게 쪼갠 것입니다. 둘 다 외울 필요는 없습니다. 초안을 쓸 때는 8요소로 생각하고, 실제 문장으로 옮길 때 6요소 순서로 정리하면 됩니다.

## 한 장면으로 고정하는 문장

Omni는 기본적으로 여러 컷을 섞어 이야기를 만듭니다. 한 컷으로 유지하고 싶을 때는 공식 문서가 제시한 표현을 그대로 씁니다.

- `In a single unbroken scene`
- `In a single continuous shot`
- `No scene cuts`
- `a continuous handheld shot of ...`

DeepMind 가이드는 여기에 `one continuous shot`, `oner`, `static`, `locked off`도 예로 듭니다.

## 네거티브 프롬프트는 이렇게 씁니다

공식 문서의 권고는 분명합니다.

- 권장하지 않음: `no walls`, `don't show walls`처럼 지시문 형태
- 권장: `wall, frame`처럼 **없애고 싶은 요소를 명사로 나열**

다만 Gemini API 문서의 Omni 프롬프트 팁에서는 `No dialogue`, `No embellishments`, `No extra sound effects` 같은 짧은 부정문도 예로 씁니다. 실무 기준으로는 이렇게 정리하면 됩니다.

- 요소를 나열해 배제: `subtitles, logos, watermark, extra people`
- 소리·연출을 끄기: `No dialogue`, `No music`

## 메타 프롬프팅 — 연출 원칙을 지시하기

Omni는 장면 묘사뿐 아니라 **연출 태도**도 지시받습니다. 공식 문서의 예입니다.

- `Consider micro-detail, expression and timing to create a very rich, detailed but entirely natural scene.`
- `Be extremely detailed in your descriptions of characters and environments. Apply costume design principles to characters.`
- `Include plenty of appropriate detail in the background elements to make the scene feel realistic and natural.`

한국어로 작업할 때는 이런 문장을 프롬프트 끝에 붙여도 됩니다. 다만 모델이 영어 지시에 더 안정적인 경우가 많으니, 장면 묘사는 한국어로, 연출 지시는 영어로 섞는 방식도 실용적입니다(31장 참고).

## 시간을 지정하는 법

특정 초에 사건을 일으키고 싶을 때는 자연어로 쓰면 됩니다.

- `After 3 seconds, a woman enters the scene.`
- `At 5s the chorus starts in the background audio.`
- `Every 2s cut to a new frame.`

시간 코드 형식도 지원합니다.

```
[0-5s] A person is walking down a quiet street
[5-10s] They stop and turn around toward a glowing doorway
[10-15s] They start running into the portal
```

## 초안을 다듬는 순서

1. 주체와 행동만으로 5초를 뽑습니다.
2. 구도가 맞으면 프레이밍과 스타일을 더해 다시 뽑습니다.
3. 소리를 별도 문장으로 지정합니다.
4. 마음에 안 드는 요소만 네거티브로 막습니다.
5. 남은 문제는 재생성이 아니라 편집 문장으로 고칩니다(120장).

---

### 참고한 공식 문서

- Google Cloud — Video generation prompt guide (프롬프트 해부: 주체·행동·장면·스타일·오디오·네거티브): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide
- Google DeepMind — How to create effective prompts with Gemini Omni: https://deepmind.google/models/gemini-omni/prompt-guide/
- Gemini API — Gemini Omni Flash prompt guide(단일 장면·네거티브·오디오·시간 지정·메타 프롬프팅): https://aistudio.google.com/docs/omni
- Gemini API — Prompt design strategies: https://ai.google.dev/gemini-api/docs/prompting-strategies
