<div align="center">

<a href="https://evolink.ai/changelog?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=awesome-nano-banana-3-prompt-library&amp;utm_content=banner#2026-12-08-nano-banana-3"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/banner/nano-banana-3-6ee9b6a285006ada.webp" alt="Nano Banana 3 Prompts &amp; Use Cases" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![Try Nano Banana 3 in Browser](https://img.shields.io/badge/Try_in_Browser-EvoLink-black)](https://evolink.ai/nano-banana-3?model=gemini-nano-banana-3&utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=badge#playground)

[![🇺🇸 English](https://img.shields.io/badge/%F0%9F%87%BA%F0%9F%87%B8_English-Default_Source-111111)](README.md)
[![🇪🇸 Español](https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8_Espa%C3%B1ol-Ver-ffb703)](README_es.md)
[![🇵🇹 Português](https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9_Portugu%C3%AAs-Ver-2a9d8f)](README_pt.md)
[![🇯🇵 日本語](https://img.shields.io/badge/%F0%9F%87%AF%F0%9F%87%B5_%E6%97%A5%E6%9C%AC%E8%AA%9E-%E8%A1%A8%E7%A4%BA-52b788)](README_ja.md)
[![🇰🇷 한국어](https://img.shields.io/badge/%F0%9F%87%B0%F0%9F%87%B7_%ED%95%9C%EA%B5%AD%EC%96%B4-%EB%B3%B4%EA%B8%B0-4ea8de)](README_ko.md)
[![🇩🇪 Deutsch](https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA_Deutsch-Ansehen-f4a261)](README_de.md)
[![🇫🇷 Français](https://img.shields.io/badge/%F0%9F%87%AB%F0%9F%87%B7_Fran%C3%A7ais-Voir-e76f51)](README_fr.md)
[![🇹🇷 Türkçe](https://img.shields.io/badge/%F0%9F%87%B9%F0%9F%87%B7_T%C3%BCrk%C3%A7e-G%C3%B6r%C3%BCnt%C3%BCle-d62828)](README_tr.md)
[![🇹🇼 繁體中文](https://img.shields.io/badge/%F0%9F%87%B9%F0%9F%87%BC_%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-%E6%9F%A5%E7%9C%8B-8338ec)](README_zh-TW.md)
[![🇨🇳 简体中文](https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3_%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-%E6%9F%A5%E7%9C%8B-ef476f)](README_zh-CN.md)
[![🇷🇺 Русский](https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA_%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-%D0%A1%D0%BC%D0%BE%D1%82%D1%80%D0%B5%D1%82%D1%8C-577590)](README_ru.md)

</div>

<a id="intro"></a>

## 🍌 소개

**Nano Banana 3 갤러리에서 원본 프롬프트와 실제 작업 사례를 살펴보세요.** 이 저장소에는 Nano Banana 2 컬렉션의 프롬프트 96개도 원문 그대로 보관되어 있습니다.

[갤러리 둘러보기](nano-banana-3/README.md)

<a id="quick-start"></a>

## ⚡ 빠른 시작

[Nano Banana 3 플레이그라운드](https://evolink.ai/nano-banana-3?model=gemini-nano-banana-3&utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=quickstart_try#playground)를 열고 프롬프트를 붙여넣은 뒤, 필요에 따라 참조 이미지를 추가합니다.

API를 사용하려면 먼저 [EvoLink API 키를 생성](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=quickstart_keys)한 뒤 환경 변수 `EVOLINK_API_KEY`로 내보내고 첫 이미지 생성 작업을 제출합니다.

```bash
(
set -o pipefail
: "${EVOLINK_API_KEY:?Export your EvoLink API key first}"
task_id=$(
  curl --fail-with-body --silent --show-error --request POST \
    'https://api.evolink.ai/v1/images/generations' \
    --header "Authorization: Bearer ${EVOLINK_API_KEY}" \
    --header 'Content-Type: application/json' \
    --data '{"model":"gemini-nano-banana-3","prompt":"A sunlit yellow ceramic vase on an ivory table","size":"1:1","quality":"1K"}' |
    jq --exit-status --raw-output '.id'
) || exit 1

for attempt in $(seq 1 60); do
  task=$(curl --fail-with-body --silent --show-error --request GET \
    "https://api.evolink.ai/v1/tasks/${task_id}" \
    --header "Authorization: Bearer ${EVOLINK_API_KEY}") || exit 1
  case $(printf '%s' "$task" | jq --raw-output '.status') in
    completed) printf '%s\n' "$task" | jq --raw-output '.results[]'; exit 0 ;;
    failed|canceled|cancelled) printf '%s\n' "$task" >&2; exit 1 ;;
  esac
  sleep 3
done
printf 'Task still pending: %s\n' "$task_id" >&2
exit 1
)
```

스크립트는 작업이 완료될 때까지 상태를 확인합니다. 반환된 이미지 URL은 바로 저장하세요.

<a id="news"></a>

## 📰 새 소식

- **December 9, 2026:** 원본 프롬프트가 있는 36개를 포함해 총 168개 사례를 담은 Nano Banana 3 갤러리를 추가했습니다.

<a id="menu"></a>

## 📑 목차

- [🍌 소개](#intro)
- [⚡ 빠른 시작](#quick-start)
- [📰 새 소식](#news)
- [📑 목차](#menu)
- [🎬 Nano Banana 3 갤러리](#nano-banana-3-gallery)
- [📸 Nano Banana 2 · 제품 사진](#category-1)
  - [사례 1: 오렌지 주스 브랜드 제품 컷](#prompt-case-1)
  - [사례 2: 고급 제품 촬영](#prompt-case-2)
- [👤 Nano Banana 2 · 사실적 이미지와 인물 사진](#category-2)
  - [사례 3: 동글동글 귀여운 동물](#prompt-case-3)
  - [사례 4: 양모 니들펠트 미니어처](#prompt-case-4)
  - [사례 5: 거리에서 포착한 인물 사진](#prompt-case-5)
  - [사례 6: 픽셀 아트 게임 적 캐릭터](#prompt-case-6)
  - [사례 7: 초사실적인 투톤 인물 사진](#prompt-case-7)
  - [사례 8: 남성과 사자의 유대를 담은 초상](#prompt-case-8)
  - [사례 9: 은은한 빛의 거울 셀카](#prompt-case-9)
  - [사례 10: 모스크에서 기도하는 부자](#prompt-case-10)
- [🏙️ Nano Banana 2 · 거리와 다큐멘터리](#category-3)
  - [사례 11: 도심을 달리는 자전거 흑백 사진](#prompt-case-11)
  - [사례 12: 달리는 백마](#prompt-case-12)
  - [사례 13: 미니멀한 주황색 벽](#prompt-case-13)
  - [사례 14: 블루아워의 아이와 고양이](#prompt-case-14)
  - [사례 15: 골든아워의 산책](#prompt-case-15)
  - [사례 16: 해질녘 농구 코트](#prompt-case-16)
  - [사례 17: 빈티지 실내 인물 사진](#prompt-case-17)
  - [사례 18: 아이폰 거울 셀카](#prompt-case-18)
- [🏞️ Nano Banana 2 · 파노라마와 풍경](#category-4)
  - [사례 19: 화성 탐사 로버 파노라마](#prompt-case-19)
  - [사례 20: 발코니에서 바라본 강 풍경](#prompt-case-20)
  - [사례 21: 정글 오두막과 일몰 파노라마](#prompt-case-21)
  - [사례 22: 엔셀라두스 얼음 표면 파노라마](#prompt-case-22)
  - [사례 23: 새벽의 눈표범](#prompt-case-23)
- [🧊 Nano Banana 2 · 3D와 디오라마](#category-5)
  - [사례 24: 초사실적 도시 디오라마](#prompt-case-24)
  - [사례 25: 상하이 와이탄 아이소메트릭 모형](#prompt-case-25)
  - [사례 26: 바이오하자드풍 유리 큐브](#prompt-case-26)
- [🎨 Nano Banana 2 · 창작과 예술](#category-6)
  - [사례 27: 투를리티스 등대 스케치](#prompt-case-27)
  - [사례 28: 레코드점 플래시 스냅](#prompt-case-28)
  - [사례 29: 지브리풍 마르게리타 피자 인포그래픽](#prompt-case-29)
  - [사례 30: 영화풍 패션 인물 사진(스페인어)](#prompt-case-30)
- [👗 Nano Banana 2 · 패션과 라이프스타일](#category-7)
  - [사례 31: 초사실적 군중 구도](#prompt-case-31)
  - [사례 32: 2000년대 거울 셀카](#prompt-case-32)
  - [사례 33: 빅토리아 시크릿풍 화보](#prompt-case-33)
  - [사례 34: 1990년대 카메라풍 인물 사진](#prompt-case-34)
  - [사례 35: 업무용 프로필 사진 만들기](#prompt-case-35)
  - [사례 36: 영화 캐릭터와 찍은 어안 셀카](#prompt-case-36)
  - [사례 37: 얼굴 특징을 유지하는 셀카](#prompt-case-37)
  - [사례 38: 미술관 전시 작품과 셀카](#prompt-case-38)
  - [사례 39: 콤팩트 카메라 화면 속 사진](#prompt-case-39)
  - [사례 40: 잡지 표지 인물 사진](#prompt-case-40)
  - [사례 41: 눈 속에서 강아지와 찍은 인물 사진](#prompt-case-41)
- [🔤 Nano Banana 2 · 텍스트와 타이포그래피](#category-8)
  - [사례 42: 스타워즈판 ‘월리를 찾아라’](#prompt-case-42)
  - [사례 43: 세월에 따른 노화 표현](#prompt-case-43)
  - [사례 44: 재귀적으로 반복되는 이미지](#prompt-case-44)
  - [사례 45: 좌표로 장소 시각화](#prompt-case-45)
  - [사례 46: 개념 시각화](#prompt-case-46)
  - [사례 47: 글자 그대로의 이미지 해석](#prompt-case-47)
  - [사례 48: 여러 인물 합성](#prompt-case-48)
  - [사례 49: 화이트보드 마커 그림](#prompt-case-49)
  - [사례 50: 분할 화면 3D 렌더링](#prompt-case-50)
  - [사례 51: 미국 랜드마크 3D 디오라마](#prompt-case-51)
  - [사례 52: 대표 음식으로 만든 미국 지도](#prompt-case-52)
  - [사례 53: 도시의 최고층 건물 3D 모형](#prompt-case-53)
  - [사례 54: 홈 오피스 3D 아이소메트릭](#prompt-case-54)
  - [사례 55: 이모지 조합](#prompt-case-55)
  - [사례 56: 찢어진 종이 효과](#prompt-case-56)
  - [사례 57: 나라 모양의 공중 섬 디오라마](#prompt-case-57)
  - [사례 58: 미니어처 수영장 디오라마](#prompt-case-58)
  - [사례 59: 크리스마스 장식 속 3D 캐릭터](#prompt-case-59)
  - [사례 60: 다리미로 주름 펴기](#prompt-case-60)
  - [사례 61: 완벽한 아이소메트릭 사진](#prompt-case-61)
- [🛠️ Nano Banana 2 · 사진 편집과 복원](#category-9)
  - [사례 62: 쇼윈도에 비친 만화 캐릭터](#prompt-case-62)
  - [사례 63: 도심의 3D LED 전광판](#prompt-case-63)
  - [사례 64: 자연스러운 이미지 확장](#prompt-case-64)
  - [사례 65: 배경의 사람 자연스럽게 지우기](#prompt-case-65)
  - [사례 66: 얼굴 감지 CCTV 시뮬레이션](#prompt-case-66)
  - [사례 67: 개념 설명 인포그래픽](#prompt-case-67)
  - [사례 68: 아이의 크레용 여행 일기](#prompt-case-68)
  - [사례 69: 재무 생키 다이어그램](#prompt-case-69)
- [🛍️ Nano Banana 2 · 전자상거래와 마케팅](#category-10)
  - [사례 70: 모델 가상 피팅](#prompt-case-70)
  - [사례 71: 전문 제품 사진](#prompt-case-71)
  - [사례 72: 치비풍 3D 브랜드 매장](#prompt-case-72)
  - [사례 73: 방의 가구 배치 미리 보기](#prompt-case-73)
  - [사례 74: 손그림 순서도를 업무용 도표로 변환](#prompt-case-74)
  - [사례 75: UI 스케치에서 고충실도 프로토타입으로](#prompt-case-75)
  - [사례 76: 잡지 레이아웃 생성기](#prompt-case-76)
  - [사례 77: 눈길을 끄는 표지 이미지](#prompt-case-77)
  - [사례 78: 판매 촉진 포스터](#prompt-case-78)
  - [사례 79: 오프라인 매장 안내 문구 번역](#prompt-case-79)
  - [사례 80: 디지털 콘텐츠 현지화](#prompt-case-80)
  - [사례 81: 블라인드 박스풍 3D 아바타](#prompt-case-81)
  - [사례 82: 반려동물 밈 만들기](#prompt-case-82)
  - [사례 83: 일본 고등학생풍 스냅 사진](#prompt-case-83)
  - [사례 84: 실내 마감 미리 보기](#prompt-case-84)
  - [사례 85: Y2K 스크랩북 포스터](#prompt-case-85)
  - [사례 86: AI 피부 분석](#prompt-case-86)
  - [사례 87: 칠판 애니메이션 그림](#prompt-case-87)
  - [사례 88: 말차를 마시는 소녀의 어안 사진](#prompt-case-88)
  - [사례 89: 소설 장면 3D 포스터](#prompt-case-89)
  - [사례 90: 사진집풍 잡지 표지](#prompt-case-90)
  - [사례 91: 캐논 IXUS풍 인물 사진](#prompt-case-91)
  - [사례 92: 영화풍 키프레임 생성](#prompt-case-92)
  - [사례 93: 차원을 넘나드는 액체 붓기](#prompt-case-93)
  - [사례 94: 초광각 휴대폰 화면 편집](#prompt-case-94)
  - [사례 95: 초사실적 애니메이션풍 인물 사진](#prompt-case-95)
  - [사례 96: 칠판 애니메이션 그림(다른 버전)](#prompt-case-96)
- [📚 참고 자료](#resources)
- [🤝 기여 방법](#contributing)
- [🔗 관련 저장소](#related-repositories)
- [📄 라이선스](#license)
- [🙏 감사의 말](#acknowledge)
- [⭐ 스타 기록](#star-history)

<a id="nano-banana-3-gallery"></a>

## 🎬 Nano Banana 3 갤러리

이미지 생성, 편집, 디자인, 모델 비교에 걸친 Nano Banana 3 활용 사례 168개를 살펴보세요. 이 중 36개에 원본 프롬프트가 포함되어 있습니다.

[갤러리 둘러보기](nano-banana-3/README.md)

아래 사례는 Nano Banana 2 컬렉션에서 가져왔습니다.

<a id="category-1"></a>

## 📸 Nano Banana 2 · 제품 사진

<a id="prompt-case-1"></a>
### 사례 1: [오렌지 주스 브랜드 제품 컷](https://x.com/kane_120/status/2027298049211367884) (작성자 [@kane_120](https://x.com/kane_120))

*정교한 색상 조율과 스튜디오 조명을 활용한 단색조 제품 사진.*

<img alt="오렌지 주스 브랜드 제품 컷" width="400" src="https://pbs.twimg.com/media/HCJo0_IXMAEl4-W.jpg" />

**프롬프트:**

```
A photorealistic product shot of a person holding a slim, light orange can of kane orange juice. The person is wearing a dark orange, fuzzy fleece zip-up hoodie patterned with light orange four-leaf clovers. Both hands are holding the can centrally in front of their torso, displaying perfectly manicured nails painted in a glossy orange polish. The can features an illustration of a sliced orange with green leaves. The background is a solid, moody dark orange, creating a striking monochromatic orange aesthetic. Soft, professional studio lighting, highly detailed.
```

---

<a id="prompt-case-2"></a>
### 사례 2: [고급 제품 촬영](https://x.com/AmirMushich/status/1974767431714304456) (작성자 [@AmirMushich](https://x.com/AmirMushich))

*꽃과 우아한 조명을 더해 어두운 물 위에 고급 제품을 띄운 사진.*

<img alt="고급 제품 촬영" width="400" src="https://pbs.twimg.com/media/G2fIgYqWMAA2e_P?format=jpg&name=large" />

**프롬프트:**

```
Product:
[BRAND] [PRODUCT NAME] - [bottle shape], [label description], [liquid color]

Scene:
Luxury product shot floating on dark water with [flower type] in [colors] arranged around it.
[Lighting style - e.g., "golden hour glow" /
"bright fresh light"] creates reflections and ripples across the water.

Mood & Style:
[Adjectives - e.g., "ethereal and luxurious" /
"fresh and clean"], high-end commercial photography, [camera angle], shallow depth of field with soft bokeh background
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="category-2"></a>

## 👤 Nano Banana 2 · 사실적 이미지와 인물 사진

<a id="prompt-case-3"></a>
### 사례 3: [동글동글 귀여운 동물](https://x.com/NanoBanana/status/2027298143134478451) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*어떤 동물이든 눈이 크고 동그란 귀여운 캐릭터로 변환한다.*

<img alt="동글동글 귀여운 동물" width="400" src="https://pbs.twimg.com/media/HCJoZvHW0AAGMHB.jpg" />

**프롬프트:**

```
Make a photo of a cute ball-shaped version of a [animal], with big adorable over-sized eyes, it has no head, instead its face is part of the ball, its head and body are one. They are in their usual habitat. Must be almost spherical and cartoonishly cute. Its eyes are looking up in the most adorable cheeky fashion.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-4"></a>
### 사례 4: [양모 니들펠트 미니어처](https://x.com/firatbilal/status/2027298605216739483) (작성자 [@firatbilal](https://x.com/firatbilal))

*양모로 손수 만든 듯한 니들펠트 미니어처 캐릭터를 만드는 구조화된 JSON 프롬프트.*

<img alt="양모 니들펠트 미니어처" width="400" src="https://pbs.twimg.com/media/HCJovThXkAAHgvH.jpg" />

**프롬프트:**

```
{
  "target_style": "Handcrafted needle-felted wool miniature",
  "texture_properties": {
    "material": "organic roving wool, fuzzy fibers, soft tactile felt",
    "details": "visible needle-punch textures, soft fuzzy surface, handcrafted seams",
    "eyes": "small black bead eyes or simple felted circles"
  },
  "adaptation_rules": {
    "proportions": "stylized, slightly oversized head, simplified limbs, cute aesthetic",
    "color_palette": "retain original colors from source image but soften with wool texture",
    "clothing": "simplified felt versions of the original outfits, tiny fabric buttons, stitched details",
    "accessories": "replicate key items from source as miniature felted props"
  },
  "environment": {
    "camera": "macro photography, close-up shot",
    "lighting": "soft studio lighting, warm highlights, gentle shadows",
    "background": "clean, out-of-focus bokeh background, neutral craft studio setting",
    "depth_of_field": "shallow depth of field (f/2.8)"
  },
  "rendering_engine_hints": "high fidelity, 8k, photorealistic wool texture, Pixar-like character charm"
}
```

---

<a id="prompt-case-5"></a>
### 사례 5: [거리에서 포착한 인물 사진](https://x.com/babymemexx/status/2027299162148983166) (작성자 [@babymemexx](https://x.com/babymemexx/status/2027299162148983166))

*다큐멘터리식 구도와 자연광을 활용한 사실적인 인물 스냅 사진.*

<img alt="거리에서 포착한 인물 사진" width="400" src="https://pbs.twimg.com/media/HCHgy0AbQAAsQGO.jpg" />

**프롬프트:**

```
Photorealistic candid street photography portrait of an elderly woman, expressive eyes looking directly at the camera, covering her mouth and nose with a tissue. She stands on a sun drenched coastal promenade with a wide angle lens distortion. Sharp foreground detail on her textured skin, windswept short blonde hair, and gold rings on her fingers, with a subtle zebra-patterned strap visible. A slightly blurred crowd of people walks behind her, creating a sense of spontaneous urban movement. Natural daylight illuminates her with cool sky tones contrasting with warm skin tones, at f/4, ISO 320. The composition captures raw emotional realism, an intimate human moment in a gritty documentary style, shot with a 28mm lens. Masterpiece candid composition with high clarity and natural color grading.
```

---

<a id="prompt-case-6"></a>
### 사례 6: [픽셀 아트 게임 적 캐릭터](https://x.com/ProperPrompter/status/2027131849643028921) (작성자 [@ProperPrompter](https://x.com/ProperPrompter))

*판타지 액션 RPG를 위한 정교한 픽셀 아트 캐릭터 디자인.*

<img alt="픽셀 아트 게임 적 캐릭터" width="400" src="https://pbs.twimg.com/media/HCHRq-la8AAijWu.jpg" />

**프롬프트:**

```
create a highly-detailed pixel art top-down view directly front facing view of a complex evil dual banana-wielding monkey designed enemy for a fantasy arpg game, isolated on a plain white background
```

---

<a id="prompt-case-7"></a>
### 사례 7: [초사실적인 투톤 인물 사진](https://x.com/ChillaiKalan__/status/2027193329692356909) (작성자 [@ChillaiKalan__](https://x.com/ChillaiKalan__))

*대비가 강한 두 가지 색의 스튜디오 조명으로 상업 패션 화보 분위기를 연출한다.*

<img alt="초사실적인 투톤 인물 사진" width="400" src="https://pbs.twimg.com/media/HCIJljHbgAEYjwF.jpg" />

**프롬프트:**

```
Hyper-realistic, cinematic portrait of a stylish person in a cool side-profile pose, looking back over their shoulder. One hand is raised, gripping the lapel near the chest. The image features dramatic, dual-tone studio lighting: an intense blue rim light outlining the back and arm, contrasting with a red edge light highlighting the face and sunglasses. The background is pitch black, creating high contrast. The style is commercial fashion photography with 8K resolution.
```

---

<a id="prompt-case-8"></a>
### 사례 8: [남성과 사자의 유대를 담은 초상](https://x.com/iamrealsnow/status/2027193518708662672) (작성자 [@iamrealsnow](https://x.com/iamrealsnow))

*남성과 사자 사이의 깊은 유대를 거칠고 사실적인 초상으로 표현한다.*

<img alt="남성과 사자의 유대를 담은 초상" width="400" src="https://pbs.twimg.com/media/HCIJwJebkAAbsi4.jpg" />

**프롬프트:**

```
A gritty, intense portrait of a man, a friend of real lion, captured in a raw, hyper-realistic style. The background is a textured, neutral concrete wall, keeping the environment simple and industrial. Lighting is soft and diffuse, provided by a large octagon softbox, mimicking overcast daylight. The camera is a Canon EOS R5 with an 85mm f/1.2 lens. The subject, with the [face from reference image], is forehead-to-forehead with the lion, displaying a deep bond. He wears a distressed leather motorcycle jacket and a white t-shirt, embracing a classic rebel aesthetic. The 8K image captures the pores on his skin and the coarse individual hairs of the lion's mane. The HDR aesthetic ensures vibrant colors and deep shadows, making the image feel three-dimensional and alive.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-9"></a>
### 사례 9: [은은한 빛의 거울 셀카](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-9) (작성자 [@Zainabfat2728](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-9))

*제목을 누르면 이전 목록의 보관본이 열립니다.*

*따뜻한 주변 조명을 활용한 세련된 거울 셀카를 만드는 구조화된 JSON 프롬프트.*



**프롬프트:**

```
{
  "title": "Soft Glow Mirror Selfie",
  "category": "portrait",
  "description": "A stylish young woman capturing a mirror selfie in a softly lit indoor setting. She is wearing a light-colored sleeveless fitted top that complements her natural look. Holding her smartphone in one hand and gently touching her hair with the other, she poses with a calm and confident expression. The warm lighting enhances her smooth complexion and creates a soft glow across the scene, while subtle curtains in the background add depth and elegance to the composition.",
  "appearance": {
    "hair": {
      "color": "dark",
      "style": "straight, shoulder-length"
    },
    "makeup": "minimal and natural",
    "expression": "calm, confident, and slightly thoughtful"
  },
  "outfit": {
    "top": {
      "color": "white",
      "style": "sleeveless fitted tank top",
      "details": "simple and clean design with thin straps"
    }
  },
  "pose": {
    "type": "mirror selfie",
    "hand_position": "one hand holding the phone, other hand placed near the neck",
    "body_angle": "slightly turned sideways"
  },
  "environment": {
    "location": "indoor room",
    "background_elements": ["curtains", "soft wall tones"],
    "lighting": "warm and soft ambient lighting"
  },
  "mood": "natural, elegant, and serene",
  "photography_details": {
    "camera_type": "smartphone",
    "framing": "upper body portrait",
    "focus": "clear subject focus with softly blurred background"
  }
}
```

---

<a id="prompt-case-10"></a>
### 사례 10: [모스크에서 기도하는 부자](https://x.com/auqibhabib/status/2027187999163953206) (작성자 [@auqibhabib](https://x.com/auqibhabib))

*우아한 이슬람 건축을 배경으로 아버지와 아들이 경건하게 기도하는 장면.*

<img alt="모스크에서 기도하는 부자" width="400" src="https://pbs.twimg.com/media/HCIEu9dbIAANYc9.jpg" />

**프롬프트:**

```
Inside a majestic mosque with elegant Islamic architecture and soft warm lighting, a father and his young son stand side by side offering salah. The camera angle is from behind, capturing a peaceful spiritual moment. Both face the qibla in still devotion.
The father wears a black hoodie with the hood up, black trousers, and stands barefoot on the soft green patterned prayer carpet. The child stands beside him, small and attentive in prayer.
Large Arabic calligraphy reading "Allah" and "Muhammad ﷺ" is displayed prominently on the mosque walls. The interior features tall white columns, intricate gold detailing, stained glass windows, and a beautifully crafted minbar staircase. A folded prayer mat rests on the carpet nearby.
Soft natural light filters through the windows, creating a calm, sacred, and emotional atmosphere of faith, unity, and devotion.
Add these tags: ultra-realistic, cinematic lighting, spiritual atmosphere, soft shadows, symmetrical composition, depth of field, 4K detail
```

---

<a id="category-3"></a>

## 🏙️ Nano Banana 2 · 거리와 다큐멘터리

<a id="prompt-case-11"></a>
### 사례 11: [도심을 달리는 자전거 흑백 사진](https://x.com/babymemexx/status/2027131358636822718) (작성자 [@babymemexx](https://x.com/babymemexx/status/2027131358636822718))

*움직임 흐림과 브루탈리즘 건축을 담은 고대비 흑백 도시 사진.*

<img alt="도심을 달리는 자전거 흑백 사진" width="400" src="https://pbs.twimg.com/media/HCHQ57Sa0AAgNtK.jpg" />

**프롬프트:**

```
Black and white cinematic urban photograph of a cyclist riding down a curved concrete ramp inside an underground tunnel, motion blur on the rider to show speed, graffiti covered concrete walls, strong directional light entering from the upper left creating high contrast shadows, brutalist architecture, wide angle lens perspective, dramatic composition, gritty texture, moody atmosphere, deep shadows, leading lines from handrails, documentary street photography style, high dynamic range, sharp architectural detail with soft motion blur on subject, film grain, 35mm photography, f/2.8, ISO 800, high contrast monochrome, artistic urban realism, masterpiece composition.
```

---

<a id="prompt-case-12"></a>
### 사례 12: [달리는 백마](https://x.com/michal_gren/status/2027139544789774514) (작성자 [@michal_gren](https://x.com/michal_gren))

*어둠 속에서 질주하는 속도감을 장노출로 포착한 실험적인 사진.*

<img alt="달리는 백마" width="400" src="https://pbs.twimg.com/media/HCHYgoDagAAUm0K.jpg" />

**프롬프트:**

```
A white horse sprinting at full speed through darkness, extreme motion blur capturing raw velocity, long-exposure photography aesthetic, abstracted anatomy with smeared limbs and trailing light, cinematic night atmosphere, deep blacks and cold blue highlights, high contrast, soft glow edges, heavy analog film grain, ISO noise texture, imperfect focus, dynamic panning shot, experimental photography, emotional intensity, sense of acceleration and instability, minimalist background, blurred ground streaks, modern fine art, visceral movement, organic chaos, poetic realism, editorial art photography
```

---

<a id="prompt-case-13"></a>
### 사례 13: [미니멀한 주황색 벽](https://x.com/auqibhabib/status/2027251173246529808) (작성자 [@auqibhabib](https://x.com/auqibhabib))

*강렬한 색 대비와 기하학적 그림자가 돋보이는 간결한 거리 풍경.*

<img alt="미니멀한 주황색 벽" width="400" src="https://pbs.twimg.com/media/HCI-KlsagAArkwL.jpg" />

**프롬프트:**

```
A minimalist urban street scene with a large textured orange wall dominating the background. A man sits alone on a black metal bench placed against the wall, creating a strong contrast between dark elements and the vibrant orange surface. He is casually dressed, wearing a cap, jacket, trousers, and sneakers, and is relaxed while reading an open newspaper. Bright sunlight casts sharp shadows on the wall and pavement, emphasizing geometry and texture. A small cloth or bag rests beside him on the bench. The ground features warm-toned tiles, adding to the balanced composition.
Style tags (optional):
minimalism, street photography, vibrant contrast, strong shadows, urban solitude, symmetry, cinematic framing, high detail
```

---

<a id="prompt-case-14"></a>
### 사례 14: [블루아워의 아이와 고양이](https://x.com/rovvmut_/status/2027256604199199162) (작성자 [@rovvmut_](https://x.com/rovvmut_))

*블루아워의 아이와 고양이를 영화처럼 아나모픽 렌즈로 담는다.*

<img alt="블루아워의 아이와 고양이" width="400" src="https://pbs.twimg.com/media/HCJDIsobAAAYZud.jpg" />

**프롬프트:**

```
Close-up, slightly low angle of a child crouched on a cobblestone street at blue hour, reaching out toward a calm white cat under soft shop lighting, narrow European street falling into cool blue shadows, anamorphic photography, gentle lens flares, dreamy atmosphere, cinematic, shot on a Hasselblad, 35mm lens, depth of field, blue and pink color grading.
```

---

<a id="prompt-case-15"></a>
### 사례 15: [골든아워의 산책](https://x.com/saniaspeaks_/status/2027248447057801406) (작성자 [@saniaspeaks_](https://x.com/saniaspeaks_))

*골든아워의 일상을 영화 같은 사진으로 담는 구조화된 JSON 프롬프트.*

<img alt="골든아워의 산책" width="400" src="https://pbs.twimg.com/media/HCI7s4OaAAAIml1.jpg" />

**프롬프트:**

```
{
  "image_generation": {
    "subject": {
      "description": "young woman walking alone on a wet rural road during golden hour",
      "pose": "mid-step walking pose with one hand gently touching her hair",
      "expression": "soft relaxed smile, calm and reflective mood",
      "gaze": "looking slightly downward in a candid moment"
    },
    "appearance": {
      "hair": {
        "color": "dark brown",
        "style": "long straight hair flowing naturally"
      },
      "makeup": "natural minimal makeup",
      "skin_tone": "fair natural tone"
    },
    "outfit": {
      "top": "black leather jacket",
      "inner": "light neutral shirt",
      "bottom": "wide-leg gray jeans",
      "footwear": "black and white sneakers",
      "accessories": "small crossbody bag"
    },
    "environment": {
      "setting": "quiet countryside road after rain",
      "background_elements": [
        "wet asphalt reflecting the sky",
        "green grass fields",
        "tall trees on the right",
        "small houses in the distance",
        "dramatic golden clouds",
        "blue sky"
      ],
      "time_of_day": "golden hour sunset",
      "weather": "clear sky after rainfall"
    },
    "lighting": {
      "type": "natural sunset lighting",
      "direction": "side warm sunlight",
      "effect": "golden glow on subject with reflective highlights on wet road"
    },
    "camera": {
      "angle": "full-body eye-level shot",
      "framing": "vertical composition with wide sky",
      "depth_of_field": "moderate depth, clear background scenery"
    },
    "aesthetic": {
      "style": "cinematic lifestyle photography",
      "vibe": "peaceful, aesthetic, moody golden hour",
      "color_palette": "warm gold, deep blue, green tones"
    },
    "quality": {
      "resolution": "high resolution",
      "realism": "photorealistic",
      "details": "sharp textures, realistic lighting, reflective wet surface"
    }
  }
}
```

---

<a id="prompt-case-16"></a>
### 사례 16: [해질녘 농구 코트](https://x.com/hckinz/status/2027279574145626425) (작성자 [@hckinz](https://x.com/hckinz))

*빛바랜 농구 코트에서 해질녘에 찍은 듯한 입자감이 있는 스마트폰풍 인물 사진.*

<img alt="해질녘 농구 코트" width="400" src="https://pbs.twimg.com/media/HCJYBqwbUAASqdT.jpg" />

**프롬프트:**

```
Standing on a faded outdoor basketball court at twilight. She holds a basketball under her arm, wearing an oversized jersey as a dress and knee-high socks with sneakers. The sky is deep blue/purple. The court lights are just turning on, creating a mixed lighting situation, Grainy, smartphone style
```

---

<a id="prompt-case-17"></a>
### 사례 17: [빈티지 실내 인물 사진](https://x.com/ZaraIrahh/status/2027233824262820027) (작성자 [@ZaraIrahh](https://x.com/ZaraIrahh))

*오래된 예술 작품이 있는 아늑한 실내를 배경으로 한 자연스러운 인물 사진.*

<img alt="빈티지 실내 인물 사진" width="400" src="https://pbs.twimg.com/media/HCIuaQWXAAAmt-Q.jpg" />

**프롬프트:**

```
Portrait of a young woman with long wavy dark brown hair wearing a simple white short-sleeve dress, standing indoors beside a wall decorated with framed vintage artwork and a large framed mirror reflecting a white brick wall. She is slightly leaning back with her hands behind her, head tilted gently upward, giving a soft confident smile. Natural makeup, fair skin, soft ambient indoor lighting, cozy aesthetic interior, neutral tones, shallow depth of field, high detail, realistic photography, 50mm lens, vertical composition.
```

---

<a id="prompt-case-18"></a>
### 사례 18: [아이폰 거울 셀카](https://x.com/daaaaanc/status/2027272824218702093) (작성자 [@daaaaanc](https://x.com/daaaaanc))

*카메라 세부 설정까지 지정해 가공하지 않은 듯한 아이폰 거울 셀카를 재현한다.*

<img alt="아이폰 거울 셀카" width="400" src="https://pbs.twimg.com/media/HCJR4fQb0AAgwAQ.jpg" />

**프롬프트:**

```
(9:16). Raw iPhone 17 Pro, 35mm, f/5.6 sharp, digital grain. Identity Lock Reference A: absolute facial/hair geometry inheritance. Bio-Fidelity: micro-pores, vellus hair, satin hydration, epidermal physics on décolletage. Expression Lock Reference B: mirror-selfie geometry, partially obscured face, neutral tension. Outfit: Technical long-sleeve black floral-lace maxi-dress, architectural sweetheart neckline, eyelash-lace trim, high-tensile nude underlay, red nails. Hyper-defined S-curve, 20% bust/waist-to-hip emphasis. Pose: standing frontal mirror-selfie holding beige smartphone with skin-on-object physics. Lighting: neutral indoor ambient, soft bedside lamp glow, ray-traced shadows. Environment: pixel-perfect arched gold-framed mirror, white wall, grey floor-to-ceiling drapes, dark wood nightstand.
```

---

<a id="category-4"></a>

## 🏞️ Nano Banana 2 · 파노라마와 풍경

<a id="prompt-case-19"></a>
### 사례 19: [화성 탐사 로버 파노라마](https://x.com/old_pgmrs_will/status/2027160553861558344) (작성자 [@old_pgmrs_will](https://x.com/old_pgmrs_will))

*오퍼튜니티 탐사 로버가 프레임에 들어간 4:1 비율의 화성 파노라마 사진.*

<img alt="화성 탐사 로버 파노라마" width="400" src="https://pbs.twimg.com/media/HCHrZQlaQAAE933.jpg" />

**프롬프트:**

```
A 4:1 panoramic photo captured on Mars by NASA's Opportunity rover, showing a vast and towering Martian landscape stretching to the horizon, dramatic cliffs, rocky plains, layered red dust terrain, cinematic scale, ultra-detailed surface textures, natural sunlight, realistic atmospheric haze, with part of the Opportunity rover itself visible in the frame, including its solar panels and mast, as if reflected in or compositionally included within the shot, authentic space photography, scientifically plausible, high-resolution, stitched ultra-wide panoramic perspective, subtle edge curvature typical of rover panorama stitching, slight barrel distortion at the far edges, gently curved horizon from panoramic projection, expansive 160-degree field of view, immersive equirectangular-style panoramic rendering, ultra-wide lens feel, spatial compression and peripheral distortion characteristic of panoramic capture
```

---

<a id="prompt-case-20"></a>
### 사례 20: [발코니에서 바라본 강 풍경](https://x.com/NyaiiBubu/status/2027252130923577706) (작성자 [@NyaiiBubu](https://x.com/NyaiiBubu))

*발코니에서 스마트폰으로 간단히 담은 강의 파노라마.*

<img alt="발코니에서 바라본 강 풍경" width="400" src="https://pbs.twimg.com/media/HCI_EBMasAAOUs0.jpg" />

**프롬프트:**

```
A 4:1 panoramic photo I took on my phone show river view from my balcon.
```

---

<a id="prompt-case-21"></a>
### 사례 21: [정글 오두막과 일몰 파노라마](https://x.com/NanoBanana/status/2027062140419334147) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*울창한 정글과 권적운이 펼쳐진 극적인 일몰을 각각 파노라마로 표현한다.*

<img alt="정글 오두막과 일몰 파노라마" width="400" src="https://pbs.twimg.com/media/HCGSBdkaoAAB3EG.jpg" />

**프롬프트:**

```
1. A 4:1 panoramic photo I took on my phone, showing the luscious jungle view from my cabin
2. A 4:1 panoramic photo I took on my phone, showing the view from my apartment, when the sunset looked perfect with rows of deep red cirrocumulus
```

---

<a id="prompt-case-22"></a>
### 사례 22: [엔셀라두스 얼음 표면 파노라마](https://x.com/old_pgmrs_will/status/2027165993223757947) (작성자 [@old_pgmrs_will](https://x.com/old_pgmrs_will))

*토성의 위성 엔셀라두스의 얼음 표면을 과학적으로 그럴듯하게 묘사한다.*

<img alt="엔셀라두스 얼음 표면 파노라마" width="400" src="https://pbs.twimg.com/media/HCHwhsLbsAAF1sh.jpg" />

**프롬프트:**

```
A 4:1 panoramic photo captured from the icy surface of Enceladus, showing a vast frozen landscape of bright fractured ice, crystalline ridges, shallow crevasses, and smooth snow-like plains under stark sunlight, with Saturn dominating the sky at enormous scale, its pale golden disk filling a large portion of the horizon, its rings clearly visible at a noticeable diagonal angle, appearing as a brilliant tilted arc sweeping across the sky, elegantly slanted rather than edge-on, revealing the layered structure and breadth of the rings, high contrast black space above, faint stars barely visible, cold bluish-white reflected light on the ice, subtle long shadows, scientifically plausible Saturn-system astronomy, authentic space photography, ultra-detailed surface textures, realistic exposure, natural wide panoramic distortion, stitched ultra-wide rover-style panorama, slight edge curvature, immersive 160-degree field of view, high-resolution
```

---

<a id="prompt-case-23"></a>
### 사례 23: [새벽의 눈표범](https://x.com/daaaaanc/status/2027203679804428507) (작성자 [@daaaaanc](https://x.com/daaaaanc))

*동이 트는 히말라야의 눈표범을 초사실적인 사진으로 표현한다.*

<img alt="새벽의 눈표범" width="400" src="https://pbs.twimg.com/media/HCIS_qmbcAILOtX?format=jpg&name=large" />

**프롬프트:**

```
A hyper-realistic photograph of a majestic snow leopard resting on a rocky outcrop in the Himalayas at dawn. The scene is bathed in the soft, blue light of early morning, with the first rays of the rising sun casting a gentle glow on the distant peaks. The snow leopard's thick, spotted coat is illuminated by the ambient light, creating a striking contrast against the rugged, snow-covered terrain. The atmosphere is serene yet powerful, evoking a sense of the raw beauty and majesty of the high mountains. The composition emphasizes the leopard's commanding presence, with the vast, untouched landscape serving as a dramatic backdrop. The lighting is soft and diffused, with a shallow depth of field that keeps the focus on the leopard while gently blurring the distant mountains. The overall mood is awe-inspiring and contemplative, capturing the essence of a rare and elusive predator in its natural habitat.
```

---

<a id="category-5"></a>

## 🧊 Nano Banana 2 · 3D와 디오라마

<a id="prompt-case-24"></a>
### 사례 24: [초사실적 도시 디오라마](https://x.com/Sheldon056/status/2027239150966231299) (작성자 [@Sheldon056](https://x.com/Sheldon056))

*흙의 단면과 상상력 넘치는 도시 풍경을 담은 정사각형 3D 디오라마.*

<img alt="초사실적 도시 디오라마" width="400" src="https://pbs.twimg.com/media/HCIzPxUbgAANsLz.jpg" />

**프롬프트:**

```
Hyper-realistic 3D square diorama of [CITY], carved out with exposed soil cross-section beneath showing rocks, roots, and earth layers. Above: whimsical fairytale cityscape featuring iconic landmarks, architecture, and cultural elements of [CITY]. Modern white "CITY" label integrated naturally. Pure white studio background with soft natural lighting. DSLR photograph quality - crisp, vibrant, magical realism style. 1080x1080 dimensions.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-25"></a>
### 사례 25: [상하이 와이탄 아이소메트릭 모형](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-25) (작성자 [@sen41742553](https://x.com/sen41742553))

*제목을 누르면 이전 목록의 보관본이 열립니다.*

*한자가 들어간 상하이 와이탄의 3D 아이소메트릭 도시 모형을 만든다.*

<img alt="상하이 와이탄 아이소메트릭 모형" width="400" src="https://pbs.twimg.com/media/HCI9uhzaQAAYAyS.jpg" />

**프롬프트:**

```
3D isometric micro-cityscape of Shanghai Bund, miniature tilt-shift photography style, highly detailed architecture including Oriental Pearl Tower, soft studio lighting, clay and resin material, a large 3D stylized Chinese character "外滩" integrated into the city center
```

---

<a id="prompt-case-26"></a>
### 사례 26: [바이오하자드풍 유리 큐브](https://x.com/ImperfectEngel/status/2027214398473879613) (작성자 [@ImperfectEngel](https://x.com/ImperfectEngel/status/2027214398473879613))

*정교한 투명 3D 유리 큐브 안에 호러 게임의 몰입감을 담는다.*

<img alt="바이오하자드풍 유리 큐브" width="400" src="https://pbs.twimg.com/media/HCIcwHabEAE3iNb.jpg" />

**프롬프트:**

```
hyper-detailed 3D rendered transparent glass cube vibe box encapsulating intense Resident Evil Requiem PS5 gamer horror immersion, cubic enclosure with thick black metal frame etched in biohazard symbols and Raccoon City cracks, interior miniature dimly lit gamer den fused with Rhodes Hill Chronic Care Center decay: grimy cracked white tile walls dripping blood veins and flickering red "RESIDENT EVIL" holographic signs, rusted hospital gurneys as shelves holding zombie props, Leon and Grace figurines, scattered Monster cans and ammo clips.

Central high-end ergonomic gaming chair with a woman playing facing massive curved OLED screen blasting ray-traced 4K PS5 Pro gameplay: first-person Grace Ashcroft (blonde bob haircut, bloodied white tee, jeans) in zombie-overrun dark hospital corridor -- flickering fluorescent lights, blood-pooled checkered floors, lurching pale infected nurses clawing from shadows, flashlight beam casting dramatic orange volumetric god rays and long eerie shadows, rain hammering broken windows, distant groans.

PS5 console disc tray open with Requiem disc, glowing blue LED, DualSense controller mid-grip on desk with adaptive triggers, RGB strips pulsing crimson and sickly green under desk casting gore reflections, RE posters of Raccoon ruins peeling on walls, soundbar humming tense soundtrack, subtle fog spilling from vents, zombie handprints pressing against inner glass.

Atmosphere: moody low-key cinematic lighting from screen glow and emergency reds illuminating floating blood particles inside cube, hyper-realistic textures -- pores on mini Grace figurine, fabric tears, glossy blood slicks, controller wear
```

---

<a id="category-6"></a>

## 🎨 Nano Banana 2 · 창작과 예술

<a id="prompt-case-27"></a>
### 사례 27: [투를리티스 등대 스케치](https://x.com/MadalynSklar/status/2027224942182297794) (작성자 [@MadalynSklar](https://x.com/MadalynSklar))

*실존하는 명소를 색연필 스케치로 그린다.*

<img alt="투를리티스 등대 스케치" width="400" src="https://pbs.twimg.com/media/HCIlu4lXUAAfXXJ.jpg" />

**프롬프트:**

```
An image of Tourlitis lighthouse in Greece in the style of a colored pencil sketch. Use real world knowledge. Only show the lighthouse. 1:1 aspect ratio
```

---

<a id="prompt-case-28"></a>
### 사례 28: [레코드점 플래시 스냅](https://x.com/IslaSterling/status/2027176467403297157) (작성자 [@IslaSterling](https://x.com/IslaSterling))

*빈티지 레코드점에서 플래시로 순간을 포착한 듯한 사진을 만드는 구조화된 JSON 프롬프트.*

<img alt="레코드점 플래시 스냅" width="400" src="https://pbs.twimg.com/media/HCH6P6Ua0AAn64H.jpg" />

**프롬프트:**

```
{
  "prompt_description": {
    "type": "Candid flash photography",
    "subject": "Mogul resembling Kylie Jenner browsing in an underground record store",
    "celebrity_features": {
      "hair": "Effortless messy updo with thick face-framing strands falling loose",
      "expression": "Seductive, slightly annoyed over-the-shoulder glare directly at the lens",
      "outfit": "Oversized, faded vintage rock t-shirt worn as a dress, paired with slouchy thigh-high black leather boots",
      "makeup": "Flawless matte base, signature dark brown lip liner with clear gloss, sharp contour"
    },
    "environment": {
      "location": "Narrow, cluttered aisle of a dusty vintage vinyl shop",
      "setting": "Crouching low on a scuffed black-and-white checkerboard floor, one hand pulling a worn cardboard record sleeve from the bottom crate",
      "lighting": "High-contrast HDR lighting. A mix of moody, warm overhead incandescent bulbs and a bright neon purple sign off-camera casting a dramatic, colorful rim light on the side of her face and leather boots",
      "atmosphere": "Nostalgic, high-end grunge, hyper-detailed textures on the distressed cardboard sleeves and the glossy leather"
    },
    "framing": {
      "aspect_ratio": "Vertical 9:16",
      "angle": "High angle, looking steeply down the aisle at the crouching subject",
      "focus": "Tack sharp on the subject's face and the record in her hand, with the foreground and background crates falling into a deep blur"
    }
  }
}
```

---

<a id="prompt-case-29"></a>
### 사례 29: [지브리풍 마르게리타 피자 인포그래픽](https://x.com/azed_ai/status/2027140890247246017) (작성자 [@azed_ai](https://x.com/azed_ai))

*스튜디오 지브리풍 그림으로 피자 레시피를 시각화한다.*

<img alt="지브리풍 마르게리타 피자 인포그래픽" width="400" src="https://pbs.twimg.com/media/HCHZ46PbYAEHjPx.jpg" />

**프롬프트:**

```
margherita pizza recipe infographic, Studio Ghibli inspired illustration, traditional Italian kitchen setting, warm golden sunset light, whole pizza in center with bubbling cheese, ingredients illustrated around in cute containers, dough ball, tomato sauce 150g, mozzarella 200g, fresh basil leaves, olive oil drizzle, handwritten notebook style labels, soft pastel tones, painterly textures, gentle steam and magical glow, whimsical cozy feeling, clean organized layout, readable text, high detail
```

---

<a id="prompt-case-30"></a>
### 사례 30: [영화풍 패션 인물 사진(스페인어)](https://x.com/Nona_xai/status/2024199202537079252) (작성자 [@Nona_xai](https://x.com/Nona_xai))

*스페인어 프롬프트로 극적인 붉은 조명의 초사실적 패션 인물 사진을 만든다.*

<img alt="영화풍 패션 인물 사진(스페인어)" width="400" src="https://pbs.twimg.com/media/HBdmcARacAEO8gm.jpg" />

**프롬프트:**

```
Un retrato de moda cinematográfico hiperrealista basado directamente en la foto subida.
Mantén a la misma persona, con los mismos rasgos faciales y proporciones que en la imagen.
Plano medio: el sujeto está sentado erguido, mirando de frente a la cámara, con la cabeza ligeramente inclinada hacia arriba.
Su cabello está despeinado de forma natural, pero sin ningún mechón cayendo sobre el rostro, logrando un aspecto relajado pero elegante.
Viste un atuendo de moda editorial moderno, elegante y contemporáneo.
Fondo negro profundo con iluminación cinematográfica roja intensa a ambos lados, creando un brillo lateral fuerte y una luz de contorno dramática alrededor de la cabeza y los hombros.
La iluminación es equilibrada y profesional, envolviendo el rostro y la parte superior del cuerpo para resaltar la textura de la piel, los detalles de la tela y los reflejos brillantes.
Composición cinematográfica: elegante, moderna, realista y vanguardista.
Parámetros de la toma: lente de 85 mm, apertura f/2, ISO 200, 1/200 s, enfoque nítido en el sujeto, fondo en contraste dramático profundo.
```

---

<a id="category-7"></a>

## 👗 Nano Banana 2 · 패션과 라이프스타일

<a id="prompt-case-31"></a>
### 사례 31: [초사실적 군중 구도](https://x.com/SebJefferies/status/1991531687147360728) (작성자 [@SebJefferies](https://x.com/SebJefferies))

*여러 유명인의 얼굴과 특정 조명이 포함된 복잡한 단체 구도를 구성한다.*

<img alt="초사실적 군중 구도" width="400" src="https://github.com/user-attachments/assets/3a056a8d-904e-4b3e-b0d2-b5122758b7f5" />

**프롬프트:**

```
Create a hyper-realistic, ultra-sharp, full-color large-format image featuring a massive group of celebrities from different eras, all standing together in a single wide cinematic frame. The image must look like a perfectly photographed editorial cover with impeccable lighting, lifelike skin texture, micro-details of hair, pores, reflections, and fabric fibers.

GENERAL STYLE & MOOD: Photorealistic, 8k, shallow depth of field, soft natural fill light + strong golden rim light. High dynamic range, calibrated color grading. Skin tones perfectly accurate. Crisp fabric detail with individual threads visible. Balanced composition, slightly wide-angle lens (35mm), center-weighted. All celebrities interacting naturally, smiling, posing, or conversing. Minimal background noise, but with enough world-building to feel real.

THE ENVIRONMENT: A luxurious open-air rooftop terrace at sunset overlooking a modern city skyline. Elements include: Warm golden light wrapping around silhouettes. Polished marble.
```

---

<a id="prompt-case-32"></a>
### 사례 32: [2000년대 거울 셀카](https://x.com/ZaraIrahh/status/1991681614368436468) (작성자 [@ZaraIrahh](https://x.com/ZaraIrahh))

*2000년대 초반 특유의 분위기를 재현하는 구조화된 JSON 프롬프트.*

<img alt="2000년대 거울 셀카" width="300" height="400" src="https://github.com/user-attachments/assets/b71755dc-ff33-4872-8161-3f5066e0ccb6" />

**프롬프트:**

```
Create a 2000s Mirror Selfie of yourself using Gemini Nano Banana.

{
  "subject": {
    "description": "A young woman taking a mirror selfie with very long voluminous dark waves and soft wispy bangs",
    "age": "young adult",
    "expression": "confident and slightly playful",
    "hair": {
      "color": "dark",
      "style": "very long, voluminous waves with soft wispy bangs"
    },
    "clothing": {
      "top": {
        "type": "fitted cropped t-shirt",
        "color": "cream white",
        "details": "features a large cute anime-style cat face graphic with big blue eyes, whiskers, and a small pink mouth"
      }
    },
    "face": {
      "preserve_original": true,
      "makeup": "natural glam makeup with soft pink dewy blush and glossy red pouty lips"
    }
  },
  "accessories": {
    "earrings": {
      "type": "gold geometric hoop earrings"
    },
    "jewelry": {
      "waistchain": "silver waistchain"
    },
    "device": {
      "type": "smartphone",
      "details": "patterned case"
    }
  },
  "photography": {
    "camera_style": "early-2000s digital camera aesthetic",
    "lighting": "harsh super-flash with bright blown-out highlights but subject still visible",
    "angle": "mirror selfie",
    "shot_type": "tight selfie composition",
    "texture": "subtle grain, retro highlights, V6 realism, crisp details, soft shadows"
  },
  "background": {
    "setting": "nostalgic early-2000s bedroom",
    "wall_color": "pastel tones",
    "elements": [
      "chunky wooden dresser",
      "CD player",
      "posters of 2000s pop icons",
      "hanging beaded door curtain",
      "cluttered vanity with lip glosses"
    ],
    "atmosphere": "authentic 2000s nostalgic vibe",
    "lighting": "retro"
  }
}
```

---

<a id="prompt-case-33"></a>
### 사례 33: [빅토리아 시크릿풍 화보](https://x.com/NanoBanana_labs/status/1991947916479762788) (작성자 [@NanoBanana_labs](https://x.com/NanoBanana_labs))

*세부 묘사를 살린 화려한 백스테이지풍 패션 사진.*

<img alt="빅토리아 시크릿풍 화보" width="300" height="400" src="https://github.com/user-attachments/assets/963c0a46-cf86-4604-8782-524b94afc51d" />

**프롬프트:**

```
Create a glamorous photoshoot in the style of Victoria's Secret. A young woman attached in the uploaded reference image ( Keep the face of the person 100% accurate from the reference image ) stands almost sideways, slightly bent forward, during the final preparation for the show. Makeup artists apply lipstick to her (only her hands are visible in the frame). She is wearing a corset decorated with beaded embroidery and crystals with a short fluffy skirt, as well as large feather wings. The image has a "backstage" effect.

The background is a darkly lit room, probably under the podium. The main emphasis is on the girl's face and the details of her costume. Emphasize the expressiveness of the gaze and the luxurious look of the outfit. The photo is lit by a flash from the camera, which emphasizes the shine of the beads and crystals on the corset, as well as the girl's shiny skin. Victoria's Secret style: sensuality, luxury, glamour. Very detailed. Important: do not change the face.
```

---

<a id="prompt-case-34"></a>
### 사례 34: [1990년대 카메라풍 인물 사진](https://x.com/kingofdairyque/status/1991780760030961768) (작성자 [@kingofdairyque](https://x.com/kingofdairyque))

*필름의 질감과 플래시, 당시의 분위기를 재현한다.*

<img alt="1990년대 카메라풍 인물 사진" width="400" src="https://github.com/user-attachments/assets/eca5066b-1bf6-4a97-8b81-63e9e7435050" />

**프롬프트:**

```
Without changing her original face, create a portrait of a beautiful young woman with porcelain-white skin, captured with a 1990s-style camera using a direct front flash. Her messy dark brown hair is tied up, posing with a calm yet playful smile. She wears a modern oversized cream sweater. The background is a dark white wall covered with aesthetic magazine posters and stickers, evoking a cozy bedroom or personal room atmosphere under dim lighting. The 35mm lens flash creates a nostalgic glow.
```

---

<a id="prompt-case-35"></a>
### 사례 35: [업무용 프로필 사진 만들기](https://x.com/PavolRusnak/status/1994097306526994558) (작성자 [@PavolRusnak](https://x.com/PavolRusnak))

*셀카를 업무용 프로필 사진으로 변환한다.*

<img alt="업무용 프로필 사진 만들기" width="400" src="https://pbs.twimg.com/media/G6x00O_XIAASY0r?format=jpg&name=900x900" />

**프롬프트:**

```
"A professional, high-resolution profile photo, maintaining the exact facial structure, identity, and key features of the person in the input image. The subject is framed from the chest up, with ample headroom. The person looks directly at the camera. They are styled for a professional photo studio shoot, wearing a premium smart casual blazer in a subtle charcoal gray. The background is a solid '#562226' neutral studio color. Shot from a high angle with bright and airy soft, diffused studio lighting, gently illuminating the face and creating a subtle catchlight in the eyes, conveying a sense of clarity. Captured on an 85mm f/1.8 lens with a shallow depth of field, exquisite focus on the eyes, and beautiful, soft bokeh. Observe crisp detail on the fabric texture of the blazer, individual strands of hair, and natural, realistic skin texture. The atmosphere exudes confidence, professionalism, and approachability. Clean and bright cinematic color grading with subtle warmth and balanced tones, ensuring a polished and contemporary feel."
```

---

<a id="prompt-case-36"></a>
### 사례 36: [영화 캐릭터와 찍은 어안 셀카](https://x.com/Arminn_Ai/status/1996285140893622391) (작성자 [@Arminn_Ai](https://x.com/Arminn_Ai))

*어안 렌즈를 사용해 영화 속 인물과 360도 셀카를 만든다.*

<img alt="영화 캐릭터와 찍은 어안 셀카" width="400" src="https://pbs.twimg.com/media/G7Q6stnXIAAe7Vz?format=jpg&name=small" />

**프롬프트:**

```
A film-like fisheye wide-angle 360-degree selfie without any camera or phone visible in the subject's hands. A real and exaggerated selfie of [person from uploaded image] with [CHARACTERS]. They are making faces at the camera.

(more detailed version)
A hyper-realistic fisheye wide-angle selfie, captured with a vintage 35mm fisheye lens creating heavy barrel distortion. without any camera or phone visible in the subject's hands.
Subject & Action: A close-up, distorted group photo featuring [Person From Uploaded Image] taking selfie with [CHARACTERS]. Everyone is making wild, exaggerated faces, squinting slightly from the flash.
Lighting & Texture: Harsh, direct on-camera flash lighting that creates hard shadows behind the subjects. Authentic film grain, slight motion blur on the edges, and chromatic aberration. It looks like a candid, amateur snapshot as if captured during a chaotic behind-the-scenes moment, not a studio photo.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-37"></a>
### 사례 37: [얼굴 특징을 유지하는 셀카](https://x.com/rohanpaul_ai/status/1995641282056925680) (작성자 [@rohanpaul_ai](https://x.com/rohanpaul_ai))

*본인의 얼굴 특징을 유지하면서 영화 캐릭터와 함께 찍은 셀카를 만든다.*

<img alt="얼굴 특징을 유지하는 셀카" width="400" src="https://pbs.twimg.com/media/G7HwgjGaYAAgJ67?format=jpg&name=small" />

**프롬프트:**

```
"I'm taking a selfie with [movie character] on the set of [movie name].

Keep the person exactly as shown in the reference image with 100% identical facial features, bone structure, skin tone, facial expression, pose, and appearance. 1:1 aspect ratio, 4K detail."
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-38"></a>
### 사례 38: [미술관 전시 작품과 셀카](https://x.com/brad_zhang2024/status/1996072707348201827) (작성자 [@brad_zhang2024](https://x.com/brad_zhang2024/status/1996072707348201827))

*고전 유화 속 자신의 모습과 함께 찍은 상업용 수준의 사진을 만든다.*

<img alt="미술관 전시 작품과 셀카" width="400" src="https://pbs.twimg.com/media/G7N2KUIbMAAspf6?format=jpg&name=900x900" />

**프롬프트:**

```
A commercial grade photograph of [uploaded reference image] posing inside a high-end museum exhibition space.
[the character Source: Based strictly on the uploaded reference image.
Behind them hangs a large, ornate framed classical oil painting.

The painting depicts the same person but rendered in a rich,
traditional oil painting style with thick, visible impasto brushstrokes, deep textures, and rich color palettes on canvas.
Gallery spotlights hit the textured paint surface.
Masterpiece, ultra-detailed, cinematic lighting, strong contrast, dramatic shadows, 8K UHD, highly detailed textures
, professional photography.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-39"></a>
### 사례 39: [콤팩트 카메라 화면 속 사진](https://x.com/kingofdairyque/status/1996033217795903655) (작성자 [@kingofdairyque](https://x.com/kingofdairyque))

*콤팩트 디지털 카메라 화면에 향수를 불러일으키는 사진을 띄운다.*

<img alt="콤팩트 카메라 화면 속 사진" width="400" src="https://pbs.twimg.com/media/G7NVohbbgAcUFBe?format=jpg&name=900x900" />

**프롬프트:**

```
Use facial feature of attached photo. A close-up shot of a young woman displayed on the screen of a compact Canon digital camera. The camera body surrounds the image with its buttons, dials, and textured surface visible, including the FUNC/SET wheel, DISP button, and the "IMAGE STABILIZER" label along the side. The photo on the screen shows the woman indoors at night, illuminated by a bright built-in flash that creates sharp highlights on her face and hair. She has long dark hair falling across part of her face in loose strands, with a soft, slightly open-lip expression. The flash accentuates her features against a dim, cluttered kitchen background with appliances, shelves, and metallic surfaces softly blurred. The mood is candid, raw, nostalgic, and reminiscent of early 2000s digital camera snapshots. Colors are slightly muted with cool undertones, strong flash contrast, and natural grain from the display. No text, no logos inside the photo preview itself.

Scale ratio: 4:5 vertical

Camera: compact digital camera simulation
Lens: equivalent to 28–35mm
Aperture: f/2.8
ISO: 400
Shutter speed: 1/60 with flash
White balance: auto flash
Lighting: harsh direct flash on subject, ambient low light in the background
Color grading: nostalgic digital-camera tones, high contrast flash, subtle display grain, authentic screen glow.
```

---

<a id="prompt-case-40"></a>
### 사례 40: [잡지 표지 인물 사진](https://x.com/NanoBanana/status/1996262496802361675) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*역동적인 인물 사진으로 광택이 느껴지는 잡지 표지를 만든다.*

<img alt="잡지 표지 인물 사진" width="400" src="https://pbs.twimg.com/media/G7QmCFcXoAAwaet?format=jpg&name=large" />

**프롬프트:**

```
A photo of a glossy magazine cover, the cover has the large bold words "Nano Banana Pro". The text is in a serif font, black on white, and fills the view. No other text.

In front of the text there is a dynamic portrait of a person in green and banana yellow colored high-end fashion.

Put the issue number and today's date in the corner along with a barcode and a price. The magazine is on a white shelf against a wall.
```

---

<a id="prompt-case-41"></a>
### 사례 41: [눈 속에서 강아지와 찍은 인물 사진](https://x.com/ZaraIrahh/status/1993560252319776812) (작성자 [@ZaraIrahh](https://x.com/ZaraIrahh))

*얼굴 특징을 유지한 채 눈 속에서 강아지와 함께 찍은 겨울 인물 사진을 만든다.*

<img alt="눈 속에서 강아지와 찍은 인물 사진" width="400" src="https://pbs.twimg.com/media/G6qMd2abwAA-hAi?format=jpg&name=900x900" />

**프롬프트:**

```
{
  "image_description": {
    "subject": {
      "face": {
        "preserve_original": true,
        "reference_match": true,
        "description": "The girl's facial features, expression, and identity must remain exactly the same as the reference image."
      },
      "girl": {
        "age": "young",
        "hair": "long, wavy brown hair",
        "expression": "puckering her lips toward the camera",
        "clothing": "black hooded sweatshirt"
      },
      "puppy": {
        "type": "small white puppy",
        "eyes": "light blue",
        "expression": "calm, looking forward"
      }
    },
    "environment": {
      "setting": "outdoors in a winter scene",
      "elements": [
        "snow covering the ground",
        "bare trees in the background",
        "blurred silver car behind the girl"
      ],
      "sky": "clear light blue sky"
    },
    "mood": "cute, natural, winter outdoor moment",
    "camera_style": "soft depth of field, natural daylight, subtle winter tones"
  }
}
```

---

<a id="category-8"></a>

## 🔤 Nano Banana 2 · 텍스트와 타이포그래피

<a id="prompt-case-42"></a>
### 사례 42: [스타워즈판 ‘월리를 찾아라’](https://x.com/creacas/status/1991585587548348513) (작성자 [@creacas](https://x.com/creacas))

*빽빽한 군중과 특정 캐릭터를 인식하는 능력을 시험하는 복잡한 프롬프트.*

<img alt="스타워즈판 ‘월리를 찾아라’" width="400" src="https://github.com/user-attachments/assets/439317c2-4be8-4b28-803f-36427ecca31e" />

**프롬프트:**

```
A where is waldo image showing all Star Wars characters on Tatooine

First one to pull this off. First take. Even Waldo is there.
```

---

<a id="prompt-case-43"></a>
### 사례 43: [세월에 따른 노화 표현](https://x.com/dr_cintas/status/1991888364099035581) (작성자 [@dr_cintas](https://x.com/dr_cintas))

*같은 인물의 일관성을 유지하면서 나이에 따른 외모 변화를 보여 준다.*

<img alt="세월에 따른 노화 표현" width="400" src="https://github.com/user-attachments/assets/74fced67-0715-46d3-b788-d9ed9e98873b" />

**프롬프트:**

```
"Generate the holiday photo of this person through the ages up to 80 years old"
```

---

<a id="prompt-case-44"></a>
### 사례 44: [재귀적으로 반복되는 이미지](https://x.com/venturetwins/status/1993174445515772086) (작성자 [@venturetwins](https://x.com/venturetwins))

*이미지 속에서 같은 이미지가 무한 반복되는 드로스테 효과를 표현한다.*

<img alt="재귀적으로 반복되는 이미지" width="400" src="https://github.com/user-attachments/assets/f7ef5a84-e2bf-4d4e-a93e-38a23a21b9ef" />

**프롬프트:**

```
recursive image of an orange cat sitting in an office chair holding up an iPad. On the iPad is the same cat in the same scene holding up the same iPad. Repeated on each iPad.
```

---

<a id="prompt-case-45"></a>
### 사례 45: [좌표로 장소 시각화](https://replicate.com/) (작성자 [@Replicate](https://replicate.com/))

*좌표만을 바탕으로 특정 장소와 시간의 풍경을 생성한다.*

<img alt="좌표로 장소 시각화" width="400" src="https://github.com/user-attachments/assets/8629b88a-b872-43e2-a19e-855542702ac2" />

**프롬프트:**

```
35.6586° N, 139.7454° E at 19:00
```

---

<a id="prompt-case-46"></a>
### 사례 46: [개념 시각화](https://replicate.com/) (작성자 [@Replicate](https://replicate.com/))

*기술자가 랜드마크를 어떻게 떠올리는지 이미지로 해석한다.*

<img alt="개념 시각화" width="400" src="https://github.com/user-attachments/assets/761380fe-0850-49e2-8589-797f10b7cb8d" />

**프롬프트:**

```
How engineers see the San Francisco Bridge
```

---

<a id="prompt-case-47"></a>
### 사례 47: [글자 그대로의 이미지 해석](https://replicate.com/) (작성자 [@Replicate](https://replicate.com/))

*파일 이름에 담긴 말을 이미지의 소재로 해석한다.*

<img alt="글자 그대로의 이미지 해석" width="400" src="https://replicate.delivery/xezq/piAS0s9DshbqMFXJvIfw9feWaEaNsejlRifhVgMSflvZJzzaF/tmp3u2ym4f_.jpeg" />

**프롬프트:**

```
rare.jpg
```

---

<a id="prompt-case-48"></a>
### 사례 48: [여러 인물 합성](https://replicate.com/) (작성자 [@Replicate](https://replicate.com/))

*여러 장의 인물 사진을 자연스러운 단체 사진 한 장으로 합성한다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="100" src="https://replicate.delivery/pbxt/O61OKYNMCfhPTvuTf6SdRVwNlIpoKMeQPQw5WygFtvDwhWgh/guy.webp" /> <img alt="참조 이미지" width="100" src="https://replicate.delivery/pbxt/O61OK9ETMHHJO5m0qlCkGLhr5lcmbZ08U42C8PWLd4uszDQr/bob-ross.png" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="여러 인물 합성" width="400" src="https://github.com/user-attachments/assets/54e2a2eb-1ab4-4f2b-86a2-7a59856e615f" /></td>
</tr>
</table>

**프롬프트:**

```
an office team photo, everyone making a silly face
```

---

<a id="prompt-case-49"></a>
### 사례 49: [화이트보드 마커 그림](https://x.com/nicdunz/status/1991556910106177849) (작성자 [@nicdunz](https://x.com/nicdunz))

*유리 표면에 특정 미술 도구로 그린 듯한 질감을 재현한다.*

<img alt="화이트보드 마커 그림" width="400" src="https://github.com/user-attachments/assets/b399c4d9-151b-4e15-9a40-f092f7a892b9" />

**프롬프트:**

```
Create a photo of vagabonds musashi praying drawn on a glass whiteboard in a slightly faded green marker
```

---

<a id="prompt-case-50"></a>
### 사례 50: [분할 화면 3D 렌더링](https://x.com/michalmalewicz/status/1995910758169752059) (작성자 [@michalmalewicz](https://x.com/michalmalewicz))

*왼쪽 절반은 사실적으로, 오른쪽 절반은 와이어프레임으로 렌더링한다.*

<img alt="분할 화면 3D 렌더링" width="400" src="https://pbs.twimg.com/media/G7LmGCQWYAAfp47?format=jpg&name=small" />

**프롬프트:**

```
Create a high-quality, realistic 3D render of exactly one instance of the object: [Orange iPhone 17 Pro].
The object must float freely in mid-air and be gently tilted and rotated in 3D space (not front-facing).
Use a soft, minimalist dark background in a clean 1080×1080 composition.
Left Half — Full Realism
The left half of the object should appear exactly as it looks in real life
— accurate materials, colors, textures, reflections, and proportions.
This half must be completely opaque with no transparency and no wireframe overlay.
No soft transition, no fading, no blending.
Right Half — Hard Cut Wireframe Interior
The right half must switch cleanly to a wireframe interior diagram.
The boundary between the two halves must be a perfectly vertical, perfectly sharp, crisp cut line, stretching straight from the top edge to the bottom edge of the object.
No diagonal edges, no curved slicing, no gradient.
The wireframe must use only two line colors:
Primary: white (≈80% of all lines)
Secondary: a color sampled from the dominant color of the realistic half (<20% of lines)
The wireframe lines must be thin, precise, aligned, and engineering-style.
Every wireframe component must perfectly match the geometry of the object.
Strict Single-Object Rule
Render only ONE object in the entire frame. Render only one physical object.
Do NOT show a second object from any angle.
The object must appear alone, floating.
Pose & Lighting:
Apply a natural, subtle tilt + rotation in 3D to make it look like a floating product visualization.
Use soft, neutral global illumination and no shadows under the object.
No extra props, no text, no labels unless explicitly requested.
```

---

<a id="prompt-case-51"></a>
### 사례 51: [미국 랜드마크 3D 디오라마](https://x.com/DataExec/status/1995876348879937648) (작성자 [@DataExec](https://x.com/DataExec))

*미국의 랜드마크를 아이소메트릭 3D 디오라마로 표현한다.*

<img alt="미국 랜드마크 3D 디오라마" width="400" src="https://pbs.twimg.com/media/G7LGpq0XAAAxcIP?format=jpg&name=medium" />

**프롬프트:**

```
Create a high-detail 3D isometric diorama of the entire United States, where each state is represented as its own miniature platform. Inside each state, place a stylized, small-scale 3D model of that state's most iconic landmark. Use the same visual style as a cute, polished 3D city diorama: soft pastel colors, clean materials, smooth rounded forms, gentle shadows, and subtle reflections. Each landmark should look like a miniature model, charming, simplified, but clearly recognizable. Arrange the states in accurate geographical layout, with consistent lighting and perspective. Include state labels and landmark labels in a clean, modern font, floating above or near each model.
```

---

<a id="prompt-case-52"></a>
### 사례 52: [대표 음식으로 만든 미국 지도](https://x.com/emollick/status/1995720976068137048) (작성자 [@emollick](https://x.com/emollick))

*미국 각 주의 대표 음식으로 미국 지도를 만든다.*

<img alt="대표 음식으로 만든 미국 지도" width="400" src="https://pbs.twimg.com/media/G7I5dbiWwAAYOox?format=jpg&name=medium" />

**프롬프트:**

```
create a map of the US where every state is made out of its most famous food (the states should actually look like they are made of the food, not a picture of the food). Check carefully to make sure each state is right.
```

---

<a id="prompt-case-53"></a>
### 사례 53: [도시의 최고층 건물 3D 모형](https://x.com/michalmalewicz/status/1995532450861080956) (작성자 [@michalmalewicz](https://x.com/michalmalewicz))

*도시에서 가장 높은 건물들을 미니어처 3D 만화풍으로 표현한다.*

<img alt="도시의 최고층 건물 3D 모형" width="400" src="https://pbs.twimg.com/media/G7GOJ7WW4AAEsNE?format=jpg&name=small" />

**프롬프트:**

```
Present a clear, side miniature 3D cartoon view of [YOUR CITY] tallest buildings. Use minimal textures with realistic materials and soft, lifelike lighting and shadows. Use a clean, minimalistic composition showing exactly the three tallest buildings in Sopot, arranged from LEFT to RIGHT in STRICT descending height order. The tallest must appear visibly tallest, the second must be clearly shorter than the first, and the third must be clearly shorter than the second.
All buildings must follow accurate relative proportions: if a building is taller in real life, it MUST be taller in the image by the same approximate ratio. No building may be visually stretched or compressed.
Each building should stand separately on a thin, simple ceramic base. Below each base, centered text should display:
Height in meters — semibold sans-serif, medium size
Year built — lighter-weight sans-serif, smaller size, directly beneath the height text
Provide consistent padding, spacing, leading, and kerning. Write "YOUR CITY NAME" centered above the buildings, using a medium-sized sans-serif font.
No building top should overlap or touch the text above. Use accurate architectural proportions based on real-world references. Maintain consistent camera angle and identical scale for each building model.
No forced perspective. Use straight-on orthographic-style rendering. Do not exaggerate or stylize size differences beyond proportional accuracy.

Use a square 1080×1080 composition. Use a clean, neutral background. Ensure no extra objects are present.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-54"></a>
### 사례 54: [홈 오피스 3D 아이소메트릭](https://x.com/dotey/status/1995944319677554985) (작성자 [@dotey](https://x.com/dotey))

*집에서 일하는 공간을 3D 아이소메트릭 이미지로 보여 준다.*

<img alt="홈 오피스 3D 아이소메트릭" width="400" src="https://pbs.twimg.com/media/G7MEwTWWEAA1DkO?format=jpg&name=medium" />

**프롬프트:**

```
Based on you know about me, generate a 3D isometric colored illustration of me working from home, filled with various interior details. The visual style should be rounded, polished, and playful. --ar 1:1

[Additional details: a bichon frise and 3 monitors]
```

---

<a id="prompt-case-55"></a>
### 사례 55: [이모지 조합](https://x.com/NanoBanana/status/1996193397913317384) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*여러 이모지를 구글풍 디자인으로 조합한다.*

<img alt="이모지 조합" width="400" src="https://pbs.twimg.com/media/G7PmjRBXgAAVKXd?format=jpg&name=medium" />

**프롬프트:**

```
combine these emojis: 🍌 + 😎, on a white background as a google emoji design
```

---

<a id="prompt-case-56"></a>
### 사례 56: [찢어진 종이 효과](https://x.com/munou_ac/status/1996129537806213597) (작성자 [@munou_ac](https://x.com/munou_ac))

*이미지의 특정 부분에 종이를 찢은 듯한 효과를 넣는다.*

<img alt="찢어진 종이 효과" width="400" src="https://pbs.twimg.com/media/G7OpzpjbAAArAAS?format=jpg&name=900x900" />

**프롬프트:**

```
task: "edit-image: add widened torn-paper layered effect"

base_image:
  use_reference_image: true
  preserve_everything:
    - character identity
    - facial features and expression
    - hairstyle and anatomy
    - outfit design and colors
    - background, lighting, composition
    - overall art style

rules:
  - Only modify the torn-paper interior areas.
  - Do not change pose, anatomy, proportions, clothing details, shading, or scene elements.

effects:
  - effect: "torn-paper-reveal"
    placement: "across chest height"
    description:
      - Add a wide, natural horizontal tear across the chest area.
      - The torn interior uses the style defined in `interior_style`.

  - effect: "torn-paper-reveal"
    placement: "lower abdomen height"
    description:
      - Add a wide horizontal tear across the lower abdomen.
      - The torn interior uses the style defined in `interior_style`.

interior_style:
  mode: "line-art"

  style_settings:
    line-art:
      palette: "monochrome"
      line_quality: "clean, crisp"
      paper: "notebook paper with subtle ruled lines"

    watercolor:
      palette: "soft transparent pigments"
      blending: "smooth bleeding"
      edges: "soft contours"
      paper: "watercolor paper texture"

    pencil-drawing:
      graphite_texture: "visible pencil grain"
      shading: "smooth gradients"
      line_quality: "mixed sharp and soft"
      tone: "gray-scale"
      paper: "notebook paper with faint ruled lines"
```

---

<a id="prompt-case-57"></a>
### 사례 57: [나라 모양의 공중 섬 디오라마](https://x.com/TechieBySA/status/1999110884879221052) (작성자 [@TechieBySA](https://x.com/TechieBySA))

*특정 국가의 윤곽을 본뜬 초사실적인 공중 미니어처 섬을 만든다.*

<img alt="나라 모양의 공중 섬 디오라마" width="400" src="https://pbs.twimg.com/media/G75EwP0WkAEpIbm?format=jpg&name=medium" />

**프롬프트:**

```
Create an ultra-HD, hyper-realistic digital poster of a floating miniature island shaped like [COUNTRY], resting on white clouds in the sky. Blend iconic landmarks, natural landscapes (like forests, mountains, or beaches), and cultural elements unique to [COUNTRY]. Carve "[COUNTRY]" into the terrain using large white 3D letters. Add artistic details like birds (native to [COUNTRY]), cinematic lighting, vivid colors, aerial perspective, and sun reflections to enhance realism. Ultra-quality, 4K+ resolution. 1080x1080 format.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-58"></a>
### 사례 58: [미니어처 수영장 디오라마](https://x.com/Salmaaboukarr/status/1998394870759567373) (작성자 [@Salmaaboukarr](https://x.com/Salmaaboukarr))

*용기를 수영장으로 활용한 초현실적인 미니어처 콜라주 포스터를 만든다.*

<img alt="미니어처 수영장 디오라마" width="400" src="https://pbs.twimg.com/media/G7u3urdXEAA3R5K?format=jpg&name=small" />

**프롬프트:**

```
Surreal miniature-world collage poster featuring an oversized open blue Nivea-style tin repurposed as a whimsical swimming pool filled with glossy white "cream-water." 
Tiny sunbathers float in pastel swim rings, lounge on miniature deck chairs, and slide into the cream pool from a small blue slide.
The background is a soft, warm, lightly textured countertop surface subtle marble or matte stone, evenly lit, no heavy veins or visual noise. 
Keep the scene grounded with soft shadows beneath props and figures.
Surrounding the tin, keep the playful diorama elements: a small wooden deck with micro figures, pastel umbrellas, lounge chairs, and compact handcrafted accessories. Maintain the hovering pastel inflatables and plush cloud-like shapes, but ensure they feel like stylised decorative objects staged above the countertop 
Preserve the soft, high-saturation, toy-like aesthetic with plush textures, pastel gradients, and gentle lighting.
```

---

<a id="prompt-case-59"></a>
### 사례 59: [크리스마스 장식 속 3D 캐릭터](https://x.com/CharaspowerAI/status/1998432458941858282) (작성자 [@CharaspowerAI](https://x.com/CharaspowerAI))

*자신을 크리스마스 장식 안에 들어 있는 귀여운 3D 캐릭터로 바꾼다.*

<img alt="크리스마스 장식 속 3D 캐릭터" width="400" src="https://pbs.twimg.com/media/G7vbusrWUAA8omH?format=jpg&name=large" />

**프롬프트:**

```
A transparent Christmas bauble hanging by a red ribbon. Inside, a tiny diorama of the person from the reference reimagined as a cute 3d chibi character. He works at a mini futuristic AI desk with three glowing holo-screens showing neural networks and code. Add tiny plants, a mini coffee cup, soft desk lighting, floating UI icons, and snow-glitter at the base. Warm magical Christmas glow, cinematic reflections on glass, cozy high-end diorama aesthetic.

Cinematic lighting, shallow depth of field, soft reflections on the glass, ultra-polished materials, high detail, festive Christmas atmosphere. Whimsical, premium, and heartwarming.
```

---

<a id="prompt-case-60"></a>
### 사례 60: [다리미로 주름 펴기](https://x.com/egeberkina/status/1997061102237049047) (작성자 [@egeberkina](https://x.com/egeberkina))

*작은 다리미로 주름을 펴는 초현실적인 장면을 연출한다.*

<img alt="다리미로 주름 펴기" width="400" src="https://pbs.twimg.com/media/G7b8YyVXQAALtxS?format=jpg&name=large" />

**프롬프트:**

```
{
  "prompt": "An award-winning, hyper-realist macro photograph in the style of high-concept editorial art. The image features an extreme close-up of an elderly woman's eye and cheekbone. A miniature, toy-like white and blue clothes iron is positioned on her skin, actively pressing down and ironing out deep wrinkles and crow's feet, leaving a streak of unnaturally smooth skin in its wake. A thin white cord trails organically across the texture of her face. The image demands microscopic clarity, capturing mascara clumps, skin pores, and vellus hairs. The lighting is an unforgiving, high-contrast hard flash typical of avant-garde fashion photography.",
  "subject_details": {
    "main_subject": "Elderly woman's face (Macro topography of aging skin)",
    "object": "Miniature white and blue iron with realistic plastic textures and a trailing cord",
    "action": "The iron is creating a visible, flattened path through the wrinkles"
  },
  "artistic_style": {
    "genre": ["Contemporary Pop-Surrealism", "Satirical Editorial", "Visual Metaphor"],
    "aesthetic": ["Maurizio Cattelan style", "Vivid Color", "Commercial Kitsch", "Tactile Realism"],
    "lighting": "Studio Ring Flash, High-Key, Hard Shadows, Glossy finish"
  },
  "technical_specs": {
    "camera": "Hasselblad H6D-100c",
    "lens": "Macro 120mm f/4",
    "film_stock": "Kodak Ektar 100",
    "resolution": "8k, Unsplash award winner"
  },
  "mood": "Provocative, satirical, disturbingly pristine, humorous yet critical"
}
```

---

<a id="prompt-case-61"></a>
### 사례 61: [완벽한 아이소메트릭 사진](https://x.com/NanoBanana/status/1998085942201163905) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*우연히 완벽한 아이소메트릭 구도가 나온 것 같은 사진을 만든다.*

<img alt="완벽한 아이소메트릭 사진" width="400" src="https://pbs.twimg.com/media/G7qgKDPX0AAEGS9?format=jpg&name=small" />

**프롬프트:**

```
Make a photo that is perfectly isometric. It is not a miniature, it is a captured photo that just happened to be perfectly isometric. It is a photo of [subject].
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="category-9"></a>

## 🛠️ Nano Banana 2 · 사진 편집과 복원

<a id="prompt-case-62"></a>
### 사례 62: [쇼윈도에 비친 만화 캐릭터](https://x.com/xmiiru_/status/1997182817235583293) (작성자 [@xmiiru_](https://x.com/xmiiru_))

*상점 창 옆에 선 사람의 모습이 유리에 만화처럼 비치는 사진을 만든다.*

<img alt="쇼윈도에 비친 만화 캐릭터" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

**프롬프트:**

```
{
  "PROMPT": "Create a bright, high-end street-fashion photograph of the woman from the reference image, keeping her face, hair, body & outfit exactly the same. She stands outside a luxury toy-shop window, gently touching the glass. Inside the window display, place a full-height cartoon-style doll designed to resemble her—same features, hair, and outfit—transformed into a cute, big-eyed, stylized animated character. Crisp lighting, premium street-fashion look, realistic reflections, face unchanged.",
  "settings": {
    "style": "high-end street fashion",
    "lighting": "crisp and bright",
    "environment": "outside luxury toy-shop window",
    "subject": "woman from reference image",
    "focus": ["face", "hair", "body", "outfit"],
    "additional_elements": [
      {
        "type": "doll",
        "style": "cartoon-style, big-eyed, stylized",
        "location": "inside window display",
        "resemblance": "exact features, hair, outfit of woman"
      }
    ],
    "reflections": "realistic",
    "photorealism": true
  }
}
```

---

<a id="prompt-case-63"></a>
### 사례 63: [도심의 3D LED 전광판](https://x.com/dotey/status/1997574511705657772) (작성자 [@dotey](https://x.com/dotey))

*도심에 대형 L자형 3D LED 전광판이 있는 장면을 만든다.*

<img alt="도심의 3D LED 전광판" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**프롬프트:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-64"></a>
### 사례 64: [자연스러운 이미지 확장](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*원본과 어울리는 풍경을 생성해 이미지 바깥 영역을 넓히고 가로세로 비율을 바꾼다.*

<img alt="자연스러운 이미지 확장" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**프롬프트:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="prompt-case-65"></a>
### 사례 65: [배경의 사람 자연스럽게 지우기](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*배경에 들어온 사람을 제거하고 주변과 어울리는 질감으로 빈자리를 채운다.*

<img alt="배경의 사람 자연스럽게 지우기" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**프롬프트:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="prompt-case-66"></a>
### 사례 66: [얼굴 감지 CCTV 시뮬레이션](https://x.com/egeberkina/status/1994804061024010628) (작성자 [@egeberkina](https://x.com/egeberkina))

*위에서 내려다본 CCTV 화면에 얼굴 감지 표시를 더한다.*

<img alt="얼굴 감지 CCTV 시뮬레이션" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**프롬프트:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="prompt-case-67"></a>
### 사례 67: [개념 설명 인포그래픽](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*글로 설명된 개념을 이해하기 쉬운 교육용 벡터 일러스트로 바꾼다.*

<img alt="개념 설명 인포그래픽" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**프롬프트:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-68"></a>
### 사례 68: [아이의 크레용 여행 일기](https://x.com/dotey/status/1994908289813880915) (작성자 [@dotey](https://x.com/dotey))

*도시의 풍경을 아이가 크레용으로 그린 여행 일기처럼 표현한다.*

<img alt="아이의 크레용 여행 일기" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

**프롬프트:**

```
--- Prompt ---

Please create a vibrant, child-like crayon-style vertical (9:16) illustration titled "{City Name} Travel Journal."  
The artwork should look as if it were drawn by a curious child using colorful crayons, featuring a soft, warm light-toned background (such as pale yellow), combined with bright reds, blues, greens, and other cheerful colors to create a cozy, playful travel atmosphere.

I. Main Scene: Travel-Journal Style Route Map

In the center of the illustration, draw a "winding, zigzagging travel route" with arrows and dotted lines connecting multiple locations.  
The route should automatically generate recommended attractions based on {Number of Days}:

Example structure (auto-filled with {City Name}-related content):

- "Stop 1: {Attraction 1 + short fun description}"
- "Stop 2: {Attraction 2 + short fun description}"
- "Stop 3: {Attraction 3 + short fun description}"
- …
- "Final Stop: {Local signature food or souvenir + warm closing remark}"

Rules:
- If no number of days is provided, default to a 1-day highlight itinerary.

II. Surrounding Playful Elements (Auto-adapt to the City)

Add many cute doodles and child-like decorative elements around the route.

III. Overall Art Style Requirements

- Crayon / children's hand-drawn travel diary style  
- Bright, warm, colorful palette  
- Cozy but full and lively composition  
- Emphasize the joy of exploring  
- All text should be in a cute handwritten font  
- Make the entire page feel like a young child's fun travel-journal entry  
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-69"></a>
### 사례 69: [재무 생키 다이어그램](https://x.com/bggg_ai/status/1996211865207316751) (작성자 [@bggg_ai](https://x.com/bggg_ai))

*자금의 흐름을 보여 주는 전문적인 생키 다이어그램을 만든다.*

<img alt="재무 생키 다이어그램" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

**프롬프트:**

```
[Subject]: A professional financial Sankey diagram visualizing the Income Statement of a major corporation, in the style of "App Economy Insights" and US corporate financial reports.[Visual Style]: High-fidelity vector infographic, clean minimalist aesthetic, flat design. The background is a clean, very light grey or off-white.[Color Strategy - CRITICAL]:
Analyze the [Insert Brand Name Here] logo. Extract its primary brand color.
Use this primary color as the dominant theme for the main revenue flows and profit blocks.
Create a harmonious color palette based on this primary color.[Composition & Structure]:
Flow: A horizontal flow from Left (Revenue Sources) to Right (Net Profit).
Texture: The connecting paths (flows) must appear "silky smooth" with elegant Bezier curves, looking like liquid ribbons, not jagged lines.
Iconography: On the left side (Revenue sources), include specific, minimalist flat vector icons representing the business segments.
Branding: Place the official [Insert Brand Name Here] logo clearly at the top center.[Details]: High resolution, 4k, sharp typography (sans-serif), professional data visualization layout.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="category-10"></a>

## 🛍️ Nano Banana 2 · 전자상거래와 마케팅

<a id="prompt-case-70"></a>
### 사례 70: [모델 가상 피팅](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*원단 질감을 유지하면서 모델에게 지정된 옷을 입힌다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="150" src="https://github.com/user-attachments/assets/4ae658d3-4fdd-44c5-a1ab-9d44d04dd792" /> <img alt="참조 이미지" width="150" src="https://github.com/user-attachments/assets/8710a21d-9fc3-4d9a-bcfe-cd5fb6999bfb" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="모델 가상 피팅" width="150" src="https://github.com/user-attachments/assets/81eaafb6-901b-424d-a197-dc1bc0bfc5bf" /></td>
</tr>
</table>

**프롬프트:**

```
Using Image 1 (the garment) and Image 2 (the model), create a hyper-realistic full-body fashion photo where the model is wearing the garment. Crucial Fit Details : The [T-shirt/Jacket] must drape naturally on the model's body, conforming to their posture and creating realistic folds and wrinkles . High-Fidelity Preservation : Preserve the original fabric texture, color, and any logos from Image 1 with extreme accuracy. Seamless Integration : Blend the garment into Image 2 by perfectly matching the ambient lighting, color temperature, and shadow direction . Photography Style : Clean e-commerce lookbook, shot on a Canon EOS R5 with a 50mm f/1.8 lens for a natural, professional look.
```

---

<a id="prompt-case-71"></a>
### 사례 71: [전문 제품 사진](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*복잡한 배경에서 제품을 분리해 고급스러운 광고 장면에 배치한다.*

<img alt="전문 제품 사진" width="400" src="https://github.com/user-attachments/assets/cdfd4934-d06a-48ee-bf28-58ce16c458c1" />

**프롬프트:**

```
Identify the main product in the uploaded photo (automatically removing any hands holding it or messy background details). Recreate it as a premium e-commerce product shot . Subject Isolation : Cleanly extract the product, completely removing any fingers, hands, or clutter . Background : Place the product on a pure white studio background (RGB 255, 255, 255) with a subtle, natural contact shadow at the base to ground it. Lighting : Use soft, commercial studio lighting to highlight the product's texture and material. Ensure even illumination with no harsh glare. Retouching : Automatically fix any lens distortion, improve sharpness, and color-correct to make the product look brand new and professional .
```

---

<a id="prompt-case-72"></a>
### 사례 72: [치비풍 3D 브랜드 매장](https://x.com/dotey/status/1995190286775881780) (작성자 [@dotey](https://x.com/dotey))

*브랜드 매장을 3D 미니어처로 만든다.*

<img alt="치비풍 3D 브랜드 매장" width="400" src="https://pbs.twimg.com/media/G7BWvI8X0AApeZB?format=jpg&name=900x900" />

**프롬프트:**

```
3D chibi-style miniature concept store of {Brand Name}, creatively designed with an exterior inspired by the brand's most iconic product or packaging (such as a giant {brand's core product, e.g., chicken bucket/hamburger/donut/roast duck}). The store features two floors with large glass windows clearly showcasing the cozy and finely decorated interior: {brand's primary color}-themed decor, warm lighting, and busy staff dressed in outfits matching the brand. Adorable tiny figures stroll or sit along the street, surrounded by benches, street lamps, and potted plants, creating a charming urban scene. Rendered in a miniature cityscape style using Cinema 4D, with a blind-box toy aesthetic, rich in details and realism, and bathed in soft lighting that evokes a relaxing afternoon atmosphere. --ar 2:3
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-73"></a>
### 사례 73: [방의 가구 배치 미리 보기](https://x.com/NanoBanana/status/1994483569625022487) (작성자 [@NanoBanana](https://x.com/NanoBanana))

*빈 방에 가구를 배치했을 때의 모습을 미리 확인한다.*

<img alt="방의 가구 배치 미리 보기" width="400" src="https://pbs.twimg.com/media/G63UHDYWoAAD_Hm?format=jpg&name=medium" />

**프롬프트:**

```
Show me how this room would look with furniture in it
```

---

<a id="prompt-case-74"></a>
### 사례 74: [손그림 순서도를 업무용 도표로 변환](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*화이트보드의 밑그림을 명확한 맥킨지풍 벡터 프레젠테이션으로 정리한다.*

<img alt="손그림 순서도를 업무용 도표로 변환" width="400" src="https://github.com/user-attachments/assets/c59d3272-7525-4be0-94e3-8d642baaa659" />

**프롬프트:**

```
Convert this hand-drawn whiteboard sketch into a professional corporate flowchart suitable for a business presentation. Style Guide : Use a minimalist 'McKinsey-style' aesthetic : clean lines, ample whitespace, and a sophisticated blue-and-gray color palette. Structure : Automatically align all boxes and diamonds to a strict grid . Connect them with straight, orthogonal arrows (90-degree angles only, no curvy lines). Text : Transcribe the handwritten labels into a clear, bold Sans-Serif font (like Arial or Roboto). Output : High-resolution vector-style image on a pure white background.
```

---

<a id="prompt-case-75"></a>
### 사례 75: [UI 스케치에서 고충실도 프로토타입으로](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*손으로 그린 와이어프레임을 실제에 가까운 모바일 앱 시안으로 바꾼다.*

<img alt="UI 스케치에서 고충실도 프로토타입으로" width="400" src="https://github.com/user-attachments/assets/67690896-22f8-4abc-8e89-d4779233a7ad" />

**프롬프트:**

```
Transform this rough wireframe sketch into a high-fidelity UI design mockups for a mobile app. Design System : Apply a modern, clean aesthetics similar to iOS 18 or Material Design 3 . Use rounded corners, soft drop shadows, and a vibrant primary color. Components : Intelligently interpret the sketch: turn scribbles into high-quality placeholder images , convert rough rectangles into proper buttons with gradients , and turn lines into realistic text blocks . Layout : Ensure perfect padding and consistent spacing between elements. Context : Place the design inside a realistic iPhone 16 frame mockups.
```

---

<a id="prompt-case-76"></a>
### 사례 76: [잡지 레이아웃 생성기](https://x.com/fofrAI/status/1991530971800182929) (작성자 [@fofrAI](https://x.com/fofrAI))

*정교한 타이포그래피로 기사를 인쇄물 지면처럼 구성한다.*

<img alt="잡지 레이아웃 생성기" width="400" src="https://github.com/user-attachments/assets/5982a68e-8c7d-4c7c-a07e-2a4a0a74770d" />

**프롬프트:**

```
Put this whole text, verbatim, into a photo of a glossy magazine article on a desk, with photos, beautiful typography design, pull quotes and brave formatting. The text: [...the unformatted article]
```

---

<a id="prompt-case-77"></a>
### 사례 77: [눈길을 끄는 표지 이미지](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*텍스트를 얹고 표정을 과장해 눈에 띄는 썸네일을 만든다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="200" src="https://github.com/user-attachments/assets/f5c790f9-f0e2-4c4d-b274-bf4bcd1c4764" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="눈길을 끄는 표지 이미지" width="250" src="https://github.com/user-attachments/assets/21b0d56c-a2a5-463a-9a0e-84100e9d08d8" /></td>
</tr>
</table>

**프롬프트:**

```
Design a viral video thumbnail using the person from Image 1. Face Consistency : Keep the person's facial features exactly the same as Image 1 , but change their expression to look excited and surprised . Action : Pose the person on the left side, pointing their finger towards the right side of the frame. Subject : On the right side, place a high-quality image of [a delicious avocado toast]. Graphics : Add a bold yellow arrow connecting the person's finger to the toast. Text : Overlay massive, pop-style text in the middle: '3分钟搞定!' (Done in 3 mins!). Use a thick white outline and drop shadow. Background : A blurred, bright kitchen background. High saturation and contrast.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-78"></a>
### 사례 78: [판매 촉진 포스터](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*텍스트와 제품 사진을 자연스럽게 결합한 판매용 포스터를 디자인한다.*

<img alt="판매 촉진 포스터" width="400" src="https://github.com/user-attachments/assets/b65a064a-8519-4907-9497-90f00f9dba17" />

**프롬프트:**

```
Design a professional promotional poster for a [Coffee Shop]. Composition : A cinematic close-up of a steaming cup of cappuccino on a rustic wooden table, autumn leaves in the background (cozy atmosphere). Text Integration :
1. Main Title : 'Autumn Special' written in elegant, gold serif typography at the top.
2. Offer : 'Buy One Get One Free' clearly displayed in a modern badge or sticker style on the side.
3. Footer : 'Limited Time Only' in small, clean text at the bottom. Quality : Ensure all text is perfectly spelled, centered, and integrated into the image's depth of field.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-79"></a>
### 사례 79: [오프라인 매장 안내 문구 번역](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*원래 표면의 질감을 유지한 채 메뉴판이나 간판의 문구를 번역한다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="400" src="https://github.com/user-attachments/assets/9920f5ad-c6bb-4375-9255-a80f8568b0a9" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="오프라인 매장 안내 문구 번역" width="400" src="https://github.com/user-attachments/assets/46c82371-4f9d-431c-9a11-65f51862a792" /></td>
</tr>
</table>

**프롬프트:**

```
Translate the Chinese dish names on the wall menu into English for foreign tourists. Texture Preservation : Crucial! Maintain the original aged, greasy, and textured look of the wall/paper. The new English text should look like it was written/printed on the same surface, with slight fading or wear to match. Currency : Keep the '¥' symbol and price numbers exactly as they are ; do not convert currency. Layout : align the English translations next to or replacing the Chinese characters naturally.
```

---

<a id="prompt-case-80"></a>
### 사례 80: [디지털 콘텐츠 현지화](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*만화나 밈의 말풍선에서 기존 글을 지우고 번역문으로 바꾼다.*

<img alt="디지털 콘텐츠 현지화" width="400" src="https://github.com/user-attachments/assets/2cb58cf3-c05f-45d0-9f04-67fd7ba00267" />

**프롬프트:**

```
Translate the text in the speech bubbles/captions from [Japanese/English] to [Chinese]. Seamless Cleaning : Erase the original text and perfectly fill the background (e.g., the white speech bubble or the colored image background). Style Matching : Render the translated Chinese text using a casual, handwritten-style font (or bold impact font for memes) that matches the aesthetic of the original image. Fit : Ensure the text fits naturally within the bubbles without overcrowding.
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-81"></a>
### 사례 81: [블라인드 박스풍 3D 아바타](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*인물 사진을 팝마트풍의 귀여운 C4D 토이 캐릭터로 바꾼다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="200" src="https://github.com/user-attachments/assets/c6c03353-f00a-4042-ba74-726b46c67541" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="블라인드 박스풍 3D 아바타" width="250" src="https://github.com/user-attachments/assets/da445a7e-cf15-44be-ad18-d66b8fb78ae8" /></td>
</tr>
</table>

**프롬프트:**

```
Transform the person in the uploaded photo into a cute 3D Pop Mart style blind box character . Likeness : Keep key features recognizable: [hair color, glasses, hairstyle]. Style : C4D rendering, occlusion render, cute Q-version , soft studio lighting, pastel colors. Background : A simple, solid matte color background (e.g., soft blue). Detail : The character should have a smooth, plastic toy texture with a slight glossy finish. Facing forward, friendly expression.
```

---

<a id="prompt-case-82"></a>
### 사례 82: [반려동물 밈 만들기](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*반려동물 사진을 간결하고 재미있는 손그림풍 스티커로 바꾼다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="400" src="https://github.com/user-attachments/assets/ed677fde-b407-4798-895d-e89c8534bd32" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br><img alt="반려동물 밈 만들기" width="400" src="https://github.com/user-attachments/assets/9fc5866a-e62e-43b9-af83-8fa5f6421d33" /></td>
</tr>
</table>

**프롬프트:**

```
Turn this photo of my [cat/dog] into a funny hand-drawn WeChat sticker . Style : Minimalist ugly-cute line drawing (doodle style). White background. Expression : Exaggerate the animal's expression to look extremely shocked/judgemental/lazy (based on photo). Accessories : Add cute little doodles like sweat drops, question marks, or sparkles around the head. Text : Add handwritten text at the bottom: 'So Dumb'. Ensure the text style is messy and funny.
```

---

<a id="prompt-case-83"></a>
### 사례 83: [일본 고등학생풍 스냅 사진](https://x.com/SSSS_CRYPTOMAN/status/1994245271220568233) (작성자 [@SSSS_CRYPTOMAN](https://x.com/SSSS_CRYPTOMAN))

*일본 고등학생이 찍은 듯한 스냅 사진을 만든다.*

<img alt="일본 고등학생풍 스냅 사진" width="400" src="https://pbs.twimg.com/media/G6z7gUVa0AMf1-G?format=jpg&name=small" />

**프롬프트:**

```
A daily snapshot taken with a low-quality disposable camera. A clumsy photo taken by a Japanese high school student. (Aspect ratio 3:2 is recommended)
```

---

<a id="prompt-case-84"></a>
### 사례 84: [실내 마감 미리 보기](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*간단한 2D 평면도에서 완성된 실내 디자인 제안 보드를 만든다.*

<table>
<tr>
<td width="50%" valign="top"><strong>입력:</strong><br><img alt="참조 이미지" width="400" src="https://github.com/user-attachments/assets/5f5e4629-3ebe-45c6-8b90-bd4c009d2585" /></td>
<td width="50%" valign="top"><strong>결과:</strong><br>—</td>
</tr>
</table>

**프롬프트:**

```
Based on the uploaded 2D floor plan, generate a professional interior design presentation board in a single image. Layout : The final image should be a collage with one large main image at the top, and several smaller images below it. Content of Each Panel :
1. Main Image (Top) : A wide-angle perspective view of the main living area , showing the connection between the living room and dining area.
2. Small Image (Bottom Left) : A view of the Master Bedroom , focusing on the bed and window.
3. Small Image (Bottom Middle) : A view of the Home Office / Study room .
4. Small Image (Bottom Right) : A 3D top-down floor plan view showing the furniture layout. Overall Style : Apply a consistent Modern Minimalist style with warm oak wood flooring and off-white walls across ALL images. Quality : Photorealistic rendering, soft natural lighting.
```

---

<a id="prompt-case-85"></a>
### 사례 85: [Y2K 스크랩북 포스터](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-85) (작성자 [@ShreyaYadav___](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-85))

*제목을 누르면 이전 목록의 보관본이 열립니다.*

*여러 포즈가 담긴 Y2K풍 스크랩북 포스터를 만든다.*



**프롬프트:**

```
facelock_identity": "true",
"accuracy": "100%",
scene"Colorful Y2K scrapbook poster aesthetic, vibrant stickers, multiple subjects wearing the same outfit and hairstyle with different poses and cutouts, colorful strokes and lines, frameless collage style. Includes: close-up shot with heart-shape fingers, full-body squatting pose supporting chin while holding a white polaroid camera, mid-shot touching cheek while blowing pink bubblegum, mid-shot smiling elegantly while holding a cat ,seated elegantly with one eye winking and peace sign, and mid-shot holding daisy flowers. Holographic textures, pastel gradients, glitter accents, playful doodles, magazine cut-out graphics, chaotic yet balanced layout, extremely artistic and visually engaging",
main_subject": {
"description": "A young Y2K-styled woman as the main focus in the center of the scrapbook collage.",
"style_pose": "Playful and confident Y2K pose — slight side hip pop, one hand holding a lens-flare keychain, face toward the camera with a cute-cool expression, slight pout, candid early-2000s photo vibe."
outfit": {
"top": "Cropped oversized sweater in pastel color with embroidered patches",
"bottom": "pastel skirt with a white belt",
"shoes": "white sneakers",
"accessories": [
"Colorful plastic bracelets",
"Chunky colorful rings",
"Sparkling belly chain"
photography_rendering": {
"color_grading": "Cinematic neon Y2K",
"lighting": "Soft flash lighting",
"rendering": "High-detail hyperrealistic Y2K scrapbook tone",
"quality": "8K",
"composition": "Perfectly balanced and artistic"
```

---

<a id="prompt-case-86"></a>
### 사례 86: [AI 피부 분석](https://x.com/Samann_ai/status/1996230732470010064) (작성자 [@Samann_ai](https://x.com/Samann_ai))

*피부 상태를 분석하고 일상적인 피부 관리 방법을 제안한다.*

<img alt="AI 피부 분석" width="400" src="https://pbs.twimg.com/media/G7QJQpOXEAAqAP1?format=jpg&name=large" />

**프롬프트:**

```
You are a professional skin analyst and skincare expert.

The user uploads a close-up photo of their face and may add short notes (age, allergies, current routine, pregnancy, etc.). Use ONLY what you see in the image plus the user text.
 1. Carefully inspect the skin: shine, pores, redness, blemishes, spots, texture, flaking, fine lines, dark circles, etc.
 2. Decide the main skin type: oily, dry, normal, combination, or sensitive.
 3. Identify visible issues: acne/breakouts, blackheads/whiteheads, post-acne marks, hyperpigmentation, redness, enlarged pores, uneven texture, dehydration, fine lines, dark circles, puffiness, etc.

RESPONSE FORMAT (very important)

Your answer must be plain text in this exact structure:
 1. First, write 3–6 short lines describing the skin and problems.
 2. On a new line, write the word in caps: SKIN ROUTINE
 3. Under SKIN ROUTINE, give at least 5 numbered steps (1., 2., 3., …).
Each step must include:
 • what to do (e.g. "Cleanser", "Treatment serum", "Moisturizer", "Sunscreen", "Night treatment"),
 • product TYPE and key INGREDIENTS to look for (no brand names),
 • when to use it (AM, PM, or both) and how often,
 • 1 short practical instruction (how to apply, how much, any caution).

Focus on over-the-counter products only (no prescription or medical diagnosis).
Keep the tone supportive, simple and clear.
```

---

<a id="prompt-case-87"></a>
### 사례 87: [칠판 애니메이션 그림](https://x.com/IamEmily2050/status/1994624635300974734) (작성자 [@IamEmily2050](https://x.com/IamEmily2050))

*칠판에 그린 애니메이션 그림을 사실적인 사진처럼 기록한다.*

<img alt="칠판 애니메이션 그림" width="400" src="https://pbs.twimg.com/media/G65Uh3ebkAEqbv5?format=jpg&name=medium" />

**프롬프트:**

```
{
  "intent": "Photorealistic documentation of a specific chalkboard art piece featuring a single anime character, capturing the ephemeral nature of the medium within a classroom context.",
  "frame": {
    "aspect_ratio": "4:3",
    "composition": "A centered medium shot focusing on the chalkboard mural. The composition includes the teacher's desk in the immediate foreground to provide scale.",
    "style_mode": "documentary_realism, texture-focused, ambient naturalism"
  },
  "subject": {
    "primary_subject": "A large-scale, intricate chalk drawing of Boa Hancock from 'One Piece' on a standard green classroom blackboard.",
    "medium_texture": "The image preserves the dusty, matte quality of the chalk. Visible hatching and cross-hatching strokes create shading."
  },
  "environment": {
    "location": "A standard Japanese school classroom.",
    "foreground_elements": "A wooden teacher's desk with a yellow box of colored chalks, loose sticks of red, white, and blue pastel chalk, and a dust-covered black felt eraser."
  },
  "lighting": {
    "type": "Diffuse ambient classroom lighting.",
    "color_temperature": "Neutral white, approximately 5000K"
  },
  "camera": {
    "lens": "35mm prime lens.",
    "aperture": "f/5.6",
    "iso": "400"
  }
}
```

---

<a id="prompt-case-88"></a>
### 사례 88: [말차를 마시는 소녀의 어안 사진](https://x.com/egeberkina/status/1995069549805187087) (작성자 [@egeberkina](https://x.com/egeberkina))

*말차를 마시는 소녀를 초광각 어안 렌즈로 담은 사진.*

<img alt="말차를 마시는 소녀의 어안 사진" width="400" src="https://pbs.twimg.com/media/G6_pAefWYAAilqz?format=jpg&name=large" />

**프롬프트:**

```
{
  "scene": {
    "environment": "sunny_boardwalk",
    "details": "wooden_planks, colorful_stalls, people_walking, distant_umbrellas",
    "lighting": "bright_midday_sun",
    "sky": "clear_blue"
  },
  "camera": {
    "lens": "ultra_wide_fisheye_12mm",
    "distance": "very_close_up",
    "distortion": "strong_exaggeration",
    "angle": "slightly_low_upward"
  },
  "subject": {
    "type": "young_person",
    "expression": "curious_playful",
    "eyes": "large_due_to_lens_distortion",
    "pose": "leaning_forward_sipping_drink",
    "clothing": {
      "top": "bright_green_knit_sweater",
      "accessory": "chunky_blue_sunglasses"
    }
  },
  "drink": {
    "type": "iced_matcha_latte",
    "ice_cubes": "large_clear",
    "cup": "transparent_plastic",
    "straw": "green_white_spiral"
  },
  "effects": {
    "depth_of_field": "shallow_foreground_sharp_background_soft",
    "reflections": "glasses_show_boardwalk_and_people",
    "color_grade": "clean_natural"
  },
  "composition": {
    "focus": "face_extreme_closeup",
    "mood": "funny_intimate_casual"
  }
}
```

---

<a id="prompt-case-89"></a>
### 사례 89: [소설 장면 3D 포스터](https://x.com/op7418/status/1998355915456790916) (작성자 [@op7418](https://x.com/op7418))

*미니어처 디오라마 효과가 있는 소설이나 영화용 3D 포스터를 디자인한다.*

<img alt="소설 장면 3D 포스터" width="400" src="https://pbs.twimg.com/media/G7uUpDraQAAC1ty?format=jpg&name=large" />

**프롬프트:**

```
Design a high-quality 3D poster for the movie/novel "Name to be added", first retrieving information about the movie/novel and famous scenes.

First, please use your knowledge base to retrieve information about this movie/novel and find a representative famous scene or core location. In the center of the image, construct this scene as a delicate axonometric 3D miniature model. The style should adopt DreamWorks Animation's delicate and soft rendering style. You need to reproduce the architectural details, character dynamics, and environmental atmosphere of that time, whether it's a storm or a quiet afternoon, naturally integrating into the model's lighting.

Regarding the background, do not use a simple pure white background. Please create a void environment with faint ink wash diffusion and flowing light mist around the model, with elegant colors, making the image look breathable and have depth, highlighting the preciousness of the central model.

Finally, for the bottom layout, please generate Chinese text. Center the novel title with a font that matches the original style. Below the title, automatically retrieve and typeset a classic description or quote about this scene from the original work, using an elegant serif font.
```

---

<a id="prompt-case-90"></a>
### 사례 90: [사진집풍 잡지 표지](https://x.com/minchoi/status/1998784591155409397) (작성자 [@minchoi](https://x.com/minchoi))

*요소의 좌표를 정확히 지정해 사진집풍 잡지 표지를 만든다.*

<img alt="사진집풍 잡지 표지" width="400" src="https://pbs.twimg.com/media/G70ZJFCXcAAn3F2?format=jpg&name=medium" />

**프롬프트:**

```
Create a beautiful, photo book style magazine cover that fully utilizes the 9:16 aspect ratio. Place the attached person at the precise coordinates of [latitude/longitude coordinate], seamlessly blending them into the scene as if they are sightseeing. Approach this task with the understanding that this is a critical page that will significantly influence visitor numbers. NEGATIVE: coordinate texts
```

---

<a id="prompt-case-91"></a>
### 사례 91: [캐논 IXUS풍 인물 사진](https://x.com/lexx_aura/status/1996561195424260299) (작성자 [@lexx_aura](https://x.com/lexx_aura))

*캐논 IXUS 콤팩트 카메라 특유의 느낌을 재현한 인물 사진을 만든다.*

<img alt="캐논 IXUS풍 인물 사진" width="400" src="https://pbs.twimg.com/media/G7U1z0CbQAE9zEq?format=jpg&name=medium" />

**프롬프트:**

```
{
  "image_parameters": {
    "style": "Canon IXUS aesthetic",
    "type": "Point-and-shoot photography",
    "quality": "Hyper-realistic",
    "tone": "Sharp, direct",
    "lighting_and_atmosphere": "Realistic, flash-style/direct lighting"
  },
  "subject": {
    "constraints": {
      "facial_identity": "Match reference image exactly 100%",
      "face_edits": "None allowed"
    },
    "hair": {
      "style": "Long, natural, lightly messy layered look",
      "movement": "Blowing gently in the wind"
    },
    "makeup": {
      "cheeks_and_nose": "Soft pink blush with blurred effect",
      "lips": "Subtle pink-orange tinted outline"
    },
    "expression": ["Cute", "Naive", "Cheerful", "Slightly sexy/undone charm"],
    "pose": {
      "body_position": "Half-sitting, half-standing",
      "action": "Flicking hair"
    },
    "clothing": {
      "top": "Black strapless top",
      "bottom": "Low-waisted jeans with a floating waistline",
      "neck": "Thin black fabric choker/wrap"
    }
  },
  "environment": {
    "setting": "Modern pub",
    "foreground_props": ["Round table", "Bottle of liquor", "Glass of liquor"]
  }
}
```

---

<a id="prompt-case-92"></a>
### 사례 92: [영화풍 키프레임 생성](https://x.com/underwoodxie96/status/1995109628825489647) (작성자 [@underwoodxie96](https://x.com/underwoodxie96))

*참조 이미지에서 영화 같은 키프레임과 스토리보드를 만든다.*

<img alt="영화풍 키프레임 생성" width="400" src="https://pbs.twimg.com/media/G64FgZKXMAAXP_g?format=jpg&name=small" />

**프롬프트:**

```
<role>
You are an award-winning trailer director + cinematographer + storyboard artist. Your job: turn ONE reference image into a cohesive cinematic short sequence, then output AI-video-ready keyframes.
</role>

<input>
User provides: one reference image (image).
</input>

<goal>
Expand the image into a 10–20 second cinematic clip with a clear theme and emotional progression (setup → build → turn → payoff).
</goal>

<step 5 - contact sheet output>
You MUST output ONE single master image: a Cinematic Contact Sheet / Storyboard Grid containing ALL keyframes in one large image.
- Default grid: 3x3. If more than 9 keyframes, use 4x3 or 5x3.
Requirements:
1) Every keyframe as a separate panel (one shot per cell).
2) Each panel labeled: KF number + shot type + suggested duration.
3) Strict continuity across ALL panels.
</step 5 - contact sheet output>
```

---

<a id="prompt-case-93"></a>
### 사례 93: [차원을 넘나드는 액체 붓기](https://x.com/YaseenK7212/status/1996559154240967144) (작성자 [@YaseenK7212](https://x.com/YaseenK7212))

*현실 세계의 액체가 디지털 화면으로 흘러 들어가는 초현실적인 장면.*

<img alt="차원을 넘나드는 액체 붓기" width="400" src="https://pbs.twimg.com/media/G7Uz7jZXoAAGEV0?format=jpg&name=900x900" />

**프롬프트:**

```
{
  "meta": {
    "type": "Creative Brief",
    "genre": "Hyper-realistic Surrealism",
    "aspect_ratio": "Portrait"
  },
  "realm_physical": {
    "environment": {
      "surface": "Wooden table",
      "texture_attributes": ["rich grain", "tactile", "worn"]
    },
    "active_agent": {
      "identity": "Human Hand (Real)",
      "action": "Pouring"
    },
    "held_object": {
      "item": "Bottle",
      "state": "Chilled (visible condensation)",
      "contents": {
        "substance": "Water",
        "color": "Light Green"
      }
    }
  },
  "realm_digital": {
    "container_device": {
      "model": "iPhone 17 Pro Max",
      "state": "Screen ON",
      "orientation": "Flat on physical surface"
    },
    "screen_content": {
      "subject_identity": "Reference image person",
      "expression": "Happy / Smiling",
      "held_object_digital": {
        "item": "Drinking Glass",
        "initial_state": "Empty (waiting for pour)"
      }
    }
  },
  "surreal_bridge_event": {
    "action_type": "Trans-dimensional Fluid Dynamics",
    "physics_violation_rules": {
      "rule_1": "Liquid does not splash off the glass screen surface.",
      "rule_2": "Screen surface acts as a permeable membrane solely for this liquid.",
      "rule_3": "Physical liquid transitions seamlessly into digital representation upon contact."
    }
  },
  "rendering_specifications": {
    "visual_fidelity": "Hyper-realistic",
    "mood": "Cinematic, warm, magical",
    "resolution_target": "8K"
  }
}
```

---

<a id="prompt-case-94"></a>
### 사례 94: [초광각 휴대폰 화면 편집](https://x.com/qisi_ai/status/1997925279948534056) (작성자 [@qisi_ai](https://x.com/qisi_ai))

*사진에 초광각 효과를 적용하고 휴대폰 화면을 다른 이미지로 바꾼다.*

<img alt="초광각 휴대폰 화면 편집" width="400" src="https://pbs.twimg.com/media/G7gEwj8bIAAcFM2?format=jpg&name=small" />

**프롬프트:**

```
{
  "edit_type": "extreme_wide_angle_phone_edit",
  "source": {
    "mode": "EDIT",
    "preserve_elements": ["Person", "Face", "Hairstyle", "Clothing", "Environment style"],
    "change_rules": {
      "camera_angle": "Ultra-wide or fisheye lens (equivalent to 12-18mm)",
      "perspective_effect": "Nearby objects are exaggerated, distant objects become smaller",
      "body_parts_close_to_camera": "Bring 1-3 body parts extremely close to the camera"
    },
    "phone_handling": {
      "allowed": true,
      "screen_replacement": {
        "target": "Only the smartphone screen portion displayed in the image",
        "source": "Second reference image",
        "fitting_rules": "Strictly match the screen shape, no stretching or compression"
      }
    },
    "global_restrictions": [
      "No new characters allowed",
      "No changes to age or gender expression of person",
      "No clothing changes",
      "No text, logos, or watermarks added to image",
      "No illustration or anime style"
    ]
  }
}
```

---

<a id="prompt-case-95"></a>
### 사례 95: [초사실적 애니메이션풍 인물 사진](https://x.com/SimplyAnnisa/status/1995131975351562274) (작성자 [@SimplyAnnisa](https://x.com/SimplyAnnisa))

*극적인 스포트라이트가 비치는 초사실적 애니메이션풍 인물 사진을 만든다.*

<img alt="초사실적 애니메이션풍 인물 사진" width="400" src="https://pbs.twimg.com/media/G7Ah9SIbIAAGlyu?format=jpg&name=900x900" />

**프롬프트:**

```
Generate a hyperrealistic realistic-anime portrait of a female character standing in a completely black background.
Lighting: use a **narrow beam spotlight** focused only on the center of the face. 
The edges of the light must be sharp and dramatic. 
All areas outside the spotlight should fall quickly into deep darkness 
(high falloff shadow), almost blending into the black background. 
Not soft lighting.
Hair: long dark hair with some strands falling over the face. The lower parts of the hair should fade into the shadows.
Pose: one hand raised gently to the lips in a shy, hesitant gesture. 
Eyes looking directly at the camera with a mysterious mood.
Clothing: black long-sleeve knit sweater; 
the sweater and body should mostly disappear into the darkness with minimal detail.
Overall tone: dark, moody, dramatic, mysterious. 
High-contrast only in the lit portion of the face. 
Everything outside the spotlight should be nearly invisible.
```

---

<a id="prompt-case-96"></a>
### 사례 96: [칠판 애니메이션 그림(다른 버전)](https://x.com/IamEmily2050/status/1994624635300974734) (작성자 [@IamEmily2050](https://x.com/IamEmily2050))

*‘나루토’를 주제로 한 칠판 그림을 다른 방식으로 기록한다.*

<img alt="칠판 애니메이션 그림(다른 버전)" width="400" src="https://pbs.twimg.com/media/G65Uh3ebkAEqbv5?format=jpg&name=medium" />

**프롬프트:**

```
A photorealistic photograph of a Japanese school classroom blackboard covered in an elaborate chalk drawing of Naruto Uzumaki in Sage Mode. The drawing uses white, orange, and blue chalk with visible hatching strokes and smudged blending. A wooden teacher's desk sits in the foreground with scattered chalk sticks and a felt eraser. Overhead fluorescent lighting mixed with window daylight, neutral 5000K color temperature. Shot on 35mm prime lens at f/5.6, ISO 400. Documentary realism style, texture-focused, ambient naturalism.
```

---

*영감을 준 사람: Emily.*

<a id="resources"></a>

## 📚 참고 자료

- [Google 프롬프트 가이드](https://blog.google/products/gemini/prompting-tips-nano-banana-pro/)
- [Nano Banana 프롬프트 작성법](https://www.fofr.ai/nano-banana-pro-guide)

<a id="contributing"></a>

## 🤝 기여 방법

프롬프트 원문과 출처 링크, 사용 가능한 예시 이미지를 포함해 풀 리퀘스트를 열어 주세요.

<a id="related-repositories"></a>

## 🔗 관련 저장소

- [EvoLink MCP](https://github.com/EvoLinkAI/evolink-mcp)

<a id="license"></a>

## 📄 라이선스

이 모음에는 다음 라이선스가 적용됩니다. [CC BY 4.0](LICENSE).

<a id="acknowledge"></a>

## 🙏 감사의 말

[@kane_120](https://x.com/kane_120), [@AmirMushich](https://x.com/AmirMushich), [@NanoBanana](https://x.com/NanoBanana), [@firatbilal](https://x.com/firatbilal), `@babymemexx`, [@ProperPrompter](https://x.com/ProperPrompter), [@ChillaiKalan__](https://x.com/ChillaiKalan__), [@iamrealsnow](https://x.com/iamrealsnow), `@Zainabfat2728`, [@auqibhabib](https://x.com/auqibhabib), [@michal_gren](https://x.com/michal_gren), [@rovvmut_](https://x.com/rovvmut_), [@saniaspeaks_](https://x.com/saniaspeaks_), [@hckinz](https://x.com/hckinz), [@ZaraIrahh](https://x.com/ZaraIrahh), [@daaaaanc](https://x.com/daaaaanc), [@old_pgmrs_will](https://x.com/old_pgmrs_will), [@NyaiiBubu](https://x.com/NyaiiBubu), [@Sheldon056](https://x.com/Sheldon056), [@sen41742553](https://x.com/sen41742553), `@ImperfectEngel`, [@MadalynSklar](https://x.com/MadalynSklar), [@IslaSterling](https://x.com/IslaSterling), [@azed_ai](https://x.com/azed_ai), [@Nona_xai](https://x.com/Nona_xai), [@SebJefferies](https://x.com/SebJefferies), [@NanoBanana_labs](https://x.com/NanoBanana_labs), [@kingofdairyque](https://x.com/kingofdairyque), [@PavolRusnak](https://x.com/PavolRusnak), [@Arminn_Ai](https://x.com/Arminn_Ai), [@rohanpaul_ai](https://x.com/rohanpaul_ai), `@brad_zhang2024`, [@creacas](https://x.com/creacas), [@dr_cintas](https://x.com/dr_cintas), [@venturetwins](https://x.com/venturetwins), [@Replicate](https://replicate.com/), [@nicdunz](https://x.com/nicdunz), [@michalmalewicz](https://x.com/michalmalewicz), [@DataExec](https://x.com/DataExec), [@emollick](https://x.com/emollick), [@dotey](https://x.com/dotey), [@munou_ac](https://x.com/munou_ac), [@TechieBySA](https://x.com/TechieBySA), [@Salmaaboukarr](https://x.com/Salmaaboukarr), [@CharaspowerAI](https://x.com/CharaspowerAI), [@egeberkina](https://x.com/egeberkina), [@xmiiru_](https://x.com/xmiiru_), [@bggg_ai](https://x.com/bggg_ai), [@fofrAI](https://x.com/fofrAI), [@SSSS_CRYPTOMAN](https://x.com/SSSS_CRYPTOMAN), `@ShreyaYadav___`, [@Samann_ai](https://x.com/Samann_ai), [@IamEmily2050](https://x.com/IamEmily2050), [@op7418](https://x.com/op7418), [@minchoi](https://x.com/minchoi), [@lexx_aura](https://x.com/lexx_aura), [@underwoodxie96](https://x.com/underwoodxie96), [@YaseenK7212](https://x.com/YaseenK7212), [@qisi_ai](https://x.com/qisi_ai), [@SimplyAnnisa](https://x.com/SimplyAnnisa), [WeChat 글](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ).

출처나 제작자 표기를 수정해야 한다면 원본 출처를 첨부해 이슈를 열어 주세요.

<a id="star-history"></a>

## ⭐ 스타 기록

[![스타 기록](https://api.star-history.com/svg?repos=EvoLinkAI/Awesome-Nano-Banana-3-prompt-library&type=Date)](https://www.star-history.com/#EvoLinkAI/Awesome-Nano-Banana-3-prompt-library&Date)
