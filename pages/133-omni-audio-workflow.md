## 133. Omni 오디오·대사·효과음 동시 제어 실전 워크플로우

> **Omni는 소리를 나중에 붙이지 않습니다. 영상과 같은 순간에 만듭니다. 그래서 소리는 "후반 작업"이 아니라 프롬프트의 네 번째 줄입니다.**

---

## 편집으로 소리를 고칠 수 없다는 전제

118장에서 확인했듯이, Omni는 편집 과정에서 **사람의 말소리를 바꾸는 기능이 제한**되어 있습니다. 이 한 줄이 작업 순서를 바꿉니다.

- 대사가 중요한 영상은 **처음부터 대사 중심으로** 뽑아야 합니다.
- 나중에 목소리만 갈아 끼우는 방식은 기대하지 마세요.
- 반대로 환경음·효과음·음악은 대화형 편집으로 고칠 수 있습니다("change the music to a slower piano").

그래서 이 장의 순서는 이렇게 됩니다.

```
1. 소리 설계 (4레인)
2. 영상 프롬프트 + 오디오 문장
3. 생성 → 소리만 문제인지 확인
4. 소리만 고치는 편집 요청
5. 대사는 안 되면 다시 뽑는다 (편집으로 해결하지 않는다)
```

---

## 4레인 설계 — 영상마다 네 줄을 쓴다

| 레인 | 역할 | 예시 문장 |
| --- | --- | --- |
| **Ambience** (환경음) | 공간이 어디인지 알려줌 | `Ambient sound: distant traffic, light rain on asphalt.` |
| **SFX** (효과음) | 사건의 무게를 만듦 | `SFX: a crisp click, then a soft chime.` |
| **Music** (음악) | 감정의 방향 | `A slow low piano note under the whole shot, no swell.` |
| **Dialogue** (대사) | 정보와 인격 | `The woman says: "It only takes one tap."` |

여기에 하나 더, **Room tone**(빈 공간의 소리)이 있습니다. 아무 소리도 안 넣으면 모델이 어색하게 채웁니다. 조용한 장면은 이렇게 씁니다.

```
Sound design: quiet room tone only, faint refrigerator hum.
No music. No dialogue.
```

### 레인을 섞지 마세요

공식 문서의 권고는 단순합니다. **오디오는 별도 문장으로.** 영상 묘사 안에 섞으면 시각 요소로 오해합니다.

```
✗ A woman walking in the rain with soft piano music
○ A woman walks through rain on a narrow street, seen from a low angle.
   SFX: rain on fabric and shallow puddles. Music: soft piano, slow.
```

---

## 동기화 문법 6종

Omni의 가장 강한 기능은 "소리와 사건을 붙이는 것"입니다. GitHub의 Omni 사례 모음에서 반복되는 문형을 정리하면 여섯 가지입니다.

### 1. When A, then B — 사건과 소리

```
When the finger in the video touches the toy, play the sound the toy makes.
```

**쓰는 곳:** 제품 인터랙션, 악기, 버튼, 게임 UI.

### 2. At Ns — 시점 지정

```
At 4 seconds the second door on the left swings fully open, and a low rumble starts.
No other sounds.
```

**쓰는 곳:** 공포·서스펜스. **위치 + 시각 + 소리**를 한 문장에.

### 3. In sync with the music — 음악 동기

```
The lights of the apartment windows turn on one by one in sync with the music.
```

**쓰는 곳:** 도시 야경, 제품 라인업, 리듬 편집.

### 4. On the beat / cuts on the beat — 컷 동기

```
FORMAT: 15s / 6 shots / 9:16, fast-paced ad, cuts on the beat.
Every cut lands on a percussive hit.
```

**쓰는 곳:** 숏폼 광고. 비트가 명확한 음악과 함께.

### 5. As / while — 동시 진행

```
As the kettle starts to whistle, she lifts the cup and the room goes quiet.
```

**쓰는 곳:** 일상·요리. 두 사건을 자연스럽게 겹칠 때.

### 6. Keep the sound exactly as is — 소리 고정

```
Change the room to a warm library interior. Keep everything else the same,
including the movement and the sound.
```

**쓰는 곳:** 배경만 바꾸고 소리는 유지. 편집의 기본 문형입니다.

---

## 오디오 레시피 10선

### R1. 제품 ASMR

```
Macro shot of hands opening a small metal tin, slow motion, soft side light.
SFX: the tin's metal friction, a soft pop, then silence.
No music, no dialogue.
```

**포인트:** ASMR은 소리가 주인공입니다. `then silence`를 꼭 넣으세요. 침묵이 있어야 소리가 들립니다.

