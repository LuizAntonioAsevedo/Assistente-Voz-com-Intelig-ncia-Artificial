"""
===========================================
CONFIGURAÇÕES DO PROJETO
===========================================

Fluxo

.env
   │
   ▼
dotenv
   │
   ▼
config.py
   │
   ▼
Todo o projeto
"""

import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gemini-2.5-flash"
)

LANGUAGE = os.getenv(
    "LANGUAGE",
    "pt-BR"
)

VOICE = os.getenv(
    "VOICE",
    "pt-BR-FranciscaNeural"
)