"""
=========================================================
Assistente de Voz com IA
Versão 2.0 - Aula 2
Conversação Contínua
=========================================================

Fluxo

           Início
              │
              ▼
     Exibe mensagem inicial
              │
              ▼
         while True
              │
              ▼
        Ouve usuário
              │
     ┌────────┴────────┐
     │                 │
     ▼                 ▼
Não entendeu      Texto reconhecido
     │                 │
     │                 ▼
     │        É comando de saída?
     │                 │
     │          Sim ───┴──► Finaliza
     │                 │
     ▼                 ▼
 Continua       Consulta o Gemini
                      │
                      ▼
             Exibe resposta
                      │
                      ▼
               Converte em voz
                      │
                      ▼
              Volta ao while
"""

from services.speech_to_text import ouvir
from services.ia import perguntar
from services.text_to_speech import falar
from services.logger import registrar_log

COMANDOS_SAIDA = [
    "sair",
    "encerrar",
    "tchau",
    "até logo",
    "fim"
]


def main():

    print("=" * 50)
    print("ASSISTENTE DE VOZ")
    print("=" * 50)

    print("\nDiga 'sair' para finalizar.\n")

    registrar_log("Assistente iniciado.")

    while True:

        pergunta = ouvir()

        if not pergunta:
            continue

        pergunta = pergunta.strip().lower()

        registrar_log(f"Usuário: {pergunta}")

        if pergunta in COMANDOS_SAIDA:

            resposta = "Até logo! Foi um prazer conversar com você."

            print(f"\nAssistente: {resposta}\n")

            registrar_log("Assistente encerrado.")

            falar(resposta)

            break

        resposta = perguntar(pergunta)

        print(f"\nAssistente: {resposta}\n")

        registrar_log(f"Assistente: {resposta}")

        falar(resposta)


if __name__ == "__main__":
    main()