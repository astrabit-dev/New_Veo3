> **이 책의 모든 수치와 문장은 아래 문서에서 확인했습니다. 새 기능이 나오면 여기부터 확인하세요.**

## Google 공식

| 문서 | 무엇을 확인할 수 있나 | 주소 |
| --- | --- | --- |
| Google Blog — Gemini Omni 1.2 Flash | 15초·대화형 편집·가격 인하 발표 원문 | [Google Blog — Gemini Omni 1.2 Flash 소개](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) |
| Google Blog — Introducing Gemini Omni | Omni의 개념과 출시 배경 | [Google Blog — Gemini Omni 모델 소개](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni/) |
| Gemini API — Gemini Omni Flash 가이드 | 파라미터·예제 코드·프롬프트 팁 | https://aistudio.google.com/docs/omni |
| Gemini API — Video generation 개요 | 영상 생성 기능 전체 지도 | https://aistudio.google.com/docs/video |
| Gemini API — Veo 3.1 가이드 | Veo 계열 현황과 종료 일정 | https://aistudio.google.com/docs/veo |
| Gemini API — 릴리스 노트 | 날짜별 변경 이력 | https://aistudio.google.com/docs/changelog |
| Gemini API — Prompt design strategies | 범용 프롬프트 설계 원칙 | https://ai.google.dev/gemini-api/docs/prompting-strategies |
| Gemini API — 가격 | 모델별 단가 | https://aistudio.google.com/docs/pricing |
| Google DeepMind — Gemini Omni 모델 페이지 | 모델 개요 | https://deepmind.google/models/gemini-omni/ |
| Google DeepMind — Gemini Omni 프롬프트 가이드 | 프레이밍·스타일·조명·장소·행동 | https://deepmind.google/models/gemini-omni/prompt-guide/ |
| Google DeepMind — 모델 카드 | 한계·안전 정책 | https://deepmind.google/models/model-cards/gemini-omni-1-2-flash/ |
| Google Cloud — Video generation prompt guide | 프롬프트 6요소 해부 | [Google Cloud — 영상 생성 프롬프트 가이드](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide) |
| Google Cloud — Generate videos from references | 참조 이미지·영상 지원 범위 | [Google Cloud — 참조 이미지로 영상 생성](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references) |
| Gemini 앱 — Omni 개요 | Veo 대체 안내, 구독 등급별 기능 | https://gemini.google/overview/video-generation/ |

## GitHub 오픈소스 — 실패 기록과 어휘 사전

공식 문서가 규칙을 준다면, 아래 저장소들은 실제로 망한 사례와 어휘를 줍니다. 2026년 11월 29일 `gh search repos` 조회 기준이며, 별()과 라이선스는 계속 변합니다. 전문은 129장에서 다룹니다.

| 저장소 | | 라이선스 | 무엇을 얻나 |
| --- | --- | --- | --- |
| `Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt` | 140 | 라이선스 파일 있음 | Omni 1.2 Flash 실제 프롬프트 60여 개(편집·카메라·액션·스토리보드) |
| `pyang5166/gbro-collage-broll` | 2,051 | MIT | Omni Flash 첫/끝 프레임으로 조립 애니메이션 B-롤 |
| `GoogleCloudPlatform/genmedia-creative-studio` | 1,242 | Apache-2.0 | Google 공식 생성 미디어 데모 앱 |
| `Rylaispirit/cinematic-video-prompt-skill` | 212 | MIT | 샷·무빙·조명 사전 + 실전 실패 교훈 11개 |
| `CyberJ0605/cinematic-video-prompt-engineer-skill` | 156 | MIT | 조명 설계, 9:16 적응, 연기 지시 |
| `zhouwei713/fpv-immersive-video-prompting` | 96 | MIT | 경로 지정 FPV 원샷 프롬프트 |
| `sarpstar/seedance2.0-rehber` | 38 | MIT | 멀티샷 FORMAT 템플릿, 샷 수·길이 실측표 |
| `0xhughs/director-skills` | 25 | MIT | 실패 진단 체계, 개정 보고 형식 |
| `aicontentskills/ai-video-storyboard-skill` | 80 | 라이선스 없음 | 브리프 → 샷리스트 스토리보드 워크플로 |
| `cliprise/awesome-ai-ugc-video-prompts` | 57 | 라이선스 없음 | UGC 6단계·플랫폼별 훅·과장 금지 원칙 |
| `songguoxs/awesome-video-prompts` | 601 | 라이선스 없음 | Veo3/Kling/Hailuo 프롬프트 50케이스 |
| `geekjourneyx/awesome-ai-video-prompts` | 92 | MIT | 공식 가이드·커뮤니티 리소스 목록 |

**읽는 순서:** README(정체 파악) → `SKILL.md`(실제 지시문) → `references/`(어휘) → `examples/`(완성본) → 커밋 이력(2026년 갱신 여부).

**쓰는 규칙:** MIT·Apache-2.0·CC0은 자유 사용, "라이선스 없음"은 불명이므로 아이디어만 참고, 영화·게임·스튜디오 이름은 프롬프트에 넣지 않기(특징으로 번역해서 쓰기).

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

### 참고한 공식 문서

- 위 표의 모든 주소는 2026년 11월 29일 기준으로 접속을 확인했습니다.
- 가장 자주 바뀌는 문서: Gemini API 릴리스 노트(https://aistudio.google.com/docs/changelog), Gemini API 가격(https://aistudio.google.com/docs/pricing)
