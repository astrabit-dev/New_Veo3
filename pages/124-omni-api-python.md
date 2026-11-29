# 124. API로 Omni 쓰기 — Python 실전 코드

> **화면에서 한 번씩 만드는 단계를 지나, 같은 템플릿으로 수십 편을 뽑는 단계로 넘어갑니다.**

---

## 준비

- Google AI Studio에서 API 키를 발급합니다.
- Python SDK를 설치합니다.

```
pip install -U google-genai
```

API 키는 환경 변수로 둡니다.

```
export GEMINI_API_KEY="..."
```

## 가장 짧은 예제

```python
import base64
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="A marble rolling fast on a chain reaction style track, continuous smooth shot."
)

with open("marble.mp4", "wb") as f:
    f.write(base64.b64decode(interaction.output_video.data))
```

핵심은 세 가지입니다.

1. `model="gemini-omni-1.2-flash"`
2. `input`에 프롬프트(또는 프롬프트 + 이미지 리스트)
3. 결과는 `interaction.output_video.data`에 base64로 담깁니다

## 세로 영상 만들기

```python
interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="A futuristic city with neon lights and flying cars, cyberpunk style",
    response_format={
        "type": "video",
        "aspect_ratio": "9:16"
    }
)
```

지원 값은 `9:16`과 `16:9`입니다. 기본은 가로(16:9)입니다.

## 해상도 지정

```python
response_format={
    "type": "video",
    "resolution": "1080p"
}
```

| 값 | 설명 |
| --- | --- |
| `360p` | 초안용 |
| `720p` | 기본값 |
| `1080p` | 업스케일 |
| `4k` | 업스케일 |

## 길이 지정

```python
response_format={
    "type": "video",
    "duration": "15s"
}
```

3초에서 15초까지 1초 단위(`3s`, `4s`, ... `15s`). 지정하지 않으면 10초입니다. 15초를 넘으면 오류가 납니다. 본문에서 길이를 지정하면 프롬프트에 적은 길이보다 이 값이 우선합니다.

## 이미지로 시작하기

```python
interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input=[
        {"type": "image", "data": base64_image, "mime_type": "image/jpeg"},
        {"type": "text", "text": "turn this into realistic footage, using the drawing only as a guide for movement, do not show the drawing in the final video"}
    ]
)
```

## 첫 프레임 + 끝 프레임

```python
interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input=[
        {"type": "image", "data": first_frame_b64, "mime_type": "image/jpeg"},
        {"type": "image", "data": last_frame_b64, "mime_type": "image/jpeg"},
        {"type": "text", "text": "A smooth cinematic transition from a lush green forest at sunrise to a snowy forest under a starry night sky."}
    ],
    response_format={"type": "video", "duration": "8s"}
)
```

보간은 3~10초만 지원합니다.

## 참조 이미지 여러 장

```python
interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input=[
        {"type": "image", "data": cat_b64, "mime_type": "image/png"},
        {"type": "image", "data": yarn_b64, "mime_type": "image/png"},
        {"type": "text", "text": "A cat playfully batting at a ball of yarn."}
    ]
)
```

참조는 최대 6장입니다. 어떤 이미지가 어떤 역할인지 프롬프트에 적어 주세요.

## 모드를 명시해야 할 때

기본적으로 모델이 입력을 보고 모드를 추론합니다. 추론이 어긋날 때만 `task`로 지정합니다.

```python
video_config={"task": "image_to_video"}
```

공식 문서의 권고는 "먼저 자연어 프롬프트로 시도하고, 그래도 모드가 잘못 잡히면 `task`를 쓴다"는 순서입니다.

## 대화형 편집을 코드로

```python
first = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="A man sits on a sofa in a bright living room, medium shot."
)

second = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input=[
        {"type": "video", "data": first_id},
        {"type": "text", "text": "Change the lighting to warm sunset. Keep everything else the same."}
    ]
)
```

이전 결과를 입력으로 넘기는 방식입니다. 실제 필드 이름과 참조 방식은 SDK 버전에 따라 다를 수 있으니, 실행 전에 공식 문서의 Interactions 예제를 확인하세요.

## 비용 계산 함수

```python
def cost(duration_s: int, resolution: str = "720p") -> float:
    per_second = {"720p": 0.07, "1080p": 0.07, "4k": 0.07, "360p": 0.07}[resolution]
    return duration_s * per_second

print(cost(15))   # 1.05
print(cost(15) * 3)  # 한 장면을 세 번 뽑을 때 3.15
```

업스케일과 토큰 과금은 요청 형태에 따라 달라질 수 있으므로, 실제 청구는 공식 가격 페이지에서 확인하세요.

## 실패를 다루는 코드

영상 생성은 몇 초에서 수십 초가 걸리고, 간헐적으로 실패합니다. 다음 세 가지를 넣어 두면 운영이 편합니다.

```python
import time

def generate(prompt, retries=3, **kwargs):
    for attempt in range(retries):
        try:
            return client.interactions.create(
                model="gemini-omni-1.2-flash",
                input=prompt,
                **kwargs
            )
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)
```

- 지수 백오프로 재시도
- 실패한 프롬프트를 파일로 남기기
- 성공한 결과를 파일명에 프롬프트 해시로 저장하기

## 같은 결과를 재현하고 싶을 때

Google Cloud 문서는 `generation_config.seed`로 재현 가능한 결과를 만들 수 있다고 안내합니다. 광고 소재 A/B 테스트처럼 조건을 고정해야 하는 작업에 유용합니다.

## 실무 파이프라인 예시

```
1. scripts/prompts.json  (장면별 프롬프트)
2. 360p 초안 일괄 생성 (duration 5s)
3. 사람이 초안 확인, 통과한 장면만 표시
4. 통과분만 1080p로 재생성
5. 편집 문장으로 로고·글자 정리
6. ffmpeg로 컷 결합, CapCut에서 자막·BGM
```

이 구조의 장점은 **실패 비용을 초안 단계에 몰아넣는 것**입니다. 360p 5초는 0.35달러 수준이라, 20번 실패해도 1080p 15초 한 편보다 쌉니다.

---

### 참고한 공식 문서

- Gemini API — Generate and edit videos with Gemini Omni Flash (Python/REST 예제, response_format, task): https://aistudio.google.com/docs/omni
- Gemini API — Interactions 개요: https://aistudio.google.com/docs/interactions-overview
- Gemini API — 가격: https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash
- Google Cloud — Generate videos from references (seed, labels): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references
