# 132. 커머셜 제품 광고 JSON·멀티샷 프롬프트 30선

> **JSON은 모델에게 주는 명령서가 아니라, 내가 헷갈리지 않으려고 쓰는 설계도입니다. 설계도가 맞으면 프롬프트는 짧아집니다.**

---

## Omni에서 JSON을 쓰는 올바른 방식

두 가지를 먼저 구분해야 합니다.

1. **설계도로서의 JSON** — 제품·샷·오디오·금지를 한 파일에 정리. 이건 여러분과 편집자가 봅니다. 재사용과 수정이 쉽습니다.
2. **입력으로서의 JSON** — Omni에 그대로 넣는 것. Omni는 JSON을 읽지만, 이 모델의 강점은 **자연어 의도 이해**입니다. 그래서 실무에서는 두 가지를 섞습니다.

**권장 형태:** 앞부분은 구조화된 블록(`FORMAT`, `[STYLE]`, `[SHOTS]`), 각 샷의 문장은 자연어. 이 방식이 재현성과 자연스러움을 동시에 잡습니다.

```
FORMAT: 15s / 5 shots / 16:9, premium skincare commercial, macro beauty cinematography.

[STYLE]
Glossy beauty-film aesthetic, warm champagne lighting, shallow depth of field,
soft highlight bloom, clean negative space.

[PRODUCT]
A frosted glass serum bottle with a matte silver cap, unbranded, no label text.

[SHOTS]
[00:00-00:03] Shot 1: ECU, one drop of serum falling from a pipette — slow push in.
[00:03-00:06] Shot 2: MACRO, droplet landing on a glass surface and spreading — locked off.
[00:06-00:09] Shot 3: CU, the bottle rotating against a warm gradient background — slow arc.
[00:09-00:12] Shot 4: MS, the bottle resting on stone with soft shadow — static.
[00:12-00:15] Shot 5: ECU, cap being twisted closed, final highlight — slow push in.

[AUDIO]
Soft glass-like chimes on each cut, low warm pad underneath. No dialogue, no voice-over.

[CONSTRAINTS]
Product shape and cap identical in every shot. No text, no logos, no hands except Shot 5.
```

**포인트:** `[00:00-00:03]` 같은 타임코드는 장식이 아니라 **컷 명령**으로 읽힙니다. 그리고 마지막 `Total` 대신 `FORMAT` 첫 줄에 총 길이·샷 수·화면비를 박아 둡니다.

---

## 확장 스키마 — 제품 광고용

71장(JSON 구조)의 기본 키를 광고 실무용으로 늘린 것입니다. 전부 쓸 필요는 없고, 빈 칸은 지웁니다.

```json
{
  "meta": { "duration": "15s", "shots": 5, "aspect": "16:9", "fps": 24 },
  "product": {
    "name": "",
    "type": "",
    "look": "",
    "material": "",
    "must_keep": ["shape", "cap", "color"]
  },
  "brand": { "tone": "", "palette": ["#"], "forbidden": [] },
  "look": { "style": "", "lighting": "", "lens": "", "grade": "" },
  "shots": [
    { "t": "0-3s", "size": "ECU", "move": "slow push in", "action": "", "audio": "" }
  ],
  "audio": { "music": "", "sfx": "", "dialogue": "" },
  "constraints": []
}
```

`must_keep`가 이 스키마의 핵심입니다. Omni에서 제품 형태가 흔들릴 때, 무엇을 유지해야 하는지 명시하는 칸입니다.

---

# A. 제품 JSON 10종

각 항목은 **그대로 넣을 수 있는 최소 형태**입니다. 브랜드명·실제 로고는 넣지 않았습니다(129장 규칙 5).

## 1. 스킨케어 세럼

```json
{ "meta": {"duration":"10s","shots":3,"aspect":"16:9"},
  "product": {"type":"frosted glass serum bottle, matte silver cap",
    "look":"unbranded, no label text","must_keep":["bottle shape","cap","frosted texture"]},
  "look": {"style":"macro beauty film","lighting":"warm champagne key from upper right, soft fill",
    "lens":"100mm macro, shallow DOF","grade":"warm highlights, clean shadows"},
  "audio": {"music":"low warm pad","sfx":"glass chime on each cut","dialogue":"none"},
  "constraints": ["no text","no logos","identical product in all shots"] }
```

## 2. 향수

