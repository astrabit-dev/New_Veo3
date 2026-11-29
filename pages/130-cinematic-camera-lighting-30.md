# 130. 시네마틱 카메라·조명 마스터 프롬프트 30선

> **화면이 밋밋한 이유는 대개 두 가지입니다. 카메라가 아무 일도 안 하거나, 카메라가 두 가지 일을 동시에 하거나.**

---

## 먼저 외울 규칙 3개

GitHub의 시네마틱 프롬프트 저장소들이 공통으로 말하는 규칙은 세 문장으로 줄어듭니다.

1. **한 샷에 카메라 무빙은 1개.** "dolly in하면서 pan하고 tilt up"은 카메라 혼란(camera chaos)을 만듭니다. 무빙이 두 개 필요하면 샷을 나눕니다.
2. **한 샷에 행동 동사는 1개.** 걷기와 돌아보기와 앉기를 한 샷에 넣으면 모델은 셋 중 하나만 합니다.
3. **기술 용어는 뒤에, 내용은 앞에.** `Medium close-up, low angle, a woman in a grey coat stops at the platform edge, ...`처럼 **무엇을 보여줄지 먼저**, 카메라 용어는 그 뒤에 붙입니다. 중요한 지시를 문장 뒤쪽에 묻으면 무시되기 쉽습니다.

### 기본 뼈대

```
[샷 크기 + 앵글], [주체 + 외형], [행동 1개], [장소 + 시간], [조명], [무빙 1개], [스타일 + 색], [무드], [금지 문장]
```

예시 하나를 끝까지 써 보면 이렇게 됩니다.

```
Medium close-up, low angle, a woman in a grey wool coat steps to the edge of a
subway platform, fluorescent light from above, slow dolly in, muted cool palette,
tense mood, shallow depth of field. No text, no dialogue.
```

이 한 줄에서 요소를 하나씩 바꾸는 것이 이 장의 30선입니다. **전부 새로 쓰지 말고, 뼈대는 그대로 두고 한 칸만 갈아 끼우세요.**

---

# A. 카메라 무빙 (1~10)

## 1. Slow dolly in — 깨달음

```
Medium close-up, a man in his forties reading a letter at a kitchen table,
his eyes stop moving across the page, slow dolly in, soft window light from the
left, warm muted palette, quiet realization. No text, no dialogue.
```

**포인트:** 앞으로 밀면 감정이 좁혀집니다. 깨달음·발견·집중 장면의 기본값입니다.

## 2. Slow dolly out — 고립

```
Wide shot, a single figure standing in an empty parking garage, slow dolly out
revealing rows of empty pillars around them, cold overhead lighting, desaturated
blue palette, lonely mood. No text, no dialogue.
```

**포인트:** 뒤로 빠지면 인물이 작아지고 공간이 커집니다. 결말·이별·상실에 씁니다.

## 3. Arc shot — 인물 소개

```
Medium shot, a street musician tuning a guitar, camera arcs slowly around her
from front to three-quarter back, golden hour side light, warm palette,
intimate mood. No text, no dialogue.
```

**포인트:** 호를 그리면 인물이 "전시"됩니다. 단, 좁은 실내에서는 큰 궤도가 벽을 드러내므로 짧게.

## 4. Crane up — 규모

```
Wide shot, a lone hiker on a ridge at dawn, camera rises slowly to reveal the
valley and cloud layer below, cool blue and pale gold palette, awe.
No text, no dialogue.
```

**포인트:** 위로 올리면 결론을 내는 느낌. 오프닝보다 **엔딩**에 쓸 때 강합니다.

## 5. Tilt up — 위계

```
Low angle, a child looking up, camera tilts slowly up a tall library shelf to the
ceiling light, diffuse daylight, warm dust motes, curious mood. No text, no dialogue.
```

**포인트:** 시선을 따라 올라가면 "저것이 크다"가 전달됩니다. 공포에서는 반대로 내려 쓰면 위협이 됩니다.

## 6. Side tracking — 이동

