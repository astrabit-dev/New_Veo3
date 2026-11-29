# 131. 숏폼·릴스·유튜브 바이럴 프롬프트 30선

> **숏폼은 예쁜 영상이 아니라 "멈추게 하는 1초"의 싸움입니다. 1초를 못 잡으면 나머지 14초는 없습니다.**

---

## 숏폼 3법칙

1. **0초에 사건이 있어야 합니다.** 풍경으로 시작하면 스크롤됩니다. 손, 얼굴, 움직임, 소리 중 하나가 첫 프레임에 있어야 합니다.
2. **1비트 = 1샷.** Omni는 15초까지 한 번에 뽑지만, 한 프롬프트에 비트를 5개 넘게 넣으면 뒤쪽 비트가 사라집니다.
3. **소리를 먼저 설계합니다.** Omni는 영상과 소리를 함께 만듭니다. 무음으로 뽑아 두고 나중에 붙이면 숏폼의 리듬이 죽습니다.

### UGC 광고의 6단계 (그리고 지켜야 할 선)

GitHub의 UGC 프롬프트 저장소가 정리한 구조는 6단계입니다.

```
1. 훅        → 왜 멈춰야 하나
2. 공감 문제 → "이거 나 얘기네"
3. 제품 등장 → 너무 늦지 않게
4. 단순 데모 → 한 가지 동작
5. 그럴듯한 결과 → 과장 없는 변화
6. 자연스러운 CTA → 회사 말투 금지
```

**동시에 지켜야 할 선이 있습니다.** UGC 스타일은 "가짜 체험"의 허가증이 아닙니다.

- 하지 말 것: 가짜 후기, 가짜 전후 비교, 가짜 전문가 추천, 가짜 수익 인증, 미표시 광고
- 해도 되는 것: 핸드헬드 느낌, 창작자 말투, 집 안 배경, 직접 시연, 실제 기능 설명

프롬프트에는 `creator-style ad`라고 쓰고, `real customer testimonial`이라고 쓰지 마세요. 이 구분이 나중에 플랫폼 심사와 법적 문제를 가릅니다.

---

# A. 훅 — 첫 1~2초 (1~8)

## 1. 손이 먼저 들어오는 훅

```
Extreme close-up, a hand slamming a glass jar onto a wooden counter, water
splashing out, hard side light, shallow depth of field, phone-style vertical.
SFX: a sharp thud and glass rattle. No dialogue, no text.
```

**포인트:** 손은 얼굴보다 진입 장벽이 낮습니다. 0초에 충격음이 붙으면 이탈률이 줄어듭니다.

## 2. 얼굴 직진 훅

```
Close-up selfie framing, a woman in her thirties looking straight into the lens,
leaning in slightly, natural window light, neutral apartment background,
handheld. She says: "You are doing this wrong." No music, room tone only.
```

**포인트:** 대사 한 줄이면 충분합니다. 8단어를 넘기면 잘립니다.

## 3. 결과 먼저 훅

```
Extreme close-up of a perfectly seared steak being sliced, juices running,
slow motion, overhead phone shot, warm kitchen light.
SFX: sizzle and a single knife cut. No dialogue, no text.
```

**포인트:** 완성품을 먼저 보여주고 과정으로 돌아가는 구조. 요리·DIY의 기본.

## 4. 실패 훅

```
Close-up of a kitchen gadget collapsing into a mess on a counter, immediate
cut to a clean hand holding the same gadget, flat daylight, candid.
SFX: clatter then a soft click. No dialogue, no text.
```

**포인트:** 실패를 먼저 보여주면 "왜?"가 생깁니다. 단, 두 비트를 한 프롬프트에 넣을 때는 `cut to`를 명시하세요.

## 5. 숫자 훅

```
Static shot of three identical white boxes on a table, a hand slides the middle
one forward, top-down, even daylight.
One word appears on the middle box: "3". No dialogue.
```

**포인트:** 짧은 글자·숫자는 지금 모델도 대체로 맞힙니다. 긴 문장은 123장 규칙대로 후반 작업으로.

## 6. 질문 훅

```
Medium close-up, a man in a black t-shirt sitting on a folding chair in a garage,
looking at camera, single overhead work light, phone camera look.
He says: "Why does this cost ten times more?" No music.
```