```json
{ "meta": {"duration":"12s","shots":4,"aspect":"9:16"},
  "product": {"type":"rectangular clear glass perfume bottle, brushed gold cap",
    "look":"amber liquid, no label","must_keep":["faceted glass edges","cap"]},
  "look": {"style":"noir luxury","lighting":"single hard rim light from behind left, black background",
    "lens":"85mm, deep shadow falloff","grade":"low-key, amber highlights"},
  "audio": {"music":"single sustained cello note","sfx":"soft glass clink","dialogue":"none"} }
```

## 3. 무선 이어버드

```json
{ "meta": {"duration":"8s","shots":2,"aspect":"16:9"},
  "product": {"type":"matte black earbud case, rounded hinge",
    "look":"no branding","must_keep":["hinge line","matte finish","case proportions"]},
  "look": {"style":"tech macro","lighting":"hard specular rim from behind, dark reflective surface",
    "lens":"macro, razor-thin DOF","grade":"cool graphite with one warm accent"},
  "audio": {"sfx":"a single crisp magnetic click","music":"none","dialogue":"none"} }
```

## 4. 커피 원두

```json
{ "meta": {"duration":"10s","shots":3,"aspect":"16:9"},
  "product": {"type":"kraft paper coffee bag, folded top, no print",
    "must_keep":["bag fold","paper texture","matte kraft color"]},
  "look": {"style":"analog food film","lighting":"warm side window light, visible steam",
    "lens":"50mm, medium DOF","grade":"muted warm, slight film grain"},
  "audio": {"sfx":"beans pouring, paper crinkle","music":"soft acoustic guitar","dialogue":"none"} }
```

## 5. 모바일 앱 (UI 시연)

```json
{ "meta": {"duration":"10s","shots":3,"aspect":"9:16"},
  "product": {"type":"smartphone held in one hand",
    "look":"screen content abstract and blurred, no readable text"},
  "look": {"style":"candid lifestyle","lighting":"natural indoor daylight",
    "lens":"35mm, phone-camera feel","grade":"clean neutral"},
  "audio": {"sfx":"soft taps","music":"light minimal beat","dialogue":"none"} }
```

**포인트:** 앱은 UI를 읽히려 하면 반드시 깨집니다. `no readable text`를 처음부터 넣으세요.

## 6. 패션 아이템

```json
{ "meta": {"duration":"12s","shots":4,"aspect":"9:16"},
  "product": {"type":"oversized wool coat in oatmeal, no logo",
    "must_keep":["coat silhouette","fabric drape","button count"]},
  "look": {"style":"editorial fashion film","lighting":"soft window light, gentle contrast",
    "lens":"50mm, full-body framing","grade":"desaturated warm"},
  "audio": {"music":"slow fashion-house pulse","sfx":"fabric movement","dialogue":"none"} }
```

## 7. 식품 (완성 컷)

```json
{ "meta": {"duration":"8s","shots":2,"aspect":"16:9"},
  "product": {"type":"bowl of ramen, steam rising, egg halved"},
  "look": {"style":"food commercial","lighting":"backlit steam, side key on noodles",
    "lens":"macro 90mm","grade":"saturated warm, appetizing"},
  "audio": {"sfx":"slurp, broth pour","music":"none","dialogue":"none"} }
```

## 8. 가전

```json
{ "meta": {"duration":"15s","shots":5,"aspect":"16:9"},
  "product": {"type":"compact white air purifier, cylindrical",
    "must_keep":["cylinder shape","grille pattern","control ring"]},
  "look": {"style":"clean product film","lighting":"high-key studio, soft gradient background",
    "lens":"50mm","grade":"neutral white with soft grey shadow"},
  "audio": {"sfx":"low hum, soft whoosh of air","music":"minimal tech pad","dialogue":"none"} }
```

## 9. 자동차 (부분 컷)

```json
{ "meta": {"duration":"12s","shots":4,"aspect":"16:9"},
  "product": {"type":"dark grey sedan, unbranded, no plate text",
    "must_keep":["body line","wheel design","headlight shape"]},
  "look": {"style":"automotive commercial","lighting":"long strip reflections on body panels",
    "lens":"wide 24mm, low angle","grade":"cool metallic, deep blacks"},
  "audio": {"sfx":"door thunk, engine start","music":"low cinematic pulse","dialogue":"none"} }
```

## 10. 구독 서비스 (개념 광고)

