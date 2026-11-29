# 125. 어디서 무엇을 쓸까 — Gemini 앱·Flow·Vids·AI Studio·Ads

> **같은 Omni라도 들어가는 문에 따라 기능과 가격이 다릅니다. 목적에 맞는 문을 고르는 것이 첫 절약입니다.**

---

## 다섯 개의 문

| 지점 | 누구를 위한 곳 | 장점 | 제약 |
| --- | --- | --- | --- |
| Gemini 앱 | 일반 사용자 | 가장 빠르게 시작, 대화로 편집 | 15초 생성은 Google AI Ultra 구독자 중심 |
| Google Flow | 영상 제작자 | 장면 구성·프로젝트 관리·Flow TV | 크레딧 소모, 학습 곡선 |
| Google Vids | 업무·문서형 영상 | Google 계정/Workspace로 15초 클립 추가 비용 없이 | 편집 자유도는 낮음 |
| AI Studio / Gemini API | 개발자·자동화 | 파라미터 완전 제어, 스크립트화 | 직접 코드 작성 |
| Google Ads | 광고 운영자 | 캠페인 소재 대량 제작 | 광고 정책 심사 |

## Gemini 앱 — 가장 빠른 확인용

처음 Omni를 만져 보는 곳으로 좋습니다. 대화창에서 장면을 요청하고, 마음에 안 드는 부분을 문장으로 고칩니다. "이 영상에서 배경만 밤으로 바꿔줘" 같은 요청이 실제로 먹히는지 확인하는 데 5분이면 충분합니다.

다만 15초 생성은 구독 등급에 따라 제한됩니다. 무료로는 짧은 길이와 낮은 해상도가 기본입니다.

## Google Flow — 장면을 쌓아 편 만드는 곳

Flow는 프로젝트 안에 장면을 쌓아 한 편의 영상을 만드는 도구입니다. Omni가 들어오면서 다음과 같이 달라졌습니다.

- 장면을 대화로 수정
- 15초 클립을 프로젝트 안에서 직접 생성
- Flow TV에서 다른 사람의 결과를 참고

Flow의 강점은 **맥락 유지**입니다. 같은 프로젝트 안에서 만든 장면들은 캐릭터와 색감이 덜 흔들립니다. 12장에서 설명한 "Flow가 Gemini보다 강력한 이유"는 지금도 유효합니다.

주의할 점은 크레딧입니다. Flow는 여전히 크레딧을 보여 주지만, API는 초당 가격으로 계산합니다. 같은 작업을 어디서 하느냐에 따라 체감 단가가 달라집니다. 대량 반복은 API, 감각 확인은 Flow로 나누는 것이 실용적입니다.

## Google Vids — 업무 영상의 조용한 강자

Vids는 문서·발표 자료와 함께 쓰는 업무용 영상 도구입니다. Google 계정이나 Workspace 구독이 있으면 **15초 클립을 추가 비용 없이** 만들 수 있다고 발표되었습니다. 교육 영상, 사내 공지, 제품 소개서 영상처럼 "완성도보다 전달"이 중요한 작업에 적합합니다.

## AI Studio / Gemini API — 자동화의 중심

다음 경우에는 API로 갑니다.

- 같은 템플릿으로 20편 이상 뽑아야 한다
- 결과 파일을 정해진 이름 규칙으로 저장해야 한다
- 생성 결과를 DB나 스프레드시트에 기록해야 한다
- 매일 정해진 시간에 자동 생성해야 한다

124장의 코드가 출발점입니다.

## Google Ads — 소재 대량 생산

광고 캠페인에서 영상 소재를 여러 버전으로 만들어야 할 때 Ads 안에서 Omni를 쓸 수 있습니다. 다만 광고 정책(98장)과 플랫폼별 규격(66~69장)을 함께 봐야 합니다. 생성됐다고 바로 게재되는 것이 아니라 심사를 거칩니다.

## 어떤 문을 고를까 — 판단 표

| 상황 | 추천 |
| --- | --- |
| 오늘 처음 써 본다 | Gemini 앱 |
| 30초 광고 한 편을 정교하게 | Flow |
| 사내 교육 영상 10편 | Vids |
| 쇼츠 30편을 자동 생성 | API |
| 광고 소재 A/B 5종 | Ads 또는 API |

## 계정과 요금제 정리

- Gemini 앱: 무료 / Google AI Pro / Ultra
- Flow: Google AI 플랜에 포함된 크레딧
- Vids: Google 계정 또는 Workspace
- API: 종량제(초당·토큰)

같은 작업을 앱에서 하면 "구독료 안에서", API에서 하면 "쓴 만큼"입니다. 월 30편 이하라면 구독이, 100편 이상이라면 API가 대체로 유리합니다. 정확한 단가는 각 서비스 가격 페이지에서 확인하세요.

---

### 참고한 공식 문서

- Google Blog — Gemini Omni 1.2 Flash (Gemini 앱·Flow·Vids·Ads 배포 안내): https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/
- Google DeepMind — Gemini Omni 1.2 Flash 모델 카드 (배포 채널 목록): https://deepmind.google/models/model-cards/gemini-omni-1-2-flash/
- Gemini 앱 — Gemini Omni 개요: https://gemini.google/overview/video-generation/
- Gemini API — 가격: https://aistudio.google.com/docs/pricing
