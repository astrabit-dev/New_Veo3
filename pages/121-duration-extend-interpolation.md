> **8초 고정이 사라진 뒤로 "몇 초로 만들 것인가"가 연출의 일부가 되었습니다.**

## 길이 지정의 기본

- 지정하지 않으면 **10초**입니다.
- `3초 ~ 15초`까지 1초 단위로 지정할 수 있습니다.
- 요청 본문에서 길이를 지정하면 프롬프트에 적은 길이보다 이 값이 우선합니다.
- 15초를 넘기면 오류가 납니다.

| 용도 | 권장 길이 |
| --- | --- |
| 쇼츠·릴스 한 컷 | 3~6초 |
| 제품 회전·설명 | 5~10초 |
| 대사 한 장면 | 8~12초 |
| 짧은 이야기 한 편 | 12~15초 |
| 인터뷰·다큐 컷 | 10~15초 |

## 길이별 제약

| 길이 | 참조 이미지 | 참조 영상 |
| --- | --- | --- |
| 3~10초 | 최대 6장 | 최대 3개(각 3초 이내) |
| 11~15초 | 최대 6장 | 1개(3초 이내) |
| 첫/끝 프레임 보간 | 3~10초만 가능 | — |
| 연장 | 3~10초/턴 | 누적 30초 |

11초를 넘기면 참조 영상을 하나만 쓸 수 있습니다. 여러 참조 영상으로 움직임을 잡아야 하는 작업이라면 10초 이하로 나누는 편이 좋습니다.

## 연장(Extend) 사용법

Omni 1.2 Flash는 이전 영상의 마지막 10초를 컨텍스트로 사용해 자연스럽게 이어 붙입니다. 요청 문장은 간단합니다.

- `Extend this video`
- `The scene continues`

한 번에 3~10초(기본 10초) 늘어나고, 누적 최대 30초까지 가능합니다. 즉 10초 + 10초 + 10초, 또는 15초 + 10초 + 5초 같은 조합이 됩니다.

### 연장할 때 함께 쓰는 문장

공식 문서는 연장에도 일반 프롬프트 규칙이 그대로 적용된다고 설명합니다.

- 오디오 변화: `The music continues into the chorus.`
- 장면 유지 또는 전환: `Show the same characters in the next scene.`
- 참조 유지: `The person shown in the reference image enters the scene.`
- 시간 지정: 연장 구간에서 0초는 **연장된 부분의 시작**입니다. 10초 영상을 연장하면서 `After 2s cut to a new scene`이라고 하면 실제 12초 지점에서 장면이 바뀝니다.

### 연장이 어울리는 경우

- 풍경, 이동, 여행 장면
- 한 사람이 걸어가는 롱테이크
- 음악에 맞춘 느린 전환

### 연장이 어울리지 않는 경우

- 대사가 많은 장면 — 목소리와 입 모양이 어긋나기 쉽습니다
- 빠른 액션 — 동작의 연속성이 깨지면 눈에 띕니다
- 컷이 자주 바뀌는 편집 — 각 컷을 따로 뽑아 편집기에서 붙이는 편이 정확합니다

## 첫 프레임 / 끝 프레임 보간

시작 이미지와 끝 이미지를 주고 그 사이를 채우는 방식입니다. 3~10초만 지원합니다. 10초를 넘겨 요청하면 오류가 납니다.

```
input: [첫 프레임 이미지, 끝 프레임 이미지, "A smooth cinematic transition from a lush green forest at sunrise to a snowy forest under a starry night sky."]
```

실무 활용:

- **로고 변신** — 이전 로고에서 새 로고로
- **계절 변화** — 봄 풍경에서 겨울 풍경으로
- **제품 컬러 체인지** — 흰색 제품에서 검정 제품으로
- **장소 이동** — 낮의 거리에서 밤의 같은 거리로

주의할 점은 두 이미지의 구도가 너무 다르면 중간이 어색해진다는 것입니다. 같은 앵글, 같은 거리에서 찍은 두 장을 쓰는 편이 좋습니다.

## 30초를 넘어야 할 때

Omni만으로는 30초가 한계입니다. 그 이상은 두 가지 방법을 씁니다.

1. **구간을 나눠 만들고 이어 붙이기** — 각 구간의 첫 프레임을 이전 구간의 마지막 프레임으로 쓰면 연결이 자연스럽습니다.
2. **편집기에서 결합** — CapCut 등에서 컷을 붙이고, 필요하면 전환 효과와 색보정으로 이음새를 감춥니다.

73장에서 설명한 "8초 클립으로 1분 영상 만들기"의 사고법은 그대로 유효합니다. 기준 초만 8초에서 10~15초로 바꾸면 됩니다.

## 길이 설계 예시 — 30초 제품 광고

| 초 | 내용 | 만드는 법 |
| --- | --- | --- |
| 0~3 | 제품 클로즈업, 로고 | 3초 생성 |
| 3~13 | 제품 회전, 특징 1 | 10초 생성(참조 이미지 2장) |
| 13~23 | 사용 장면 | 10초 생성(참조 이미지 1장 + 참조 영상 1개) |
| 23~30 | 엔딩 카드 | 7초 생성 또는 정지 이미지 + 편집 |

이렇게 나누면 각 구간을 따로 고칠 수 있어, 한 곳이 마음에 안 들어도 전체를 다시 뽑지 않습니다.

### 참고한 공식 문서

- Gemini API — Generate and edit videos with Gemini Omni Flash (duration, extension, interpolation, limitations): https://aistudio.google.com/docs/omni
- Gemini API — Gemini Omni Flash prompt guide, "Prompts for extending a video": https://aistudio.google.com/docs/omni
- Google Blog — Gemini Omni 1.2 Flash (15-second clips): [Google Blog — Gemini Omni 1.2 Flash 소개](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- Gemini API 릴리스 노트 — 2026-08-27 영상 연장·보간·해상도 항목: https://aistudio.google.com/docs/changelog
