"""
Fluxo

Pergunta
   │
   ▼
Gemini API
   │
   ▼
Resposta
"""

import google.generativeai as genai

from config import (
    GEMINI_API_KEY,
    MODEL_NAME
)

genai.configure(api_key=GEMINI_API_KEY)

modelo = genai.GenerativeModel(MODEL_NAME)


def perguntar(texto):

    resposta = modelo.generate_content(texto)

    return resposta.text