```
Medium full shot, a courier walking fast through a covered market, camera tracks
alongside at his pace, practical stall lights, handheld micro-shake,
documentary feel. No text, no dialogue.
```

**포인트:** 이동을 따라가면 속도가 생깁니다. 배경이 흐르므로 장소 설명에도 유효합니다.

## 7. Follow / over-the-shoulder — 몰입

```
Over-the-shoulder following shot, a woman walking down a narrow corridor toward a
door with light under it, camera follows behind her shoulder, dim wall sconces,
slow push, suspenseful mood. No text, no dialogue.
```

**포인트:** 관객을 등 뒤에 세우면 "같이 들어가는" 느낌이 납니다. 공포·탐색의 표준.

## 8. Whip pan — 전환

```
Two people arguing across a kitchen island, whip pan from one face to the other,
harsh overhead light, high contrast, clipped energy. No text, no dialogue.
```

**포인트:** 휘두르는 팬은 컷처럼 쓰입니다. 15초 안에 리듬을 끊고 싶을 때 한 번만.

## 9. Dolly zoom — 인식의 붕괴

```
Medium shot of a woman standing still in a hallway while the background appears to
stretch and compress behind her, dolly zoom, cold fluorescent light, anxious mood.
No text, no dialogue.
```

**포인트:** 멀미 효과(vertigo). 남용하면 B급처럼 보이니 한 편에 한 번.

## 10. Route one-take — FPV 경로

```
First-person FPV drone, single continuous shot without cuts, always flying forward,
never turning back. Route: burst out of a parking garage into rain-soaked street →
skim under a pedestrian bridge → rise along a glass tower and stop at a rooftop
garden. Blue hour, wet reflections, no people looking at camera.
```

**포인트:** GitHub의 FPV 가이드가 강조하는 것은 **경로를 화살표로 나열**하는 것입니다. "지나간다"가 아니라 "A → B → C"로 적어야 끊기지 않습니다.

---

# B. 앵글·렌즈·프레이밍 (11~18)

## 11. Low angle hero

```
Low angle, medium close-up, a nurse in scrubs pushing through double doors,
camera slightly below eye level looking up, hard corridor light, determined mood.
No text, no dialogue.
```

**포인트:** 힘·결의. 얼굴 아래에서 올려 보면 턱 선이 강조됩니다.

## 12. High angle small

```
High angle wide shot, a student sitting alone at a long exam desk, camera looks
down steeply, flat overhead light, cool palette, isolated mood. No text, no dialogue.
```

**포인트:** 내려 보면 작아집니다. 같은 인물도 앵글로 힘이 뒤집힙니다.

## 13. Worm's-eye

```
Worm's-eye view from ground level, a marathon runner passing close to camera,
legs and shoes filling the frame first, low sun flare, gritty energy.
No text, no dialogue.
```

**포인트:** 땅에서 올려 보면 거대함과 속도가 동시에 생깁니다. 스포츠·제품에 유효.

## 14. Dutch tilt

```
Dutch angle, medium shot, a detective standing in a doorway holding a file,
tilted frame, single cold lamp behind, deep shadows, uneasy mood.
No text, no dialogue.
```

**포인트:** 기울이면 불안합니다. 기울기를 5~10도로 유지하면 세련되고, 크게 주면 만화처럼 됩니다.

## 15. Top-down flat lay

```
Top-down overhead shot, a wooden desk with a notebook, a cup of coffee, and a pair
of glasses arranged neatly, soft daylight from one side, muted palette, calm mood.
No text, no dialogue.
```

**포인트:** 제품·요리·데스크 셋업의 기본. 카메라를 고정하고 소품만 움직이면 안정적입니다.

## 16. Over-the-shoulder dialogue

```
Over-the-shoulder shot from behind a man in a suit, facing a woman across a small
table in a glass-walled office, soft window light on her face, shallow depth of
field, restrained tension. No text, no dialogue.
```

**포인트:** 대화는 정면 두 명보다 어깨 너머가 자연스럽습니다. 말하는 사람보다 듣는 사람 얼굴에 초점을 두세요.

