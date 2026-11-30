## 129. GitHub 오픈소스 프롬프트 지도 — 무엇을 어디서 가져올까

> **공식 문서는 규칙을 알려주고, 오픈소스는 실패 기록을 알려줍니다. 이 파트는 후자를 모아 정리한 것입니다.**

## 왜 GitHub까지 봐야 하나

Google 공식 문서는 "이렇게 쓰면 됩니다"를 알려줍니다. 반면 GitHub의 프롬프트 저장소들은 "이렇게 쓰면 이렇게 망합니다"를 알려줍니다. 실패 사례는 공식 문서에 잘 안 적히지만, 실제 제작에서는 그쪽이 더 자주 문제를 일으킵니다.

이 장에서 확인한 것들은 세 종류입니다.

1. **어휘 사전** — 카메라 무빙 50종, 조명 50종처럼 이름이 붙은 목록. 이름을 알아야 프롬프트에 정확히 쓸 수 있습니다.
2. **실패 기록** — "1,100개 프롬프트와 65개 결과 영상을 대조했다" 같은 관찰. 숫자와 함께 적힌 실패 원인이 가장 값집니다.
3. **구조 템플릿** — 멀티샷 `FORMAT` 블록, UGC 광고 공식, JSON 스키마 같은 재사용 가능한 뼈대.

> **주의:** 아래 별() 개수와 라이선스는 **2026년 11월 29일 `gh search repos` 조회 기준**입니다. 저장소는 이름이 바뀌고 별도 움직입니다. 이 표는 "지금 이 목록이 존재한다"는 지도이고, 링크가 죽으면 검색어(제목의 영문 키워드)로 다시 찾으면 됩니다.

## 한눈에 보는 지도 — 21개 저장소

### 1군. Gemini Omni를 직접 다루는 자료

| 저장소 | | 라이선스 | 무엇이 들어 있나 |
| --- | --- | --- | --- |
| `Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt` | 140 | 라이선스 파일 있음(SPDX 미검출) | Omni 1.2 Flash 데모 60여 개와 실제 프롬프트. 편집·카메라·액션·스토리보드로 분류 |
| `pyang5166/gbro-collage-broll` | 2,051 | MIT | Omni Flash의 **첫/끝 프레임**으로 종이 콜라주 조립 애니메이션 B-롤 제작. 3단계 승인 워크플로 |
| `GoogleCloudPlatform/genmedia-creative-studio` | 1,242 | Apache-2.0 | Google 공식 생성 미디어 데모 앱(Gemini·Omni·Veo). API 파라미터를 눈으로 확인할 때 |
| `kaomei/kid-papercraft` | 278 | MIT | Omni Flash로 30초 종이인형 스톱모션을 만드는 3단 스토리보드 프롬프트와 더빙 대본 |

> **주의할 사례:** `kid-papercraft`는 인기 애니메이션 캐릭터를 소재로 씁니다. 이 저장소에서 배울 것은 **3단 구성과 스톱모션 지시문**이고, 캐릭터 이름은 가져오지 마세요(이 장 뒤의 라이선스 규칙 5).

### 2군. 시네마틱 어휘 사전과 조명 설계

| 저장소 | | 라이선스 | 무엇이 들어 있나 |
| --- | --- | --- | --- |
| `Rylaispirit/cinematic-video-prompt-skill` | 212 | MIT | 샷·무빙·조명·렌즈·색·무드 표 + **실전 실패 교훈 11개** |
| `CyberJ0605/cinematic-video-prompt-engineer-skill` | 156 | MIT | 4,300행 규모 스타일 레퍼런스. 조명 설계, 9:16 적응, 연기 지시 |
| `ai9app/AI-Cinematic-Prompt-Director` | 27 | MIT | 무빙 50 · 샷 50 · 조명 50 · VFX 50 · 장르 50 목록과 씬 매트릭스 워크플로 |
| `0xhughs/director-skills` | 25 | MIT | 캐릭터·장소 바이블, **프롬프트 실패 진단**, 개정 보고서 형식 |
| `Leo414x/AI_Cinematic_Prompt` | 88 | 라이선스 파일 있음(SPDX 미검출) | 영화풍 룩·조명 프롬프트 스킬(중국어 중심) |

### 3군. 숏폼·UGC·플랫폼 문법

