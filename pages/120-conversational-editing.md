# 120. 대화형 편집 — 다시 만들지 않고 고치는 법

> **Omni의 가장 큰 변화는 "생성"이 아니라 "수정"입니다. 이 장의 문장 하나로 작업 시간의 절반이 줄어듭니다.**

---

## 왜 편집이 싸졌나

예전에는 결과가 90% 마음에 들어도 나머지 10% 때문에 프롬프트를 고쳐 처음부터 다시 뽑았습니다. 같은 장면을 다시 뽑으면 구도, 표정, 소리까지 함께 바뀌었습니다. Omni는 한 번 만든 영상을 컨텍스트로 두고 **바뀌어야 할 부분만** 다시 그립니다. 그래서 편집 요청 한 번은 재생성 한 번보다 훨씬 적은 비용으로 끝납니다.

## 편집 프롬프트의 3원칙

### 원칙 1. 짧게 씁니다

공식 문서는 "편집에는 단순한 프롬프트가 가장 잘 맞는다. 묘사가 과하면 의도하지 않은 부분까지 바뀐다"고 적습니다.

- 좋은 예: `Make this video anime`
- 좋은 예: `Put a fashionable hat on this person`
- 좋은 예: `Change the lighting to be more dramatic`

### 원칙 2. 한 번에 하나만 바꿉니다

배경, 조명, 옷, 표정을 한 문장에 다 넣으면 모델이 우선순위를 잘못 잡습니다. 바꿀 것이 셋이면 세 번에 나눕니다. 편집 한 번의 가격이 작기 때문에 나누는 쪽이 결과적으로 쌉니다.

### 원칙 3. 유지 조건을 문장으로 붙입니다

공식 문서가 강조하는 표현입니다.

```
Keep everything else the same.
```

이 한 문장이 없으면 모델이 다른 곳도 손봅니다. 모든 편집 요청 끝에 붙이는 습관을 권합니다.

## 공식 문서의 좋은 예 / 나쁜 예

| 구분 | 문장 |
| --- | --- |
| 피할 것 | `In the video of the man sitting on the sofa, please add a small black cat that runs from the right side of the screen, jumps onto his lap, and then he starts to stroke its head while looking down.` |
| 권장 | `Add a cat that jumps onto his lap, he begins to pet it. Keep everything else the same.` |
| 피할 것 | `Please remove the cell phone that the person is holding in their hand and fill in the background so it looks like they are just holding their hand empty.` |
| 권장 | `Make the phone invisible. Keep everything else the same.` |

차이는 "무엇을 어떻게 처리할지"에 대한 설명을 빼고, **원하는 결과만** 남긴 것입니다.

## 바로 쓰는 편집 문장 12개

1. `Change the lighting to warm sunset. Keep everything else the same.`
2. `Make the background a rainy night street. Keep everything else the same.`
3. `Put a black cap on this person. Keep everything else the same.`
4. `Remove the text on the wall. Keep everything else the same.`
5. `Make this video anime style. Keep everything else the same.`
6. `Change the camera to a slow push-in. Keep everything else the same.`
7. `Make the product label read "OMNI 1.2". Keep everything else the same.`
8. `Switch the color grade to cool teal. Keep everything else the same.`
9. `Make the person smile slightly. Keep everything else the same.`
10. `Change the time of day to early morning. Keep everything else the same.`
11. `Remove the extra people in the background. Keep everything else the same.`
12. `Make the audio quiet piano only. Keep everything else the same.`

화면 비율 전환은 편집 문장보다 시작할 때 지정하는 편이 안전합니다(124장의 `aspect_ratio`). 다만 공식 문서는 편집 항목으로 화면 비율 전환도 언급합니다. 이미 만든 영상을 다른 채널용으로 바꾸고 싶을 때 시도해 볼 수 있습니다.

## 편집을 여러 번 이어 갈 때

Omni는 편집을 거듭해도 이전 결과를 유지합니다. 이 성질을 살리려면 **수정 이력을 기록**하세요.

| 단계 | 요청 | 결과 |
| --- | --- | --- |
| v1 | 기본 프롬프트로 10초 생성 | 구도 좋음, 조명 어두움 |
| v2 | `Change the lighting to warm sunset. Keep everything else the same.` | 조명 해결 |
| v3 | `Remove the logo on the cup. Keep everything else the same.` | 로고 제거 |
| v4 | `Extend this video by 5 seconds with the same character walking away.` | 길이 확보 |

이렇게 단계를 쌓으면 "어느 요청에서 무엇이 바뀌었는지"를 나중에 재현할 수 있습니다. 클라이언트 작업에서는 이 기록이 곧 수정 요청 대응표가 됩니다.

## 편집이 잘 안 먹힐 때

- **두 번 요청해도 안 바뀐다** → 그 요소는 모델이 장면의 핵심으로 판단한 것입니다. 짧은 문장으로 다시 시도하고, 그래도 안 되면 그 부분만 다른 장면으로 새로 뽑아 편집기에서 붙이는 편이 빠릅니다.
- **다른 곳이 함께 바뀐다** → "Keep everything else the same"을 빼먹었을 가능성이 큽니다. 문장 끝에 붙이고 다시 시도하세요.
- **글자가 깨진다** → 바꾸고 싶은 글자를 따옴표로 정확히 지정합니다(123장).

## 정리

- 편집은 짧게, 하나씩, 유지 조건과 함께
- 재생성보다 싸고 예측 가능
- 이력을 남기면 재현과 납품 관리가 쉬워짐

---

### 참고한 공식 문서

- Gemini API — Gemini Omni Flash prompt guide, "Prompts for editing": https://aistudio.google.com/docs/omni
- Google DeepMind — Edit through natural conversation / Edit iteratively: https://deepmind.google/models/gemini-omni/prompt-guide/
- Google Blog — Gemini Omni 1.2 Flash (multi-turn conversational editing): https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/