### R2. 카페 오전

```
Medium wide shot of a quiet café counter, morning light through the window.
Ambient: low chatter, cups settling, a grinder in the far background.
SFX: one cup placed on a saucer. Music: soft acoustic guitar, low in the mix.
No dialogue.
```

**포인트:** 환경음은 **거리**를 표시합니다(`far background`). 가까운 소리만 있으면 평면적으로 들립니다.

### R3. 도시의 밤

```
Wide shot of a wet street at night, neon reflections, a taxi passing.
Ambient: distant traffic, a siren far away, rain on metal.
SFX: tires through water at 3 seconds. No music.
```

**포인트:** 도시는 층으로 만듭니다 — 가까운 물소리, 중간의 타이어, 먼 사이렌.

### R4. 공포의 침묵

```
Close-up of a hallway at night, one flickering light.
Sound design: near-total silence, a faint electrical buzz, one distant door closing.
No music. No dialogue.
```

**포인트:** 공포는 소리를 빼는 것으로 만듭니다. `near-total silence`는 효과적인 문장입니다.

### R5. 스포츠의 충격

```
Low angle tracking shot of a sprinter leaving the blocks.
SFX: starting pistol, spikes on the track, heavy breathing close to the mic.
Music: no melody, only a low percussive pulse.
No dialogue.
```

**포인트:** 스포츠는 멜로디보다 **타격**입니다. 심박·발소리·호흡 3종이면 충분합니다.

### R6. 뉴스·다큐 톤

```
Static medium shot of a man at a desk with a paper in hand.
Dialogue: the man says one clear sentence, calm and measured.
Ambient: quiet room tone, a chair creak. No music under the voice.
```

**포인트:** 음성 아래에 음악을 깔면 말이 안 들립니다. 다큐는 대사 뒤에 음악을 시작합니다.

### R7. 게임 UI

```
Close-up of a hand tapping a screen, abstract interface shapes.
SFX: a soft digital blip on each tap, one low confirm tone at the end.
No music, no voice.
```

**포인트:** UI 소리는 **짧고 균일하게**. 길면 알림음처럼 들립니다.

### R8. 자연 다큐

```
Wide shot of a misty forest at dawn, birds moving in the canopy.
Ambient: layered birdsong, wind through leaves, a stream far below.
No music, no narration.
```

**포인트:** 자연은 **원근 3층** — 새(위), 바람(중간), 물(아래).

### R9. 패션 런웨이

```
Medium full shot of a model walking a mirrored runway.
Music: a slow four-on-the-floor pulse, no vocals.
SFX: heel steps on the runway exactly on the beat. No dialogue.
```

**포인트:** 발소리를 비트에 맞추면("exactly on the beat") 편집 없이도 리듬이 생깁니다.

### R10. 튜토리얼

```
Top-down shot of hands arranging three parts on a workbench.
Dialogue: a calm voice says one short instruction per shot.
SFX: parts clicking into place. No music.
```

**포인트:** 튜토리얼은 음악을 넣지 않는 편이 집중도가 높습니다.

---

## 대사 설계 규칙 7개

1. **화자와 위치를 먼저 씁니다.** `The woman on the left says: "..."` — 누가 말하는지 모호하면 엉뚱한 입이 움직입니다.
2. **따옴표 안은 짧게.** 8단어 이내가 안전합니다. 길면 중간에 잘리거나 발음이 뭉개집니다.
3. **한 샷에 한 줄.** 두 사람 대사를 한 프롬프트에 넣으면 한쪽만 나옵니다.
4. **3초 미만 샷에는 대사를 넣지 마세요.** 립싱크가 압축되어 어긋납니다.
5. **대사 앞에 소리를 비웁니다.** `No music under the line.` 음악 위에 말이 얹히면 묻힙니다.
6. **말소리 변경은 기대하지 않습니다.** 118장의 제한 사항. 톤이 안 맞으면 다시 뽑는 편이 빠릅니다.
7. **입모양이 문제면 컷을 바꿉니다.** 뒤통수·손·사물 컷에 나레이션을 얹는 방식(123장)이 실무 표준입니다.

### 대사가 있는 3샷 구성 예시

```
FORMAT: 10s / 3 shots / 9:16, direct-to-camera ad.
[SHOTS]
[00:00-00:04] Shot 1: CU, a woman in a grey sweater looks into the lens. She says: "I stopped guessing."
[00:04-00:07] Shot 2: CU, hands placing an object on a table, no face. No dialogue.
[00:07-00:10] Shot 3: MS, she steps back and nods. She says: "That's it."
[AUDIO] Room tone only. No music under the lines.
```

