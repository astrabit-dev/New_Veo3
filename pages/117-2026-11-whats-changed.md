> **이름만 바뀐 것이 아닙니다. 길이, 가격, 편집 방식, 프롬프트를 쓰는 방법이 함께 바뀌었습니다.**

## 한눈에 보는 변화

| 항목 | 2026년 3월 (Veo 3.1 기준) | 2026년 11월 (Gemini Omni 1.2 Flash) |
| --- | --- | --- |
| 모델 이름 | Veo 3.1 / Veo 3.1 Lite | Gemini Omni 1.2 Flash (`gemini-omni-1.2-flash`) |
| 기본 길이 | 8초 고정 | 기본 10초, 3~15초 1초 단위 지정 |
| 연장 | 클립 연장 기능 | 한 번에 3~10초, 누적 최대 30초 |
| 첫/끝 프레임 | 지원 | 지원 (3~10초 구간) |
| 참조 이미지 | 최대 3장 | 최대 6장 (캐릭터 1명당 3장, 최대 2명) |
| 편집 | 다시 생성 중심 | 대화형 다중 턴 편집 |
| 해상도 | 720p, 1080p/4K 업스케일 | 360p, 720p, 1080p, 4K (1080p·4K는 업스케일) |
| 가격 감각 | 크레딧 차감 | 720p 기준 초당 0.07달러 (1.1 대비 30% 인하) |
| 접속 지점 | Gemini, Flow 중심 | Gemini 앱, Flow, Vids, AI Studio, Vertex AI, Ads |

## 타임라인으로 보는 2026년

- **2026년 5월 19일** — Google이 Gemini Omni를 발표했습니다. "어떤 입력에서든 무엇이든 만드는 모델"의 첫 단계로, 영상부터 시작했습니다.
- **2026년 8월 27일** — `gemini-omni-1.1-flash`가 GA가 되면서 영상 연장, 첫/끝 프레임 보간, 해상도 지정(360p~4K)이 API에 들어왔습니다.
- **2026년 10월 22일** — Gemini API의 Veo 3.1 프리뷰 모델(`veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview`, `veo-3.1-lite-generate-preview`)이 종료되었습니다. 같은 시기 Veo 2.0, Veo 3.0 모델도 정리 대상으로 공지되었습니다.
- **2026년 11월 5일** — Gemini Omni 1.2 Flash가 GA가 되었습니다. 15초 생성, 대화형 편집, 참조 일관성 강화, 30% 가격 인하가 한 번에 들어왔습니다.
- **2026년 12월 3일** — `gemini-omni-1.1-flash`로 보내는 요청이 자동으로 1.2 Flash로 라우팅됩니다. 코드를 고치지 않아도 1.2 가격으로 처리됩니다.

## 독자가 실제로 겪는 변화 세 가지

### 1. "8초짜리 클립을 이어 붙인다"는 사고를 버립니다

8초 고정 시절에는 한 장면을 8초로 잘라 여러 개 만들고 편집기에서 붙였습니다. 지금은 한 번에 15초를 만들 수 있고, 부족하면 "이어서 계속"이라고 요청해 최대 30초까지 늘립니다. 장면을 나누는 기준이 "8초"가 아니라 "이야기의 호흡"으로 바뀝니다.

### 2. 다시 만들지 않고 고칩니다

예전에는 결과가 조금 마음에 안 들면 프롬프트를 고쳐 처음부터 다시 뽑았습니다. 지금은 "배경만 밤으로 바꿔줘. 나머지는 그대로"처럼 한 가지만 요청합니다. 이 방식이 싸고 빠른 이유는 118장과 120장에서 자세히 다룹니다.

### 3. 크레딧 표를 외우지 않아도 됩니다

Flow 안에서는 여전히 크레딧이 보이지만, API로 넘어가면 초당 가격과 토큰 가격으로 계산합니다. 720p 영상은 초당 0.07달러, 영상 출력은 100만 토큰당 12달러가 기준입니다.

## 기존 본문을 읽을 때의 주의

- 04장(Veo 3 vs Veo 2), 04b장(Veo 3.1), 17장(해상도), 18장(클립 길이), 74장(Fast vs High Quality)은 **2026년 상반기 기준의 설명**입니다. 원리는 유효하지만 모델 이름과 수치는 118장의 표를 우선하세요.
- 32~41장의 8요소 프롬프트 공식은 여전히 쓸 수 있습니다. 다만 공식 문서가 쓰는 6요소 구조(주체·행동·장면·스타일·오디오·네거티브)와 함께 쓰면 더 잘 맞습니다. 119장에서 두 구조를 연결합니다.
- 76장의 크레딧 절약 팁은 Flow 안에서만 유효합니다. API에서는 360p 초안 → 1080p 업스케일 흐름이 같은 역할을 합니다.

## 지금 바로 할 세 가지

1. Gemini 앱이나 Flow에 접속해 모델 선택 창에 Omni가 보이는지 확인합니다.
2. 기존에 쓰던 Veo 프롬프트 하나를 골라 119장의 6요소로 다시 써 봅니다.
3. 10초 한 장면을 만들고, 120장의 편집 문장으로 한 가지만 고쳐 봅니다.

### 참고한 공식 문서

- Google Blog — Gemini Omni 1.2 Flash 발표: [Google Blog — Gemini Omni 1.2 Flash 소개](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- Google Blog — Introducing Gemini Omni (2026-05-19): [Google Blog — Gemini Omni 모델 소개](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni/)
- Gemini API 릴리스 노트 — 2026년 8월 27일, 11월 5일 항목: https://aistudio.google.com/docs/changelog
- Gemini API — Generate videos with Veo 3.1 (Veo 3.1 프리뷰 종료 공지): https://aistudio.google.com/docs/veo
- Gemini 앱 — Gemini Omni 개요(Veo 대체 안내): https://gemini.google/overview/video-generation/
- Google DeepMind — Gemini Omni 모델 페이지: https://deepmind.google/models/gemini-omni/
