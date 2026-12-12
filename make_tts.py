"""시나리오 대본으로 TTS 음성을 만드는 스크립트.
사용법: pip install edge-tts 후 python make_tts.py
정보형 여성(ko-KR-SunHiNeural), 이야기형 남성(ko-KR-InJoonNeural)
주의: edge-tts 음성의 상업 이용 권리는 명확하지 않습니다. 수익화 시 상업 라이선스 TTS로 교체하세요.
"""
import asyncio, edge_tts, os

SCRIPTS = {
    "2026-12-13-info-tts.mp3": ("ko-KR-SunHiNeural",
        "바나나는 왜 구부러져 있을까요? 바나나는 아래로 자라다가, 햇빛을 향해 위로 휘어져요. "
        "이걸 음의 굴지성이라고 해요. 중력을 거슬러 빛을 찾는 거죠. "
        "그래서 바나나는 오늘도 하늘을 향해 자라고 있어요."),
    "2026-12-13-story-tts.mp3": ("ko-KR-InJoonNeural",
        "새벽 3시, 비가 쏟아지던 편의점 앞. 우산 없는 할머니가 처마 밑에서 망설이고 있었어요. "
        "알바생은 자기 우산을 건넸죠. 저는 아침에 퇴근해요. "
        "다음 날, 카운터에 우산과 쪽지가 놓여 있었습니다. 고마웠어요, 학생."),
}

async def main():
    os.makedirs("daily/audio", exist_ok=True)
    for name, (voice, text) in SCRIPTS.items():
        await edge_tts.Communicate(text, voice).save(f"daily/audio/{name}")
        print("saved", name)

asyncio.run(main())