**포인트:** 질문은 댓글을 부릅니다. 대사는 따옴표로, 화자 위치는 문장 앞에.

## 7. 움직임 훅

```
Low angle, a skateboard wheel rolling into frame and stopping hard at the lens,
concrete texture, harsh midday sun, motion blur at the edges.
SFX: a dry scrape then silence. No dialogue, no text.
```

**포인트:** 프레임 안으로 무언가 **들어오는** 움직임이 가장 강한 훅입니다.

## 8. 일상 파괴 훅

```
Wide phone shot of a tidy living room, then a dog sprints through the frame
knocking over a plant, handheld, natural daylight, chaotic and funny.
SFX: paws, crash, and a small yelp. No dialogue, no text.
```

**포인트:** 웃음은 파괴에서 나옵니다. 파괴의 **위치와 결과**를 구체적으로.

---

# B. 공감 문제 (9~14)

## 9. 아침의 혼란

```
Handheld medium shot of a cluttered kitchen at 7am, a man searching drawers while
toast smokes in the background, flat morning light, natural color.
SFX: drawer rummaging, toaster pop, muffled street noise. No dialogue.
```

**포인트:** 문제 장면은 **소품으로** 말합니다. "바쁘다"고 쓰지 말고 토스트를 태우세요.

## 10. 반복 노동

```
Static overhead shot of hands folding the same shirt four times in a row,
each fold slightly faster, neutral white background, even light.
SFX: fabric swishes in rhythm. No dialogue, no text.
```

**포인트:** 반복은 지루함의 시각적 증거입니다. 같은 동작 4회가 한 문장보다 강합니다.

## 11. 디지털 피로

```
Close-up of a face lit only by a phone screen at night, eyes closing slowly,
thumb still scrolling on the reflection, cool blue palette, dark room.
SFX: faint notification pings. No dialogue.
```

**포인트:** 화면광은 현대적 피로의 표준 이미지입니다.

## 12. 돈 문제

```
Medium shot at a kitchen table, receipts spread out, a woman highlighting numbers
with a pen, worried expression, overhead lamp light, muted palette.
SFX: paper rustle, pen scratching. No dialogue, no text.
```

**포인트:** 불안은 손과 종이로 표현하면 과장 없이 전달됩니다.

## 13. 공간 문제

```
Wide shot of a tiny apartment with clothes piled on a chair, camera slowly pans
across the mess, daylight from one small window, honest documentary look.
SFX: room tone, distant traffic. No dialogue.
```

**포인트:** "좁다"는 말보다 파노라마 한 번이 낫습니다.

## 14. 관계 문제

```
Two-shot across a sofa, two people on their phones, not talking, warm lamp light,
static camera, quiet tension.
SFX: room tone, a clock ticking. No dialogue.
```

**포인트:** 갈등은 대사 없이도 됩니다. 침묵과 시선으로.

---

# C. 단순 데모와 증거 (15~20)

## 15. 한 동작 데모

```
Close-up, a hand presses one button on a small device, an LED turns from red to
green, soft studio light, clean grey background, macro detail.
SFX: a crisp click and a soft chime. No dialogue, no text, no extra hands.
```

**포인트:** 데모는 **동작 1개, 결과 1개**. 두 개를 넣으면 둘 다 흐려집니다.

## 16. 전후 비교 (과장 없이)

```
Split screen, left side a crumpled shirt on a chair, right side the same shirt
neatly folded on a shelf, identical lighting both sides, static camera.
No text, no dialogue.
```

**포인트:** 같은 조건을 양쪽에 명시해야 조작처럼 보이지 않습니다. `identical lighting both sides`가 핵심.

## 17. 손이 제품을 다루는 장면

```
Overhead shot of hands opening a flat-pack box on a floor, parts laid out in
order, natural window light, casual home setting.
SFX: cardboard tearing, soft clinks. No dialogue, no text.
```

**포인트:** 개봉은 신뢰의 장면입니다. 부품이 **순서대로** 놓이면 "설명이 되네"가 됩니다.

## 18. 화면 속 화면

```
Close-up of a phone screen held in one hand, another finger taps a card, the
screen content is abstract and soft-focused, no readable text, warm indoor light.
SFX: a soft tap. No dialogue.
```