| 저장소 | | 라이선스 | 무엇이 들어 있나 |
| --- | --- | --- | --- |
| `cliprise/awesome-ai-ugc-video-prompts` | 57 | 라이선스 없음 | UGC 광고 공식, 훅 6단계, 플랫폼별 계획, **가짜 후기 금지 원칙** |
| `aicontentskills/ai-video-storyboard-skill` | 80 | 라이선스 없음 | 브리프 → 샷리스트 변환 워크플로. 30초 릴스 6샷 예시 |
| `rediumvex/ai-video-generator-claude` | 501 | MIT | 숏폼 훅 중심 프롬프트 스킬 10종 |
| `SoraEase/sora-prompt-zh` | 128 | CC0-1.0 | 중국어 Sora 프롬프트 총서. 퍼블릭 도메인이라 인용이 자유로움 |
| `xjpp22/awesome--sora-prompts` | 97 | 라이선스 없음 | 비주얼 스타일/에디팅 스타일 프롬프트 정리 |

### 4군. 멀티샷·JSON·라우팅

| 저장소 | | 라이선스 | 무엇이 들어 있나 |
| --- | --- | --- | --- |
| `sarpstar/seedance2.0-rehber` | 38 | MIT | 멀티샷 `FORMAT` 템플릿, **샷 수 대비 길이 실측표**, 텍스트 실패율 |
| `zhouwei713/fpv-immersive-video-prompting` | 96 | MIT | 루트 설계 FPV 원샷 프롬프트, 번호 정류장·붉은 경로 제어법 |
| `Alisa0808/vibe-creating-skill` | 168 | 라이선스 파일 있음 | 아이디어를 모델별 프롬프트로 재작성하는 스킬(2개 언어) |
| `0xsline/StoryGen-Atelier` | 1,032 | Apache-2.0 | 스토리보드 텍스트·프레임 → 전환 클립 → ffmpeg 조립까지 도구로 자동화 |

### 5군. 대형 큐레이션(참고용)

| 저장소 | | 라이선스 | 무엇이 들어 있나 |
| --- | --- | --- | --- |
| `songguoxs/awesome-video-prompts` | 601 | 라이선스 없음 | Veo3/3.1/Kling/Hailuo 프롬프트 50케이스. 원문 X 링크 포함 |
| `geekjourneyx/awesome-ai-video-prompts` | 92 | MIT | 공식 가이드·커뮤니티 리소스 목록 |
| `SingularityLabs-ai/Ultimate_Prompts_Directory` | 147 | 라이선스 없음 | Veo3 포함 10K+ 프롬프트. **품질 편차가 크므로 선별 필수** |

## 저장소를 읽는 5단계 순서

큰 저장소를 처음부터 끝까지 읽으면 대부분 포기합니다. 순서를 정해 읽으세요.

1. **README 요약만** — 이 저장소가 "사전"인지 "템플릿 모음"인지 "스킬"인지 판별합니다. 판별이 안 되면 넘어갑니다.
2. **`SKILL.md` 또는 `*-skill.md`** — 실제 지시문과 규칙이 여기 있습니다. README는 홍보문인 경우가 많습니다.
3. **`references/`** — 어휘 목록이 있는 곳. 필요한 표만 골라 봅니다.
4. **`examples/`** — 완성된 프롬프트. 통째로 복사해 구조만 남기고 내용을 바꾸는 방식이 가장 빠릅니다.
5. **커밋 이력** — 모델이 바뀔 때마다 갱신되는 저장소인지 확인합니다. 2025년에 멈춘 저장소는 Veo 3 시대 기준입니다.

### 이 책이 실제로 가져온 것

| 가져온 규칙 | 어디서 | 이 책의 어디에 |
| --- | --- | --- |
| 한 샷에 무빙 1개, 행동 1개 | Rylaispirit, sarpstar | 130장 A~D |
| 조명은 방향·대상·그림자까지 쓴다 | CyberJ0605, ai9app | 130장 C, 조명 템플릿 |
| 샷 수와 길이의 실측 감각 | sarpstar | 132장 샷 설계표 |
| UGC 6단계와 표시 원칙 | cliprise | 131장 B~D |
| 9:16은 잘라 쓰는 게 아니라 다시 짠다 | CyberJ0605 | 131장 수직 문법 |
| 실패는 분류하고 한 변수만 바꾼다 | 0xhughs | 134장 진단표 |
| 첫/끝 프레임 조립 애니메이션 | gbro-collage-broll | 132장 B7 |
| 오디오 동기화 문장 | Evolink Omni 사례 | 133장 전체 |

## 라이선스와 저작권 — 실무 규칙 6개

프롬프트를 상업 작업에 쓰기 전에 확인할 것은 딱 여섯 가지입니다.

