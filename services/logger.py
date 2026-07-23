"""
=========================================================
LOGGER
Versão 2.0
=========================================================

Fluxo

Aplicação
     │
     ▼
registrar_log()
     │
     ▼
logging
     │
     ▼
logs/app.log
"""

import logging
from pathlib import Path

# Cria a pasta de logs caso não exista
Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger("Assistente")


def registrar_log(mensagem: str):
    """
    Registra mensagens no arquivo de log.
    """
    logger.info(mensagem)