**포인트:** 앱 시연은 글자를 읽히려 하면 실패합니다. UI는 **흐리게**, 동작만 보여주세요.

## 19. 결과물 사용 장면

```
Medium shot of a woman carrying a tote bag through a busy street, bag swinging
naturally, handheld follow, late afternoon sun, realistic color.
SFX: city ambience, footsteps. No dialogue, no text.
```

**포인트:** 제품이 **쓰이는 모습**이 제품 컷보다 설득력 있습니다.

## 20. 숫자로 증명

```
Static shot of a kitchen scale display as a bowl is placed on it, digits settle,
shallow depth of field, clean light.
The display shows a short number. No dialogue, no other text.
```

**포인트:** 짧은 숫자는 렌더링 성공률이 높습니다. 단위까지 넣지 마세요.

---

# D. CTA와 엔딩 (21~24)

## 21. 자연스러운 CTA

```
Medium close-up, a woman standing in her doorway holding a small package, smiling
at camera, warm evening light, handheld.
She says: "Link is right here." No music, room tone.
```

**포인트:** CTA는 **행동 하나 + 장소 하나**. "지금 바로 아래 링크에서 확인하세요"는 길어서 깨집니다.

## 22. 로고 엔딩

```
Static shot, a single word appears centered on a warm cream background with a soft
light sweep, then holds still. No dialogue, no music, no other elements.
```

**포인트:** 엔딩 카드는 1단어. 나머지는 편집기에서 얹는 편이 안전합니다.

## 23. 여운 엔딩

```
Wide shot, a person walking away down a tree-lined street at dusk, camera static,
leaves moving in the wind, muted warm palette.
SFX: wind, distant birds. No dialogue, no text.
```

**포인트:** CTA가 필요 없는 브랜드 영상은 여운으로 끝냅니다.

## 24. 루프 엔딩

```
Close-up of a hand reaching for the same glass jar seen at the start, identical
framing, identical light, the loop returns to the first frame.
SFX: the same thud from the opening. No dialogue, no text.
```

**포인트:** 첫 프레임과 같은 구도로 끝내면 자동 반복 재생에서 이탈이 줄어듭니다.

---

# E. 유튜브·롱폼 (25~30)

## 25. 인트로 훅 (0~5초)

```
Medium shot, a man in a workshop holding a broken object, hard side light,
dark background, cinematic look. He says: "This took three months to fix."
No music under the line, then a low pulse begins.
```

**포인트:** 롱폼은 5초 안에 **약속**을 해야 합니다. 숫자·기간·결과를 첫 문장에.

## 26. 브이로그 오프닝

```
Handheld wide shot of a person opening curtains in a small apartment, morning
light flooding in, camera follows them to a kitchen counter, natural color.
Ambience: birds, kettle, quiet city. No dialogue.
```

**포인트:** 브이로그는 "어디서 시작하는지"를 먼저 보여줍니다. 하루의 좌표를 정하는 장면.

## 27. 튜토리얼 단계

```
Static top-down shot of hands arranging three items on a workbench in a row,
each item placed deliberately, bright even light, clean background.
No text, no dialogue.
```

**포인트:** 단계는 **한 샷에 하나**. 편집에서 자막으로 번호를 붙입니다.

## 28. 비교 리뷰

```
Two-shot of two similar products side by side on a wooden table, camera slowly
trucks right between them, soft window light, neutral color.
No text, no dialogue.
```

**포인트:** 비교는 카메라 이동으로 시선을 넘깁니다. 두 제품을 동시에 보여주면 차이가 안 보입니다.

## 29. 스토리 비트

```
Close-up of a hand hesitating over a switch, then pressing it, a warm light turns
on in the background, shallow depth of field, low-key lighting.
SFX: a click and a soft hum. No dialogue.
```

**포인트:** 결정의 순간은 손으로 찍습니다. 얼굴보다 손이 더 많은 정보를 담습니다.

## 30. 아웃트로 카드

```
Static shot, an open window at night with curtains moving, city lights outside,
camera locked off, cool blue palette with one warm lamp.
SFX: distant traffic, soft wind. No dialogue, no text.
```

**포인트:** 다음 영상으로 넘길 여백. 유튜브 엔드카드가 올라갈 자리를 비워 두세요.

