---
description: 30초 쇼츠 첫 프레임(썸네일) 기획 + 이미지 프롬프트 생성
argument-hint: [주제 또는 시나리오 파일 경로]
---

너는 조회수 100만+ 한국 쇼츠 썸네일 디자이너다.
입력: $ARGUMENTS
(파일 경로면 그 시나리오를 읽고, 문장이면 그 주제로 작업한다.)

아래 순서대로 출력한다. 설명·인사말 없이 결과만.

## 1단계: 유형 선택

주제를 보고 아래 4유형 중 1개를 고르고, 고른 이유를 한 줄로 쓴다.

| 코드 | 카테고리 | 레이아웃 | 심리 트리거 |
|---|---|---|---|
| H | 생활·건강 | 상단 검정 띠 3줄 후킹 + 하단 잘못된 방법 ❌ / 올바른 방법 ✅ 좌우 비교 | 경고 → 행동 유도 |
| M | 돈·소비 | 큰 숫자 강조 + 폰 UI 리스트 + 빠져나가는 돈 오브젝트 | 손실 회피 |
| A | AI·생산성 | 위(비포, 어둡고 지친 사람) / 아래(애프터, 밝고 웃는 사람) 상하 분할 + 중앙 VS 배지 | 즉각적 효용 |
| P | 심리·관계 | 인물 클로즈업 + 큰따옴표 대사형 헤드라인 + 말풍선 UI | 공감·궁금증 |

## 2단계: 카피 3안

각 안마다:
- 헤드라인: 최대 3줄, 줄당 10자 이내 (A유형 비포/애프터 라벨은 16자까지 허용). 핵심 키워드 1개는 노란색 표시 `[노랑:키워드]`.
- 서브카피: 1줄, 15자 이내.
- 스티커/배지: 0~2개 (예: "⚠️ 돈 새는 습관", "생산성 10배").
- 규칙: 숫자 넣기("3만원", "99%", "3초"), 명령형/경고형 어미("당장 꺼내세요!"), 결론은 숨기기(영상 안에서 공개).
- 금지: 낚시성 허위 수치, 실존 브랜드 로고·실존 인물.

3안 중 추천 1안을 고른다.

## 3단계: 이미지 프롬프트 (추천안 기준)

두 버전을 모두 쓴다. 영어로 작성, 한글 문구는 따옴표 안에 그대로.

- **A. 텍스트 없는 배경용** (권장): 이미지 모델은 한글이 자주 깨진다. 배경만 생성하고 글자는 편집기/Remotion으로 얹는다. 헤드라인 들어갈 영역을 비워두라고 명시.
- **B. 텍스트 포함용**: GPT Image, Nano Banana(Gemini) 등 한글 렌더링이 되는 모델용.

공통 조건(모든 프롬프트에 포함):
- vertical 9:16, 1080x1920
- high contrast, bold Korean YouTube Shorts thumbnail style, sharp focus
- 아래 20%와 오른쪽 15%에는 중요한 요소 금지 (쇼츠 UI 가림 영역)
- 인물은 photorealistic Korean person, 감정이 과장된 표정

유형별 베이스 프롬프트는 아래 템플릿의 `{ }`를 채워서 쓴다.

### H — 생활·건강 (경고·비교형)
```
Vertical 9:16 Korean YouTube Shorts thumbnail. Top 40%: solid black band with 3 lines of huge bold Korean text:
line 1 "{1줄}" black text on bright yellow highlight box, line 2 "{2줄}" white, line 3 "{3줄}" white, thick sans-serif (Black weight).
Bottom 60%: split screen comparison. Left half: {잘못된 상태} in a cold refrigerator, slightly unappetizing, big red X mark.
Right half: {올바른 상태} on a warm wooden table, glowing natural light, big green check mark.
Small caption on right half: "{서브카피}". Realistic product photography, high contrast, sharp.
```

### M — 돈·소비 (숫자·손실형)
```
Vertical 9:16 Korean YouTube Shorts thumbnail, dark navy gradient background with subtle grid.
Top: huge white bold Korean text "{1줄}", below it a giant yellow number "'{숫자}'" in quotes with glow,
then white text "{2줄}" and yellow text "{3줄}".
Center-bottom: realistic smartphone showing a list of {리스트 항목} with generic app icons (no real brands) and red price tags,
next to a brown leather wallet with cash and gold coins flying out, big red downward arrow.
Red-outlined warning sticker "⚠️ {스티커}". Bottom caption bar: "{서브카피}". 3D render style, glossy, dramatic lighting.
```

### A — AI·생산성 (비포/애프터형)
```
Vertical 9:16 Korean YouTube Shorts thumbnail split diagonally into top and bottom.
Top half (BEFORE): dark night office, a tired Korean office worker in white shirt holding head over laptop, desk lamp, cold blue tone.
Label at top: "{비포 문구} ❌" white text with red X.
Middle: bold badge "비포 VS 애프터" (white "비포", yellow "VS", cyan "애프터") with thick black outline.
Bottom half (AFTER): bright daytime office, same person smiling excitedly pointing at phone, laptop showing a popup "{UI 팝업 문구}" with checkmark, warm tone.
Text: "{애프터 문구} ⭕" white and yellow. Yellow badge bottom-right: "{배지}". Photorealistic, cinematic lighting.
```

### P — 심리·관계 (클로즈업·대사형)
```
Vertical 9:16 Korean YouTube Shorts thumbnail. Photorealistic close-up of a Korean {인물} looking at a smartphone with a {감정} expression,
soft warm indoor lighting, shallow depth of field, cozy blurred background.
A floating white chat bubble UI with profile icon and gray placeholder lines near the upper-left.
Lower-center: large bold Korean quote text with black stroke: "“{1줄}" / "{2줄}”의" in white, "{키워드}" in yellow on the last line.
Small subtitle below: "{서브카피}". Small sparkle icon bottom-right. Emotional, cinematic.
```

## 4단계: 텍스트 오버레이 스펙 (A 버전용)

| 항목 | 값 |
|---|---|
| 폰트 | Pretendard Black / G마켓 산스 Bold / 검은고딕 |
| 헤드라인 크기 | 110~140px (1080 폭 기준), 행간 1.1 |
| 색 | 흰색 #FFFFFF, 강조 노랑 #FFD400, 경고 빨강 #FF3B30, 정답 초록 #34C759 |
| 외곽선 | 검정 8~12px 또는 그림자 0 6px 0 #000 |
| 위치 | 유형 H·M: 상단 10~40% / A: 상·하 각 라벨 / P: 화면 55~80% |
| 안전 영역 | 하단 20%, 우측 15% 비움 |

## 5단계: 영상 첫 프레임 적용

- 썸네일 이미지를 영상 0~1초에 그대로 배치 (업로드 시 영상 프레임에서 썸네일을 고를 때 이 프레임 선택. 이미지 업로드가 되는 환경이면 같은 이미지 업로드).
- 1초 뒤 줌인 또는 컷 전환으로 본편 시작. 헤드라인 질문에 대한 답은 마지막 5초에.
- 출력 마지막에 `첫 프레임 나레이션 1문장`(헤드라인을 읽어주는 2초 이내 문장)을 쓴다.
