# 123. 오디오·대사·화면 속 글자 프롬프트

> **Omni는 소리를 따로 만들지 않습니다. 영상과 소리를 한 번에 만듭니다. 그래서 소리도 프롬프트의 일부입니다.**

---

## 오디오는 별도 문장으로

공식 문서의 권고는 단순합니다. **오디오는 별도의 문장으로 설명**하세요. 영상 묘사 문장 안에 섞으면 모델이 시각 요소로 오해할 수 있습니다.

```
Sound design: gentle breeze, distant bird chirps, soft piano. No dialogue.
```

### 자주 쓰는 오디오 문장

| 목적 | 문장 |
| --- | --- |
| 환경음 | `Ambient sound: city traffic, distant sirens, light rain.` |
| 사운드 이펙트 | `SFX: a phone ringing, water splashing in the background.` |
| 배경 음악 | `Include calm background music.` / `The video has a high energy techno beat.` |
| 라디오 질감 | `The audio is a low tinny radio broadcast in the background, playing a song.` |
| 무음 처리 | `No dialogue. No music.` |
| 대사 | `The man in the red hat says: "Where is the rabbit?"` |

대사는 따옴표로 감싸면 그대로 읽는 경우가 많습니다. 다만 영상 편집에서 사람의 말소리를 바꾸는 기능은 현재 제한되어 있으니, 대사가 중요한 장면은 처음부터 대사 중심으로 뽑는 편이 안전합니다.

## 나레이션을 따로 입히는 이유

AI 영상의 대사를 그대로 쓰면 발음, 억양, 입 모양이 어긋나는 경우가 있습니다. 실무에서는 다음 순서가 안정적입니다.

1. Omni로 영상을 만든다 (대사 없이, 또는 짧은 대사만).
2. 나레이션은 별도 TTS로 만든다.
3. 편집기에서 입을 다무는 컷이나 뒷모습 컷에 나레이션을 얹는다.
4. 입 모양이 보이는 컷만 대사를 넣는다.

이 방식은 116c장(CapCut 워크플로)과 그대로 연결됩니다.

## 화면 속 글자 렌더링

Omni는 영상 안의 글자를 읽을 수 있게 그립니다. 공식 문서는 "영상에 자연스럽게 등장할 글자라면 무엇을 써야 하는지 미리 지정하는 편이 좋다"고 안내합니다.

```
One word on the screen at a time: "did, you, know, that, Omni, can, do, awesome, text?"
Each word appears for 1s with a different animated style. No dialogue.
```

```
There is a street sign that says: "This is an AI generation by Omni",
there is a storefront that says: "All you need AI",
there's a car with the number plate: "OMNI1.2".
```

### 글자 렌더링 실전 팁

- 짧을수록 정확합니다. 한글 2~6자, 영문 1~2단어가 안전합니다.
- 긴 한글 문장은 피하세요. 획이 많은 글자는 깨지기 쉽습니다.
- 글자가 들어갈 위치를 지정하면 안정적입니다. `centered at the bottom of the frame`
- 광고에서는 로고보다 **짧은 슬로건**이 재현률이 높습니다. 긴 카피는 편집기에서 얹는 편이 낫습니다.

## 시간에 맞춰 소리와 사건을 배치하기

```
[0-5s] A person is walking down a quiet street. Sound: footsteps, light wind.
[5-10s] They stop and turn around toward a glowing doorway. Sound: low synth swell.
[10-15s] They start running into the portal. Sound: rising strings, whoosh.
```

자연어로도 됩니다.

- `After 3 seconds, a woman enters the scene.`
- `At 5s the chorus starts in the background audio.`
- `Every 2s cut to a new frame.`

## 자막을 영상에 굽지 말 것

영상 안에 자막을 직접 렌더링하면 나중에 수정이 어렵고, 플랫폼별 자동 자막과 겹칩니다. 실무 원칙은 다음과 같습니다.

- **영상에는 자막을 넣지 않는다** (`No on-screen text`)
- 자막은 편집기에서 별도 트랙으로 얹는다
- 쇼츠·릴스는 플랫폼 자동 자막을 켠다

45장(자막 방지 팁)의 원칙이 그대로 유효합니다. 오히려 Omni가 글자를 잘 그리게 되면서 "원치 않는 글자가 생기는" 문제가 늘었으므로, 네거티브에 `subtitles, captions, watermark`를 넣는 습관이 더 중요해졌습니다.

## 오디오 품질 체크리스트

- [ ] 대사가 있으면 목소리 톤을 지정했는가
- [ ] 배경음과 음악이 겹쳐 소리가 뭉개지지 않는가
- [ ] 무음 구간이 의도한 것인가
- [ ] 클립을 이어 붙였을 때 음량 차이가 크지 않은가
- [ ] 자막이 영상에 구워지지 않았는가

---

### 참고한 공식 문서

- Gemini API — Gemini Omni Flash prompt guide (Prompting the audio, Text in videos, Timing events): https://aistudio.google.com/docs/omni
- Google Cloud — Video generation prompt guide, Audio 항목: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide
- Gemini API — Generate and edit videos with Gemini Omni Flash (입력 오디오·영상 지원): https://aistudio.google.com/docs/omni