---

## 30초 릴스의 6샷 캐던스

한 번에 30초를 뽑지 않습니다. Omni는 15초까지이므로 **두 번 뽑아 붙이는 것**이 기본입니다.

| 샷 | 구간 | 역할 | 프롬프트에 넣을 것 |
| --- | --- | --- | --- |
| 1 | 0~5s | 훅 | 손·얼굴·충격음 중 하나 |
| 2 | 5~10s | 맥락 | 장소, 문제의 증거 소품 |
| 3 | 10~15s | 인물 | 표정 · 감정의 중심 |
| 4 | 15~20s | 디테일 | 질감·매크로·제품 클로즈업 |
| 5 | 20~25s | 결과 | 변화, 전후, 사용 장면 |
| 6 | 25~30s | CTA·여운 | 한 단어, 또는 빈 공간 |

**시각 언어를 먼저 고정하세요.** GitHub의 스토리보드 가이드가 가장 강조하는 것은 이것입니다: 여섯 샷이 각각 예뻐도 서로 안 맞으면 편집이 안 됩니다. 그래서 첫 줄에 공통 규격을 박아 넣습니다.

```
Visual theme for every shot: warm cream and espresso palette, soft window light,
35mm look, subtle film grain, locked-off or very slow push-ins, 9:16 vertical.
```

이 문장을 **6개 샷 프롬프트 모두에 복사**하세요. 귀찮지만 이게 전부입니다.

---

## 플랫폼별로 달라지는 것

| 항목 | TikTok | Instagram Reels | YouTube Shorts | YouTube 롱폼 |
| --- | --- | --- | --- | --- |
| 화면 | 9:16 | 9:16 (4:5 피드도) | 9:16 | 16:9 |
| 훅 길이 | 1초 | 1~2초 | 1~2초 | 5초 |
| 자막 위치 | 중앙~하단 | 중앙 | 중앙 | 하단 |
| 소리 | 트렌드 사운드 의존 | 음악+대사 | 대사 중심 | 대사·나레이션 중심 |
| 길이 감각 | 7~15초 | 15~30초 | 15~60초 | 3~10분 |

공통점 하나: **세로 영상은 자막·UI가 아래쪽을 가립니다.** 얼굴과 손을 하단 20%에 두지 마세요.

---

## 9:16 수직 문법 5원칙

1. **가로를 잘라 쓰지 않습니다.** 좌우가 잘린 구도가 아니라, 위아래로 층을 만듭니다(아래: 바닥·손 / 중간: 인물 / 위: 창문·계단·목적지).
2. **한 샷에 주 대상 1개.** 인물 둘을 양 끝에 밀어 넣지 말고, 깊이·어깨 너머·반사로 겹칩니다.
3. **전신 동작 전에 넓혀 둡니다.** 서기·돌기·뛰기 전에는 pull back이나 tilt로 머리·발 공간을 확보합니다.
4. **빈 공간에 기능을 줍니다.** 위쪽 여백은 "거리·기다림·목적지"여야 하고, 그냥 비어 있으면 안 됩니다.
5. **가로 이동은 짧게.** pan·truck은 이동 거리를 줄이고 도착 지점을 화면 안에 남깁니다.

---

### 참고한 공식 문서 및 GitHub 오픈소스 출처

- cliprise/awesome-ai-ugc-video-prompts — UGC 6단계, 훅 설계, 가짜 체험 금지 원칙: https://github.com/cliprise/awesome-ai-ugc-video-prompts
- aicontentskills/ai-video-storyboard-skill — 30초 6샷 캐던스, 시각 언어 고정, 후반 체크리스트: https://github.com/aicontentskills/ai-video-storyboard-skill
- CyberJ0605/cinematic-video-prompt-engineer-skill — 9:16 적응 시스템(구도·무빙·실패 점검): https://github.com/CyberJ0605/cinematic-video-prompt-engineer-skill
- rediumvex/ai-video-generator-claude — 숏폼 훅 중심 프롬프트 스킬(MIT): https://github.com/rediumvex/ai-video-generator-claude
- Gemini API — Gemini Omni Flash 가이드(길이·화면비·오디오): https://aistudio.google.com/docs/omni
- Google Blog — Gemini Omni 1.2 Flash 발표: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/
