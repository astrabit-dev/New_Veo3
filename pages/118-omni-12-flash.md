> **새 모델을 이해하는 가장 빠른 길은 "무엇을 넣고, 무엇이 나오고, 얼마인가"를 표로 정리하는 것입니다.**

## 한 줄 정의

Gemini Omni 1.2 Flash(`gemini-omni-1.2-flash`)는 텍스트, 이미지, 오디오, 영상을 입력으로 받아 **최대 15초의 영상과 네이티브 오디오를 동시에 생성**하고, 그 영상을 **대화로 이어서 편집·연장**할 수 있는 모델입니다. Google DeepMind는 이 모델을 "어떤 입력에서든 무엇이든 만들고 편집하는 모델을 향한 다음 단계"로 설명합니다.

공식 문서에서 Omni 1.2 Flash가 내세우는 강점은 세 가지입니다. 네이티브 멀티모달 입력, 대화형 편집과 연장, 참조 이미지를 이용한 캐릭터 일관성입니다.

![Gemini API 문서의 Gemini Omni Flash 개요](../assets/ss-03-omni-docs.png)

*가장 아래 안내문은 2026년 12월 3일부터 모든 API 요청이 Omni 1.2 Flash로 자동 라우팅되고 1.2 요금이 적용된다는 내용입니다.*

## 스펙 표

| 항목 | 내용 |
| --- | --- |
| 모델 ID | `gemini-omni-1.2-flash` |
| 입력 | 텍스트, 이미지, 오디오, 영상 |
| 출력 | 영상(mp4) + 네이티브 오디오 |
| 기본 길이 | 10초 |
| 지정 가능 길이 | 3초 ~ 15초 (1초 단위) |
| 연장 | 한 번에 3~10초, 누적 최대 30초 |
| 첫/끝 프레임 보간 | 3~10초 구간 |
| 참조 이미지 | 최대 6장 (캐릭터 1명당 최대 3장, 최대 2명) |
| 참조 영상 | 3~10초 영상은 최대 3개(각 3초 이내), 11~15초 영상은 1개 |
| 화면 비율 | 16:9(기본), 9:16 |
| 해상도 | 360p, 720p(기본), 1080p, 4K — 1080p와 4K는 업스케일 |
| 가격(720p) | 초당 0.07달러 |
| 영상 출력 토큰 가격 | 100만 토큰당 12달러 |
| 사용 가능 지점 | Gemini 앱, Google Flow, Google Vids, AI Studio, Vertex AI, Gemini API, Google Ads, YouTube, Google Workspace, Gemini Enterprise |

## 가격을 감각으로 바꾸기

- 8초 한 편(720p): 약 0.56달러
- 10초 한 편(720p): 약 0.70달러
- 15초 한 편(720p): 약 1.05달러
- 15초를 세 번 뽑아 그중 하나만 쓰면: 약 3.15달러

이 계산이 중요한 이유는 작업 순서를 바꾸기 때문입니다. 360p나 720p로 먼저 뽑아 구도를 확인하고, 마음에 드는 것만 1080p나 4K로 올리는 방식이 표준입니다. 공식 발표에서도 "360p나 720p로 빠르게 초안을 만들고, 세부는 재생성 대신 후속 편집으로 고친 뒤, 좋은 결과만 1080p·4K로 업스케일"하는 흐름을 권합니다.

## 무엇이 특히 강한가

1. **참조 고정** — 인물, 의상, 패키지 글자, 브랜드 색이 카메라 각도가 바뀌어도 유지됩니다. 제품 사진이나 캐릭터 시트를 그대로 영상으로 옮기는 작업이 쉬워졌습니다.
2. **대화형 편집** — 제품 교체, 배경·조명·날씨 변경, 화면 비율 전환을 15초 전체에 대해 이어서 요청할 수 있습니다.
3. **세계 지식** — 물리와 상식을 함께 이해해, 처음 보는 조합도 그럴듯하게 채웁니다.
4. **텍스트 렌더링** — 영상 안의 간판, 자막, 라벨 글자를 읽을 수 있게 그립니다(123장).

## 아직 약한 부분

Google이 공식 발표에서 직접 밝힌 개발 중 영역입니다.

- 빠른 스포츠 액션처럼 속도가 매우 빠른 동작
- 촬영 중 급격한 대본 변경
- 복잡한 물리 현상

또 하나, 모델 카드에는 **영상 편집 과정에서 사람의 말소리를 바꾸는 기능이 현재 제한**되어 있다고 적혀 있습니다. 타인의 목소리를 바꾸는 용도로는 기대하지 않는 편이 좋습니다.

## Veo 3.1과의 관계 정리

| 질문 | 답 |
| --- | --- |
| Veo 3.1은 없어졌나? | Gemini API의 Veo 3.1 프리뷰는 2026년 10월 22일 종료. Veo 3.1 GA 계열은 Gemini Enterprise Agent Platform 쪽에서 제공됩니다. |
| Gemini 앱에서는? | Veo가 Omni로 대체되었습니다. |
| 새 작업은 무엇으로? | `gemini-omni-1.2-flash`를 기준으로 잡습니다. |
| 기존 1.1 코드는? | 2026년 12월 3일부터 자동으로 1.2로 라우팅되고, 1.2 가격으로 과금됩니다. |

## 워터마크와 표시

생성된 영상에는 SynthID 워터마크가 들어갑니다. 21장에서 설명한 원칙이 그대로 적용됩니다. 편집을 거듭해도 표시는 유지되는 방향으로 설계되어 있으니, "워터마크를 없애는 방법"이 아니라 "표시가 있어도 되는 콘텐츠"를 설계하는 쪽이 오래 갑니다.

## 정리

- 길이: 3~15초, 연장하면 30초
- 가격: 720p 초당 0.07달러, 초안 → 업스케일
- 강점: 참조 고정, 대화형 편집, 텍스트 렌더링
- 약점: 빠른 동작, 급격한 대본 변경, 복잡한 물리

### 참고한 공식 문서

- Google Blog — Gemini Omni 1.2 Flash: Fast and cost-effective with longer clips (2026-11-05): [Google Blog — Gemini Omni 1.2 Flash 소개](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- Google DeepMind — Gemini Omni 1.2 Flash 모델 카드: https://deepmind.google/models/model-cards/gemini-omni-1-2-flash/
- Gemini API — Generate and edit videos with Gemini Omni Flash (스펙·파라미터·가격): https://aistudio.google.com/docs/omni
- Gemini API — Video generation 개요: https://aistudio.google.com/docs/video
- Gemini API 릴리스 노트: https://aistudio.google.com/docs/changelog
- Google Cloud — Generate videos from references: [Google Cloud — 참조 이미지로 영상 생성](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references)
