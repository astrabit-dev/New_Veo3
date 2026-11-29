# 127. Veo 3.1 → Gemini Omni 마이그레이션 체크리스트

> **기존에 만든 프롬프트와 코드를 버리지 않고 옮기는 방법입니다.**

---

## 1단계. 무엇을 쓰고 있는지 확인

| 확인 항목 | 예전 | 지금 |
| --- | --- | --- |
| 모델 ID | `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` | `gemini-omni-1.2-flash` |
| 호출 방식 | generateVideos 계열 | Interactions API |
| 길이 | 8초 고정 | 3~15초(기본 10초) |
| 참조 이미지 | 3장 | 6장 |
| 해상도 | 720p + 업스케일 | 360p/720p/1080p/4K 선택 |

Gemini API의 Veo 3.1 프리뷰는 2026년 10월 22일 종료되었습니다. 아직 그 ID를 호출하는 코드가 있다면 지금 옮겨야 합니다.

## 2단계. 프롬프트 옮기기

기존 8요소 프롬프트는 6요소로 재배열합니다.

```
[예전]
Character: a woman in a red coat
Action: walking through a night market
Camera: wide tracking shot
Lighting: neon, wet reflections
Style: cinematic
Motion: slow forward
Environment: Tokyo alley
Palette: red and teal

[지금]
A woman in a red coat walks slowly through a night market.
Wide tracking shot, slow forward motion.
Neon light with wet reflections, cinematic, red and teal palette.
Sound design: crowd murmur, sizzling food, distant music. No dialogue.
No on-screen text, no logos.
```

차이는 두 가지입니다. 문단으로 합쳤고, 오디오와 네거티브를 추가했습니다.

## 3단계. 길이 다시 설계하기

8초에 맞춰 나눈 스토리보드를 10~15초로 다시 나눕니다. 대체로 컷 수가 30% 줄어듭니다.

| 예전 (8초 × 6컷 = 48초) | 지금 (12초 × 4컷 = 48초) |
| --- | --- |
| 인트로 8초 | 인트로 12초 |
| 제품 소개 8초 | 제품 소개 12초 |
| 사용 장면 8초 | 사용 장면 12초 |
| 특징 8초 | 엔딩 + 특징 12초 |
| 엔딩 8초 | — |
| 로고 8초 | — |

컷이 줄면 이음새도 줄어듭니다. 편집 시간이 함께 줄어드는 것이 장점입니다.

## 4단계. 참조 세트 다시 만들기

3장으로는 부족했던 부분을 채웁니다.

- 얼굴 정면 / 3·4 측면 / 전신 → 3장
- 의상 단독 사진 → 1장
- 제품 라벨 → 1장
- 배경 레퍼런스 → 1장

## 5단계. 비용 계산 방식 바꾸기

| 항목 | 예전 감각 | 지금 계산 |
| --- | --- | --- |
| 단위 | 크레딧 | 초, 토큰 |
| 초안 | Fast 모드 | 360p / 720p 짧은 길이 |
| 최종 | 고품질 모드 | 1080p 업스케일 |
| 수정 | 재생성 | 대화형 편집 |

초안 단계를 싸게 유지하는 구조는 그대로입니다. 단위만 바뀌었습니다.

## 6단계. 팀 워크플로 정리

| 역할 | 예전 | 지금 |
| --- | --- | --- |
| 기획 | 8초 단위 스토리보드 | 10~15초 단위 스토리보드 |
| 생성 | 프롬프트 반복 | 초안 → 편집 문장 |
| 검수 | 컷별 재생성 요청 | 편집 요청 목록화 |
| 납품 | 컷 결합 | 컷 결합 + 색보정 |

검수 단계에서 "다시 만들어 주세요" 대신 "이 문장으로 고쳐 주세요"가 오가면 왕복이 줄어듭니다. 120장의 편집 문장 표를 팀에 공유하세요.

## 자주 걸리는 지점

**Q. 기존 영상을 이어서 더 만들 수 있나?**
A. Omni의 연장은 Omni가 만든 영상을 대상으로 합니다. Veo로 만든 영상을 Omni에 넣어 연장하는 것은 입력 영상으로는 가능하지만, 마지막 프레임을 첫 프레임으로 쓰는 방식이 더 안정적입니다.

**Q. Veo 3.1 GA 모델은 계속 쓸 수 있나?**
A. Gemini Enterprise Agent Platform 쪽 Veo 3.1 GA 모델은 남아 있습니다. 다만 Gemini API 중심으로 자동화를 짜 두었다면 Omni로 옮기는 편이 앞으로의 기능 추가를 받기 좋습니다.

**Q. 15초가 항상 좋은가?**
A. 아닙니다. 쇼츠의 3초 훅은 짧게 뽑는 편이 정확합니다. 길게 뽑은 뒤 잘라 쓰면 잘린 지점의 동작이 어색할 수 있습니다.

**Q. 크레딧 표는 어디로 갔나?**
A. Flow 안에서는 여전히 크레딧입니다. API는 초당·토큰 가격입니다. 두 단가를 섞어 비교하지 마세요.

## 마이그레이션 완료 체크리스트

- [ ] Veo 모델 ID를 호출하는 코드가 남아 있지 않다
- [ ] 프롬프트에 오디오 문장과 네거티브가 들어 있다
- [ ] 길이가 파라미터로 지정되어 있다
- [ ] 참조 이미지 세트를 새로 정리했다
- [ ] 초안은 360p/720p, 최종만 1080p로 뽑는다
- [ ] 팀이 편집 문장 목록을 공유한다

---

### 참고한 공식 문서

- Gemini API — Generate videos with Veo 3.1 (프리뷰 종료 및 마이그레이션 안내): https://aistudio.google.com/docs/veo
- Gemini API — Generate and edit videos with Gemini Omni Flash: https://aistudio.google.com/docs/omni
- Gemini API 릴리스 노트 (2026-08-27, 2026-11-05): https://aistudio.google.com/docs/changelog
- Google Cloud — Generate videos from references (Veo·Omni 지원 모델): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references
