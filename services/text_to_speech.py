"""
=========================================================
TEXT TO SPEECH
Versão 2.1
=========================================================

Fluxo da aplicação

Texto
   │
   ▼
Limpeza do Markdown
   │
   ▼
Edge-TTS
   │
   ▼
Arquivo MP3 temporário
   │
   ▼
PyGame reproduz o áudio
   │
   ▼
Exclui o arquivo temporário
"""

import asyncio
import edge_tts
import pygame
import tempfile
import os
import time
import re

from config import VOICE


# =========================================================
# Remove marcações Markdown antes da leitura
# =========================================================

def limpar_texto(texto):
    """
    Remove marcações Markdown para deixar a fala natural.
    """

    # Remove títulos (#)
    texto = re.sub(r"^#+\s*", "", texto, flags=re.MULTILINE)

    # Remove negrito (**texto**)
    texto = re.sub(r"\*\*(.*?)\*\*", r"\1", texto)

    # Remove itálico (*texto*)
    texto = re.sub(r"\*(.*?)\*", r"\1", texto)

    # Remove listas iniciadas por *
    texto = re.sub(r"^\s*\*\s+", "", texto, flags=re.MULTILINE)

    # Remove listas iniciadas por -
    texto = re.sub(r"^\s*-\s+", "", texto, flags=re.MULTILINE)

    # Remove excesso de linhas vazias
    texto = re.sub(r"\n{2,}", "\n", texto)

    return texto.strip()


# =========================================================
# Gera o áudio utilizando Edge-TTS
# =========================================================

async def gerar_audio(texto, arquivo):

    communicate = edge_tts.Communicate(
        texto=texto,
        voice=VOICE
    )

    await communicate.save(arquivo)


# =========================================================
# Reproduz o áudio
# =========================================================

def falar(texto):

    texto = limpar_texto(texto)

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    ) as temp:

        arquivo = temp.name

    try:

        asyncio.run(gerar_audio(texto, arquivo))

        pygame.mixer.init()

        pygame.mixer.music.load(arquivo)

        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        pygame.mixer.quit()

    finally:

        try:
            os.remove(arquivo)
        except Exception:
            pass