```json
{ "meta": {"duration":"10s","shots":3,"aspect":"9:16"},
  "subject": {"type":"one person in a quiet apartment"},
  "look": {"style":"lifestyle documentary","lighting":"warm lamp + screen glow",
    "lens":"35mm, handheld","grade":"muted warm"},
  "audio": {"sfx":"notifications fading out","music":"soft ambient","dialogue":"one short line"} }
```

**포인트:** 서비스는 제품 컷이 없습니다. 대신 **변화 전후의 표정**이 제품입니다.

---

# B. 멀티샷 FORMAT 10종

## B1. 6샷 15초 제품 광고 (기본형)

```
FORMAT: 15s / 6 shots / 16:9, premium product ad, clean studio look.
[STYLE] Seamless pale grey background, soft even lighting, subtle reflections.
[PRODUCT] Unbranded matte black earbud case.
[SHOTS]
[00:00-00:02] Shot 1: ECU lid hinge closed — static, hard rim light.
[00:02-00:04] Shot 2: MACRO surface texture sliding past — slow truck right.
[00:04-00:07] Shot 3: MS case rotating on glass — slow arc.
[00:07-00:10] Shot 4: CU lid opening, buds inside — locked off.
[00:10-00:13] Shot 5: MS case in a palm, thumb closing it — handheld.
[00:13-00:15] Shot 6: CU final highlight on the closed case — static.
[AUDIO] Magnetic clicks on cuts, low warm pad. No dialogue, no music swell.
[CONSTRAINTS] One camera move and one action per shot. No text, no logos.
```

## B2. 3샷 15초 (가장 안정적)

```
FORMAT: 15s / 3 shots / 16:9, luxury fragrance ad, low-key noir.
[SHOTS]
[00:00-00:05] Shot 1: Wide, empty dark room with one shaft of light — static.
[00:05-00:10] Shot 2: MS, bottle enters the light beam — slow dolly in.
[00:10-00:15] Shot 3: ECU, light sliding across the cap — locked off.
[AUDIO] One sustained low note, a single glass clink at 10s. No dialogue.
```

**포인트:** 샷이 적을수록 한 샷의 완성도가 올라갑니다. 처음이라면 3샷부터.

## B3. 5샷 15초 문제-해결

```
FORMAT: 15s / 5 shots / 9:16, problem-solution ad, handheld realism.
[SHOTS]
[00:00-00:03] Shot 1: CU cluttered desk, hands searching — handheld.
[00:03-00:06] Shot 2: MS person sighing, phone in hand — static.
[00:06-00:09] Shot 3: CU one tap on a device — macro, sharp click.
[00:09-00:12] Shot 4: MS tidy desk, same person exhaling — static.
[00:12-00:15] Shot 5: CU hand placing device down — locked off.
[AUDIO] Room tone, one sigh, one click, room tone returning quieter.
```

## B4. 언박싱 6샷

```
FORMAT: 15s / 6 shots / 9:16, unboxing, natural home light.
[SHOTS]
[00:00-00:02] Shot 1: CU box seam, fingers pulling tape — handheld.
[00:02-00:05] Shot 2: Top-down, lid lifting — static.
[00:05-00:08] Shot 3: Top-down, parts laid out in order — static.
[00:08-00:11] Shot 4: CU hands assembling one joint — macro.
[00:11-00:13] Shot 5: MS finished object on the table — static.
[00:13-00:15] Shot 6: CU same object, final look — slow push in.
[AUDIO] Tape tear, cardboard, soft clinks, a satisfied exhale. No dialogue.
```

## B5. 전후 비교 4샷

```
FORMAT: 12s / 4 shots / 16:9, before-after comparison, identical conditions.
[SHOTS]
[00:00-00:03] Shot 1: MS left object, flat daylight — static.
[00:03-00:06] Shot 2: Cut to same framing, right object — static.
[00:06-00:09] Shot 3: Split composition, both halves moving — static.
[00:09-00:12] Shot 4: Pull back to reveal both — slow dolly out.
[CONSTRAINTS] Identical lighting, identical camera height in shots 1 and 2.
```

## B6. 3x3 분할 (한 소재의 아홉 시점)

```
FORMAT: 15s / 1 frame / 16:9, 3x3 split screen.
Generate a 3x3 split screen from the same subject: a hand pouring coffee.
Make each cell different — vary perspective, composition, zoom, angle, and camera
movement (some static, some moving). Include extreme close-ups with detailed
texture. Keep it photorealistic, handheld, raw. Only natural sounds.
```