## 17. POV

```
Point-of-view shot, hands opening a cardboard box on a kitchen counter, the box
lid lifting into frame, warm overhead light, excited curiosity. No text, no dialogue.
```

**포인트:** 1인칭은 손과 시선이 함께 있어야 성립합니다. 손이 안 나오면 그냥 주관 샷이 됩니다.

## 18. Macro + rack focus

```
Extreme close-up macro, water droplets sliding down a green leaf, focus racks from
the near droplet to the leaf veins behind, soft backlight, high detail, quiet mood.
No text, no dialogue.
```

**포인트:** 포커스 이동은 시선을 옮기는 가장 조용한 방법입니다. 3초 안에 한 번만.

---

# C. 조명 (19~26)

조명은 "밝다/어둡다"가 아니라 **방향·세기·무엇에 닿는가·무엇이 어두워지는가**로 씁니다. CyberJ0605 저장소의 압축 템플릿을 한국어로 옮기면 이 네 칸입니다.

```
키 라이트: {방향}에서 {하드/소프트}로, {얼굴/손/테이블/제품}에만 닿음
필 라이트: 매우 약하게, {어깨/옷/어두운 부분}의 윤곽만 남기고 그림자를 지우지 않음
림 라이트: {머리카락/귀/어깨/제품 모서리}를 분리
배경: {연기/먼지/비/커튼} 속 볼류메트릭 빛줄기
의미: 이 명암이 {긴장/비밀/압박/고독/친밀}을 만든다
```

## 19. Golden hour backlight

```
Medium shot of a woman turning her face toward a low sun on a rooftop, strong warm
backlight rimming her hair, lens flare at the edge, soft fill on her face,
amber palette, hopeful mood. No text, no dialogue.
```

**포인트:** 역광 + 약한 정면 보광. 이 조합이 "따뜻한 영화"의 8할입니다.

## 20. Blue hour

```
Wide shot of a bridge over a river just after sunset, streetlamps coming on,
deep blue ambient light with small warm practicals, calm melancholy.
No text, no dialogue.
```

**포인트:** 해 진 직후 20분. 파란 환경광 + 따뜻한 점광원의 대비가 핵심입니다.

## 21. Single candle — chiaroscuro

```
Close-up of a face lit only by a single candle below and to the side, most of the
frame falling into black, small flame reflected in one eye, ominous mood.
No text, no dialogue.
```

**포인트:** 광원이 하나면 그림자가 주인공이 됩니다. 공포·시대극의 기본값.

## 22. Rembrandt

```
Three-quarter portrait of an older man in a dark studio, single soft key from the
upper left creating a small triangle of light under his eye, deep falloff on the
other cheek, contemplative mood. No text, no dialogue.
```

**포인트:** 고전 초상. 다큐 인터뷰의 얼굴에도 그대로 씁니다.

## 23. High-key studio product

```
Product on a seamless pale grey surface, bright even high-key studio lighting,
soft reflection beneath, gentle gradient background, clean minimal mood.
No text, no logos, no hands.
```

**포인트:** 제품은 어둡게 찍으면 고급, 밝게 찍으면 깨끗합니다. 카테고리로 고르세요.

## 24. Neon practical night

```
Medium shot of a young man waiting under a shop awning at night, neon signs
providing pink and cyan light on his face, wet asphalt reflections behind him,
handheld slight shake, neon-noir mood. No text, no dialogue.
```

**포인트:** 실내 조명(practical)은 현실감을 만듭니다. 네온은 얼굴 한쪽만 물들여야 촌스럽지 않습니다.

## 25. Volumetric god rays

```
Wide shot of a forest path with shafts of morning light cutting through mist
between the trees, dust and fog visible in the beams, cool green palette, serene
and majestic mood. No text, no dialogue.
```

**포인트:** 빛줄기는 **매질(안개·먼지·연기)이 있어야** 보입니다. 매질을 빼면 그냥 밝은 하늘입니다.

