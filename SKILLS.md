# 추천 스킬·도구 (클로드 코드에서 영상 제작용)

## 필수
- **FFmpeg** — 영상 합성·자막 입히기·음성 합치기의 핵심. https://ffmpeg.org/download.html
- **Pillow (Python)** — 썸네일·장면 이미지 생성. `pip install Pillow`
- **edge-tts (Python)** — 무료 TTS 음성 생성. `pip install edge-tts`
  - 정보형 여성: `ko-KR-SunHiNeural`, 이야기형 남성: `ko-KR-InJoonNeural`
  - 주의: 상업 이용 권리가 명확하지 않음. 수익화 시 타입캐스트 등 상업 라이선스 TTS로 교체 권장

## 추천
- **Remotion** — React로 프로그래밍 방식 영상 제작, 자막 애니메이션에 강함. https://www.remotion.dev
- **Whisper (OpenAI)** — 음성에서 자막 타이밍 자동 추출. `pip install openai-whisper`
- **MoviePy** — Python 영상 편집. `pip install moviepy`

## 클로드 코드 설정
- 프로젝트 폴더에 `CLAUDE.md`를 만들어 규칙을 적어두면 매번 설명할 필요가 없습니다.
  - 화면 1080x1920, 자막 규격은 subtitle-spec.md 준수
  - 정보형 여성 목소리 / 이야기형 남성 목소리
  - 영상 길이 28~32초, 마지막 장면에 채널명 표시