**포인트:** 이 형식은 "여러 샷을 한 번에" 뽑는 우회로입니다. 셀마다 다른 시점을 요구하세요.

## B7. 스톱모션 조립 (첫/끝 프레임)

```
First frame: an empty flat colored surface. Last frame: a finished paper-collage
composition of five cut-out elements.
Animate the assembly: each element slides in and locks into place one by one,
stop-motion feel, hard shadows, no fades, no slow zoom.
9:16, 5 seconds, 24fps, silent.
```

**포인트:** Omni의 첫/끝 프레임 보간은 "A에서 B까지 어떻게 갈지"를 지정하는 기능입니다. GitHub의 B-롤 스킬이 쓰는 방식 그대로, **빈 화면 → 완성 화면**을 주면 조립 애니메이션이 됩니다.

## B8. 원테이크 공간 소개

```
FORMAT: 15s / 1 continuous shot / 16:9, single take, no cuts.
First-person walk from a doorway through a small studio apartment:
entry → kitchen → desk by the window → balcony. Camera always moving forward,
never turning back, one gentle turn at each room transition.
Late afternoon light, warm practicals, quiet room tone. No people on camera.
```

**포인트:** 부동산·숙소·매장 소개에 최적. 경로를 화살표로 나열하는 것이 핵심입니다.

## B9. 리스트형 (숫자·알파벳)

```
FORMAT: 15s / rapid sequence / 9:16, list format.
The video shows items starting with each letter of the alphabet, one item per
letter sitting on a wooden table, lower third showing the letter, one item at a
time, rapid fire. Last frame: a slip of paper with the word "END".
[AUDIO] One short percussive hit per item. No narration.
```

**포인트:** 짧은 글자·숫자는 성공률이 높습니다. 문장은 금지.

## B10. 대화형 제품 데모 (얼굴 없이)

```
FORMAT: 12s / 4 shots / 9:16, hands-only demo, no face.
[SHOTS]
[00:00-00:03] Shot 1: CU hands opening a small device — static.
[00:03-00:06] Shot 2: CU one button pressed, LED red to green — macro.
[00:06-00:09] Shot 3: MS device placed on a desk, screen glow — slow push in.
[00:09-00:12] Shot 4: Top-down, hand withdrawing from frame — locked off.
[AUDIO] Click, soft chime, room tone. One short line of dialogue, voice only.
```

**포인트:** 얼굴을 넣지 않으면 일관성 관리가 훨씬 쉬워집니다. 처음 광고를 만들 때 권합니다.

---

# C. 훅·CTA JSON 조각 10종

샷 하나를 바꿀 때 쓰는 부품입니다. 위 JSON의 `shots` 배열에 끼워 넣으세요.

| # | 이름 | 조각 |
| --- | --- | --- |
| 1 | 충격 훅 | `{"t":"0-2s","size":"ECU","action":"hand slams object on counter","audio":"sharp thud"}` |
| 2 | 얼굴 훅 | `{"t":"0-2s","size":"CU","action":"person leans into lens","audio":"one short line"}` |
| 3 | 결과 훅 | `{"t":"0-2s","size":"ECU","action":"finished result revealed","audio":"sizzle"}` |
| 4 | 실패 훅 | `{"t":"0-2s","size":"CU","action":"object collapses","audio":"clatter"}` |
| 5 | 숫자 훅 | `{"t":"0-2s","size":"static","action":"three objects in a row","text":"3"}` |
| 6 | 루프 훅 | `{"t":"0-2s","size":"CU","action":"same framing as last shot"}` |
| 7 | 손 CTA | `{"t":"12-15s","size":"CU","action":"hand points toward lower frame","audio":"room tone"}` |
| 8 | 문 CTA | `{"t":"12-15s","size":"MS","action":"person holds object in doorway","audio":"one short line"}` |
| 9 | 카드 CTA | `{"t":"13-15s","size":"static","action":"one word appears","text":"one word"}` |
| 10 | 여운 CTA | `{"t":"12-15s","size":"wide","action":"person walks away","audio":"wind"}` |

---

## 샷 수와 길이의 실측 감각

GitHub의 멀티샷 가이드가 정리한 실측값입니다. **Seedance 2.0 기준 측정**이므로 Omni에 그대로 적용되지는 않지만, "샷이 많을수록 실패율이 오른다"는 경향은 모델을 가리지 않습니다.

