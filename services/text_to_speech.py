"""
Fluxo

Texto
   │
   ▼
Edge-TTS
   │
   ▼
Áudio
   │
   ▼
Caixa de Som
"""

import asyncio
import edge_tts
import pygame

from config import VOICE


async def gerar_audio(texto):

    communicate = edge_tts.Communicate(
        texto,
        VOICE
    )

    await communicate.save("assets/resposta.mp3")


def falar(texto):

    asyncio.run(gerar_audio(texto))

    pygame.init()

    pygame.mixer.init()

    pygame.mixer.music.load("assets/resposta.mp3")

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():

        continue