1. **MIT·Apache-2.0·CC0은 안심하고 써도 됩니다.** 출처를 남기면 더 좋고, 남기지 않아도 법적 의무는 없습니다.
2. **"라이선스 없음"은 "자유"가 아니라 "불명"입니다.** 구조와 아이디어만 참고하고, 문장을 그대로 복제하지 않는 편이 안전합니다. 애매하면 저장소 README의 라이선스 절을 먼저 봅니다.
3. **`NOASSERTION`은 GitHub가 라이선스를 인식하지 못한 상태**입니다. 파일은 있는데 표준 형식이 아니라는 뜻이니 파일을 직접 읽어야 합니다.
4. **프롬프트 문장 자체는 저작권 보호가 약합니다.** 아이디어·방법은 보호 대상이 아니기 때문입니다. 반면 결과 이미지·영상은 다르게 취급될 수 있고, 그건 서비스 약관이 결정합니다.
5. **영화·게임·스튜디오·캐릭터 이름을 프롬프트에 넣지 마세요.** 스타일을 흉내 내라는 요청은 결과가 그 IP로 흘러가기 쉽고, 상업 사용에서 문제가 됩니다. "HBO 느낌" 대신 "high-contrast teal-and-orange, deep shadows, 2.39:1"처럼 **특징으로 번역**하세요.
6. **원문 X(트위터) 스레드를 그대로 옮긴 목록은 인용 범위를 넘기 쉽습니다.** 이 책은 그런 목록에서 패턴만 추출하고 문장은 새로 썼습니다. 여러분도 그렇게 하세요.

## 이 파트의 사용법

- **130장** — 카메라·조명. "장면은 정했는데 화면이 밋밋하다"면 여기부터.
- **131장** — 숏폼·바이럴. "조회수가 안 나온다"면 여기부터.
- **132장** — 커머셜·JSON·멀티샷. "제품 광고를 한 번에 15초로 뽑고 싶다"면 여기부터.
- **133장** — 오디오·대사·효과음. "소리가 따로 논다"면 여기부터.
- **134장** — 검수. "왜 망했는지 모르겠다"면 여기부터.

각 장의 프롬프트는 **영어 원문 + 한국어 해설** 구조입니다. 영어로 넣는 이유는 31장(036b)에서 설명한 그대로이고, 해설을 읽어 구조를 익힌 뒤에는 한국어로 바꿔도 됩니다.

### 참고한 공식 문서 및 GitHub 오픈소스 출처

- Gemini API — Gemini Omni Flash 가이드: https://aistudio.google.com/docs/omni
- Gemini API — Prompt design strategies: https://ai.google.dev/gemini-api/docs/prompting-strategies
- Google DeepMind — Gemini Omni 프롬프트 가이드: https://deepmind.google/models/gemini-omni/prompt-guide/
- Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt: [GitHub — awesome-gemini-omni-1.2-flash](https://github.com/Evolink-AI/awesome-gemini-omni-1.2-flash-API-guide-and-prompt)
- pyang5166/gbro-collage-broll: https://github.com/pyang5166/gbro-collage-broll
- GoogleCloudPlatform/genmedia-creative-studio: https://github.com/GoogleCloudPlatform/genmedia-creative-studio
- Rylaispirit/cinematic-video-prompt-skill: https://github.com/Rylaispirit/cinematic-video-prompt-skill
- CyberJ0605/cinematic-video-prompt-engineer-skill: https://github.com/CyberJ0605/cinematic-video-prompt-engineer-skill
- ai9app/AI-Cinematic-Prompt-Director: https://github.com/ai9app/AI-Cinematic-Prompt-Director
- 0xhughs/director-skills: https://github.com/0xhughs/director-skills
- cliprise/awesome-ai-ugc-video-prompts: https://github.com/cliprise/awesome-ai-ugc-video-prompts
- aicontentskills/ai-video-storyboard-skill: https://github.com/aicontentskills/ai-video-storyboard-skill
- sarpstar/seedance2.0-rehber: https://github.com/sarpstar/seedance2.0-rehber
- zhouwei713/fpv-immersive-video-prompting: https://github.com/zhouwei713/fpv-immersive-video-prompting
- songguoxs/awesome-video-prompts: https://github.com/songguoxs/awesome-video-prompts
- geekjourneyx/awesome-ai-video-prompts: https://github.com/geekjourneyx/awesome-ai-video-prompts
- kaomei/kid-papercraft: https://github.com/kaomei/kid-papercraft
- 0xsline/StoryGen-Atelier: https://github.com/0xsline/StoryGen-Atelier
- Leo414x/AI_Cinematic_Prompt: https://github.com/Leo414x/AI_Cinematic_Prompt
- Alisa0808/vibe-creating-skill: https://github.com/Alisa0808/vibe-creating-skill
- rediumvex/ai-video-generator-claude: https://github.com/rediumvex/ai-video-generator-claude
- SoraEase/sora-prompt-zh: https://github.com/SoraEase/sora-prompt-zh
- xjpp22/awesome--sora-prompts: https://github.com/xjpp22/awesome--sora-prompts
- SingularityLabs-ai/Ultimate_Prompts_Directory: https://github.com/SingularityLabs-ai/Ultimate_Prompts_Directory
