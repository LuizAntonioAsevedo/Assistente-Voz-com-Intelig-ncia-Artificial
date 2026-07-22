"""
======================================
ASSISTENTE DE VOZ
======================================

Fluxo Geral

Usuário fala
      │
      ▼
Speech To Text
      │
      ▼
Gemini
      │
      ▼
Texto
      │
      ▼
Edge TTS
      │
      ▼
Áudio
"""

from services.speech_to_text import ouvir
from services.ia import perguntar
from services.text_to_speech import falar
from services.logger import logger


def main():

    print("=" * 50)
    print("ASSISTENTE DE VOZ")
    print("=" * 50)

    pergunta = ouvir()

    if pergunta is None:

        print("Não consegui entender.")

        return

    print(f"Você disse: {pergunta}")

    logger.info(f"Pergunta: {pergunta}")

    resposta = perguntar(pergunta)

    logger.info(f"Resposta: {resposta}")

    print()

    print(resposta)

    falar(resposta)


if __name__ == "__main__":
    main()