**포인트:** 대사 샷과 무대사 샷을 번갈아 두면 립싱크 리스크가 절반으로 줄어듭니다.

---

## 멀티모달 입력 — 참조를 문법으로 지정하기

Omni는 영상·이미지·오디오를 함께 입력받습니다. 여러 개를 넣을 때는 **역할을 이름으로 지정**해야 섞이지 않습니다.

```
Transport the violinist from <video> to the environment in <image>.
Keep the camera movement and framing exactly as in <video>.
```

```
The birds in <video> form the shape shown in <image>, moving to the music in <audio>,
then dissipate as they fly.
```

```
Make it look like the object in <image> is placed on the table in <video>.
Match the light direction to <video>. Do not change anything else.
```

**포인트:** "첫 번째 영상", "두 번째 이미지" 대신 `<video>`, `<image>`, `<audio>`로 쓰면 모델이 역할을 헷갈리지 않습니다. Evolink의 Omni 사례 모음에서 가장 자주 쓰이는 형식입니다.

---

## 대화형 편집으로 소리만 고치기

영상은 그대로 두고 소리만 바꾸는 요청입니다. **"나머지는 그대로"**를 반드시 붙이세요.

```
Change the music to a slower solo piano. Keep the visuals and every other sound the same.
```

```
Remove the background chatter, keep the footsteps and the room tone.
```

```
Make the room sound larger — add a slight reverb tail to the footsteps.
Nothing else changes.
```

**포인트:** Omni의 편집은 "무엇을 바꿀지"만 말하면 나머지를 보존합니다. 보존을 명시하지 않으면 화면까지 다시 그려집니다. `Keep everything else the same.`은 이 모델의 가장 중요한 한 문장입니다.

---

## 오디오 실패 진단표

| 증상 | 원인 후보 | 첫 처방 |
| --- | --- | --- |
| 소리가 영상과 따로 논다 | 오디오를 영상 문장에 섞어 씀 | 오디오를 별도 문장으로 분리 |
| 음악이 대사를 덮는다 | 음악 레벨 지시 없음 | `No music under the line` 추가 |
| 효과음이 안 들린다 | 사건에 소리를 안 붙임 | `When A, then B` 문형으로 사건·소리 연결 |
| 소리가 너무 많다 | 레인을 4개 이상 겹침 | 레인 3개로 줄이고 하나를 침묵으로 |
| 말이 뭉개진다 | 대사가 길거나 샷이 짧음 | 8단어 이하, 4초 이상 샷으로 |
| 입모양이 어긋난다 | 립싱크 한계 | 얼굴 없는 컷에 대사, 또는 후시 녹음 |
| 소리가 갑자기 끊긴다 | 샷 경계에 소리 지시 없음 | 첫 샷과 끝 샷에 동일한 ambience 문장 |
| 전체가 무미건조하다 | room tone 없음 | `quiet room tone` 한 줄 추가 |

---

## 생성 전 오디오 체크리스트 8문항

- [ ] 4레인 중 무엇을 쓸지 정했는가 (안 쓰는 레인은 `No ...`로 명시)
- [ ] 오디오를 영상 묘사와 분리된 문장으로 썼는가
- [ ] 사건과 소리를 `When / At Ns`로 연결했는가
- [ ] 음악과 대사의 우선순위를 정했는가
- [ ] 대사가 8단어 이하이고 샷이 4초 이상인가
- [ ] 조용한 장면에 room tone을 넣었는가
- [ ] 샷이 여러 개면 첫·끝 샷의 ambience가 같은가
- [ ] 무음 구간을 하나 이상 남겼는가 (숨 쉴 곳)

---

### 참고한 공식 문서 및 GitHub 오픈소스 출처

- Gemini API — Gemini Omni Flash 가이드(오디오 문장 분리 권고, 편집): https://aistudio.google.com/docs/omni
- Google DeepMind — Gemini Omni 프롬프트 가이드: https://deepmind.google/models/gemini-omni/prompt-guide/
- Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt — 오디오 동기 사례(동물 소리·건물 조명·새 떼), 프롬프트 보존 팁: https://github.com/Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt
- CyberJ0605/cinematic-video-prompt-engineer-skill — 사운드 재맥락화, 타이밍 설계(MIT): https://github.com/CyberJ0605/cinematic-video-prompt-engineer-skill
- pyang5166/gbro-collage-broll — 무음 B-롤 규격(9:16, 5초, 24fps, silent): https://github.com/pyang5166/gbro-collage-broll