## 26. Silhouette + hard side-top

```
Silhouette of a man in a hat standing in a lit doorway, hard light from above and
behind carving his outline, smoke in the air, all detail lost except the rim,
menacing mood. No text, no dialogue.
```

**포인트:** 실루엣은 정보를 지웁니다. 얼굴을 감추고 싶을 때 가장 강한 도구입니다.

---

# D. 조합 마스터 (27~30)

## 27. 제품 히어로 + orbit

```
Macro product shot of a matte black wireless earbud case on a dark reflective
surface, slow 360 orbit, single hard rim light from behind left, everything else
falling to black, specular highlights sliding across the hinge. No text, no
logos, no hands.
```

**포인트:** 어두운 배경 + 림 라이트 + 회전. 제품 광고에서 가장 재현성이 높은 조합입니다.

## 28. 감정 클로즈업 — 감정을 순서로

```
Close-up of a woman's face, she listens, her eyes widen slightly, then her jaw
tightens, then she exhales and looks down, static camera, soft side light,
shallow depth of field. No dialogue, no crying, no smiling.
```

**포인트:** "슬픔"이라고 쓰면 과장됩니다. **감정을 3단계 동작으로 쪼개고** 원하지 않는 반응은 금지 문장으로 막습니다.

## 29. 공포 복도

```
Handheld shot moving slowly forward down a narrow apartment corridor, one door at
the end slightly open with darkness behind it, single flickering ceiling light,
cool desaturated palette, oppressive silence. No people, no text, no dialogue.
```

**포인트:** 공포는 보여주지 않는 것이 강합니다. "사건은 4초에 왼쪽 두 번째 문이 완전히 열린다"처럼 **위치와 시점**을 지정하면 사건이 실제로 일어납니다.

## 30. 액션 추격

```
Low angle tracking shot, a man in a wet jacket sprinting through a night market
alley, camera tracks backward ahead of him, hard practical lights strobing past,
motion blur on the edges, teal and orange palette, urgent mood.
No text, no dialogue.
```

**포인트:** 추격은 **카메라가 앞에서 뒤로** 가며 찍어야 얼굴이 보입니다. 뒤에서 따라가면 등만 보입니다.

---

## 9:16 세로 화면에서 무빙 고르기

같은 무빙도 세로에서는 다르게 작동합니다. GitHub의 9:16 적응 문서가 정리한 기준을 요약하면 이렇습니다.

| 세로에서 강한 무빙 | 이유 |
| --- | --- |
| Dolly in/out, tilt up/down, crane up/down, follow | 세로 축(위아래·앞뒤)과 맞기 때문 |
| OTS, push past, rack focus | 깊이를 만들면서 화면을 채우기 때문 |
| 짧은 pan, 짧은 side tracking | 이동 거리를 줄이고 도착 지점을 화면 안에 남겨야 함 |

| 세로에서 피할 것 | 대신 |
| --- | --- |
| 큰 orbit(360도) | 좁은 실내에서는 얕은 arc로 |
| 좌우로 긴 truck/slider | depth 이동으로 바꾸고 피사체를 중앙에 재정착 |
| 얼굴 타이트 + 전신 퇴장 요구 | 동작 전에 pull back 또는 컷으로 넓히기 |

그리고 세로는 **가로 화면을 잘라 쓴 것이 아닙니다.** 중앙의 행동 통로를 중심으로 다시 구성해야 합니다. 이 원칙은 131장에서 더 자세히 다룹니다.

---

## 조명 프롬프트가 실패하는 8가지

1. `cinematic lighting`, `프리미엄 조명`, `분위기 있는 빛`만 쓰기 — 방향도 대상도 없습니다.
2. 모든 장면에 풀 조명 설명 붙이기 — 실내 형광등 하나면 될 장면에 강한 측광을 넣습니다.
3. 하드 측광을 넣을 근거가 없는 공간에 하드 측광 넣기 — 창문도 없는데 "오른쪽 위 하드광".
4. 전부 고르게 밝히기 — 위계가 사라집니다.
5. 동기 없는 광원 추가 — 왜 저기서 빛이 나는지 설명이 안 됩니다.
6. 림 라이트·안개·플레어를 이유 없이 전부 넣기.
7. 빛의 색만 쓰고 **무엇에 닿는지** 안 쓰기.
8. 그림자를 설계하지 않기 — 조명 설계의 절반은 "무엇을 어둡게 둘지"입니다.