| 패턴 | 길이 | 샷 수 | 메모 |
| --- | --- | --- | --- |
| 3샷 / 15초 | 15s | 3 | 샷당 5초. 완성도 최고 |
| 5샷 / 15초 | 15s | 5 | 품질·밀도 균형점 |
| 6샷 / 15초 | 15s | 6 | 샷당 2.5초. 광고 다수 |
| 7샷 / 15초 | 15s | 7 | 상한선. 재생성 각오 |
| 14~15 비트 / 15초 | 15s | 14~15 | 비트 싱크형. 품질 편차 큼 |
| 실무 권고 | — | 3~5 | "5샷을 넘으면 혼탁해진다" |

**Omni에 적용한 권장값:**

- **첫 시도: 3~5샷 / 10~15초.** 6샷 이상은 참조 이미지가 확실할 때.
- **3초 미만 샷에는 대사를 넣지 마세요.** 입모양이 압축되어 어긋납니다.
- **음악이 끊기면 안 되는 광고는 한 번에 뽑으세요.** 두 번 뽑아 붙이면 템포와 키가 반드시 어긋납니다.

---

## 텍스트·로고가 깨질 때

| 증상 | 대응 |
| --- | --- |
| 로고가 녹는다 | 로고를 프롬프트에 넣지 말고 후반 합성. 참조 이미지는 "형태 유지"용으로만 |
| 긴 카피가 깨진다 | 1~2단어로 줄이거나, 영상에는 넣지 않고 편집기에서 |
| UI 글자가 깨진다 | `no readable text` + 화면을 흐리게(`soft-focused screen`) |
| 숫자가 바뀐다 | 숫자를 하나만, 크게, 중앙에 |
| 한글이 뭉개진다 | 2~6자까지가 안전. 그 이상은 자막으로 |

123장의 규칙과 같습니다. **글자는 짧을수록, 위치는 중앙일수록, 개수는 적을수록** 맞습니다.

---

## 참조 이미지 6장 운용 (제품 광고)

Omni의 참조 상한은 6장입니다(122장). 광고에서는 이렇게 나눕니다.

| 장수 | 무엇 | 왜 |
| --- | --- | --- |
| 3장 | 제품: 정면·측면·디테일 | 형태·재질 고정 |
| 2장 | 인물: 얼굴·전신 | 손·얼굴 일관성 |
| 1장 | 배경·조명 레퍼런스 | 톤 통일 |

제품만 쓸 때는 6장을 전부 제품에 써도 됩니다. 다만 **각도가 다른 6장**이어야 하고, 같은 각도 6장은 의미가 없습니다.

---

## 비용 계산 (2026년 11월 기준)

118장 가격표로 계산한 실제 숫자입니다.

| 작업 | 계산 | 비용 |
| --- | --- | --- |
| 15초 720p 한 번 | 15 × $0.07 | 약 $1.05 |
| 5샷 광고를 3번 재생성 | $1.05 × 3 | 약 $3.15 |
| 같은 광고를 샷별로 5번 뽑기 | $0.35 × 15 | 약 $5.25 |
| 360p로 구도 확인 후 1회만 1080p | 초안 + 업스케일 | 가장 저렴 |

**결론:** 멀티샷은 **한 번에 뽑는 것이 싸고, 샷별로 쪼개는 것이 비쌉니다.** 대신 쪼개면 실패한 샷만 다시 뽑을 수 있습니다. 판단 기준은 "샷 하나가 망했을 때 전체를 다시 뽑을 여유가 있는가"입니다.

---

### 참고한 공식 문서 및 GitHub 오픈소스 출처

- Gemini API — Gemini Omni Flash 가이드(참조 이미지·길이·가격): https://aistudio.google.com/docs/omni
- Google Cloud — Generate videos from references: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references
- sarpstar/seedance2.0-rehber — 멀티샷 FORMAT 템플릿, 샷 수·길이 실측표, 텍스트 실패(MIT): https://github.com/sarpstar/seedance2.0-rehber
- Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt — Omni 스토리보드·3x3 분할·리스트형 사례: https://github.com/Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt
- pyang5166/gbro-collage-broll — 첫/끝 프레임 조립 애니메이션, 9:16 5초 무음 규격(MIT): https://github.com/pyang5166/gbro-collage-broll
- aicontentskills/ai-video-storyboard-skill — 시각 언어 고정과 후반 체크리스트: https://github.com/aicontentskills/ai-video-storyboard-skill
