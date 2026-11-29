# 128. 공식 문서·프롬프팅 가이드 총람

> **이 책의 모든 수치와 문장은 아래 문서에서 확인했습니다. 새 기능이 나오면 여기부터 확인하세요.**

---

## Google 공식

| 문서 | 무엇을 확인할 수 있나 | 주소 |
| --- | --- | --- |
| Google Blog — Gemini Omni 1.2 Flash | 15초·대화형 편집·가격 인하 발표 원문 | https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/ |
| Google Blog — Introducing Gemini Omni | Omni의 개념과 출시 배경 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni/ |
| Gemini API — Gemini Omni Flash 가이드 | 파라미터·예제 코드·프롬프트 팁 | https://aistudio.google.com/docs/omni |
| Gemini API — Video generation 개요 | 영상 생성 기능 전체 지도 | https://aistudio.google.com/docs/video |
| Gemini API — Veo 3.1 가이드 | Veo 계열 현황과 종료 일정 | https://aistudio.google.com/docs/veo |
| Gemini API — 릴리스 노트 | 날짜별 변경 이력 | https://aistudio.google.com/docs/changelog |
| Gemini API — Prompt design strategies | 범용 프롬프트 설계 원칙 | https://ai.google.dev/gemini-api/docs/prompting-strategies |
| Gemini API — 가격 | 모델별 단가 | https://aistudio.google.com/docs/pricing |
| Google DeepMind — Gemini Omni 모델 페이지 | 모델 개요 | https://deepmind.google/models/gemini-omni/ |
| Google DeepMind — Gemini Omni 프롬프트 가이드 | 프레이밍·스타일·조명·장소·행동 | https://deepmind.google/models/gemini-omni/prompt-guide/ |
| Google DeepMind — 모델 카드 | 한계·안전 정책 | https://deepmind.google/models/model-cards/gemini-omni-1-2-flash/ |
| Google Cloud — Video generation prompt guide | 프롬프트 6요소 해부 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide |
| Google Cloud — Generate videos from references | 참조 이미지·영상 지원 범위 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references |
| Gemini 앱 — Omni 개요 | Veo 대체 안내, 구독 등급별 기능 | https://gemini.google/overview/video-generation/ |

## 업데이트를 추적하는 방법

1. **릴리스 노트를 1순위로** — 모델 ID, 종료 일정, 파라미터 변경은 여기 가장 먼저 나옵니다.
2. **블로그 발표문으로 맥락 확인** — 숫자와 함께 "왜 바뀌었는지"가 나옵니다.
3. **모델 카드로 한계 확인** — 안 되는 것을 아는 것이 프롬프트보다 중요할 때가 있습니다.
4. **프롬프트 가이드를 분기마다 다시 읽기** — 표현 하나로 결과가 달라집니다.

## 이 책에서 인용한 공식 표현들

| 표현 | 출처 |
| --- | --- |
| "In a single unbroken scene" / "No scene cuts" | Gemini API — Omni 프롬프트 가이드 |
| "Keep everything else the same." | Gemini API — Omni 프롬프트 가이드 |
| "one continuous shot", "oner", "locked off" | Google DeepMind — Omni 프롬프트 가이드 |
| "No dialogue" / "No embellishments" | Gemini API — Omni 프롬프트 가이드 |
| 네거티브는 명사 나열(`wall, frame`) | Google Cloud — Video generation prompt guide |
| 360p 초안 → 1080p 업스케일 | Google Blog — Gemini Omni 1.2 Flash |

## 마지막으로

도구 이름은 또 바뀔 것입니다. 이 책이 가르치려는 것은 이름이 아니라 순서입니다.

1. 무엇을 보여 줄지 정한다 (주체·행동)
2. 어디서 어떻게 보여 줄지 정한다 (장면·스타일)
3. 무엇을 들려줄지 정한다 (오디오)
4. 무엇을 빼야 할지 정한다 (네거티브)
5. 만든 뒤에는 다시 만들지 않고 고친다

이 다섯 단계는 Veo에서 Omni로, 다시 다음 모델로 넘어가도 그대로 남습니다.

---

### 참고한 공식 문서

- 위 표의 모든 주소는 2026년 11월 29일 기준으로 접속을 확인했습니다.
- 가장 자주 바뀌는 문서: Gemini API 릴리스 노트(https://aistudio.google.com/docs/changelog), Gemini API 가격(https://aistudio.google.com/docs/pricing)