---

## 30선 한눈에

| # | 무빙·앵글 | 무엇에 쓰나 | 핵심 한 줄 |
| --- | --- | --- | --- |
| 1 | dolly in | 깨달음 | 밀면 감정이 좁혀진다 |
| 2 | dolly out | 고립 | 빠지면 공간이 커진다 |
| 3 | arc | 소개 | 호를 그리면 전시된다 |
| 4 | crane up | 규모 | 엔딩에 쓴다 |
| 5 | tilt up | 위계 | 시선을 따라 올린다 |
| 6 | side track | 이동 | 배경이 흐르면 속도가 생긴다 |
| 7 | follow/OTS | 몰입 | 등을 보여주면 같이 들어간다 |
| 8 | whip pan | 전환 | 한 번만 |
| 9 | dolly zoom | 붕괴 | 한 편에 한 번 |
| 10 | route one-take | FPV | 경로를 화살표로 |
| 11 | low angle | 힘 | 턱 선이 강해진다 |
| 12 | high angle | 약함 | 같은 인물도 작아진다 |
| 13 | worm's-eye | 거대함 | 발이 먼저 들어온다 |
| 14 | dutch | 불안 | 5~10도가 세련 |
| 15 | top-down | 정리 | 카메라 고정, 소품만 이동 |
| 16 | OTS | 대화 | 듣는 사람에 초점 |
| 17 | POV | 1인칭 | 손이 있어야 성립 |
| 18 | macro+rack | 디테일 | 3초에 한 번 |
| 19 | golden backlight | 따뜻함 | 역광+약한 보광 |
| 20 | blue hour | 정적 | 파란 환경+따뜻한 점광 |
| 21 | candle | 공포·시대극 | 그림자가 주인공 |
| 22 | rembrandt | 초상·다큐 | 눈 아래 삼각형 |
| 23 | high-key | 제품(깨끗) | 밝으면 깨끗 |
| 24 | neon practical | 도시 밤 | 얼굴 한쪽만 |
| 25 | god rays | 웅장 | 매질이 필요 |
| 26 | silhouette | 정보 은닉 | 얼굴을 지운다 |
| 27 | 제품 orbit | 커머스 | 어둠+림+회전 |
| 28 | 감정 3단 | 연기 | 감정을 순서로 |
| 29 | 공포 복도 | 스릴러 | 위치·시점·시각을 지정 |
| 30 | 액션 추격 | 속도 | 카메라가 앞에서 뒤로 |

---

### 참고한 공식 문서 및 GitHub 오픈소스 출처

- Google DeepMind — Gemini Omni 프롬프트 가이드(프레이밍·스타일·조명): https://deepmind.google/models/gemini-omni/prompt-guide/
- Google Cloud — Video generation prompt guide(네거티브는 명사 나열): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide
- Rylaispirit/cinematic-video-prompt-skill — 샷·무빙·조명 표, 실전 실패 교훈 11개(MIT): https://github.com/Rylaispirit/cinematic-video-prompt-skill
- CyberJ0605/cinematic-video-prompt-engineer-skill — 조명 프롬프트 템플릿, 조명 실패 목록, 9:16 적응(MIT): https://github.com/CyberJ0605/cinematic-video-prompt-engineer-skill
- ai9app/AI-Cinematic-Prompt-Director — 무빙 50·샷 50·조명 50 목록(MIT): https://github.com/ai9app/AI-Cinematic-Prompt-Director
- zhouwei713/fpv-immersive-video-prompting — 경로 지정 FPV 원샷(MIT): https://github.com/zhouwei713/fpv-immersive-video-prompting
