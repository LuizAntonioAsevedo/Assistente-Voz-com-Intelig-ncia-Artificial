# 🎙️ Assistente de Voz com Inteligência Artificial

Projeto desenvolvido em **Python** para demonstrar a construção de um Assistente de Voz utilizando **Inteligência Artificial Generativa (Google Gemini)**, reconhecimento de voz e síntese de fala.

O objetivo é ensinar, de forma prática e modular, como integrar diferentes tecnologias de IA em um único projeto, seguindo boas práticas de organização de código e arquitetura de software.

---

# 📋 Índice

- Sobre o Projeto
- Funcionalidades
- Tecnologias Utilizadas
- Estrutura do Projeto
- Pré-requisitos
- Instalação
- Configuração
- Executando o Projeto
- Fluxo da Aplicação
- Ferramentas Utilizadas
- Aplicabilidade
- Melhorias Futuras
- Autor

---

# 📖 Sobre o Projeto

Este projeto simula um assistente virtual capaz de:

- Capturar a voz do usuário.
- Converter voz em texto.
- Enviar a pergunta para o modelo Gemini.
- Receber a resposta da IA.
- Converter a resposta em áudio.
- Reproduzir a resposta para o usuário.

O projeto foi desenvolvido com arquitetura modular para facilitar o aprendizado e permitir sua evolução durante as próximas aulas.

---

# 🚀 Funcionalidades

- 🎤 Captura de áudio pelo microfone
- 📝 Conversão de voz em texto
- 🤖 Comunicação com a API Google Gemini
- 🔊 Conversão de texto em voz (Text-to-Speech)
- 📁 Registro de logs da aplicação
- ⚙️ Configuração através de variáveis de ambiente (.env)

---

# 🛠 Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| Python 3.x | Linguagem principal |
| Google Gemini API | Inteligência Artificial Generativa |
| SpeechRecognition | Reconhecimento de voz |
| Edge-TTS | Conversão de texto em voz |
| PyGame | Reprodução do áudio |
| python-dotenv | Leitura das variáveis de ambiente |
| Logging | Registro de logs |
| Git | Controle de versão |
| GitHub | Hospedagem do projeto |
| Visual Studio Code | Ambiente de desenvolvimento |

---

# 📁 Estrutura do Projeto

```text
assistente_voz/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
│
├── services/
│   ├── __init__.py
│   ├── speech_to_text.py
│   ├── ia.py
│   ├── text_to_speech.py
│   └── logger.py
│
├── assets/
│   └── resposta.mp3
│
├── logs/
│   └── app.log
│
└── venv/
```

---

# 💻 Pré-requisitos

Antes de executar o projeto é necessário possuir instalado:

- Python 3.10 ou superior
- Git
- Visual Studio Code (recomendado)
- Microfone conectado ao computador
- Conexão com a Internet

---

# 📦 Instalação

## 1 - Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/assistente_voz.git
```

## 2 - Entre na pasta

```bash
cd assistente_voz
```

## 3 - Crie o ambiente virtual

Windows

```bash
python -m venv venv
```

## 4 - Ative o ambiente

PowerShell

```powershell
venv\Scripts\Activate.ps1
```

CMD

```cmd
venv\Scripts\activate
```

## 5 - Instale as dependências

```bash
pip install -r requirements.txt
```

---

# ⚙️ Configuração

Crie um arquivo chamado:

```text
.env
```

Adicione as seguintes variáveis:

```env
GEMINI_API_KEY=SUA_CHAVE_API
MODEL_NAME=gemini-2.5-flash
LANGUAGE=pt-BR
VOICE=pt-BR-FranciscaNeural
```

A chave da API pode ser obtida gratuitamente no Google AI Studio.

---

# ▶️ Executando o Projeto

Execute o comando:

```bash
python app.py
```

Ao iniciar será exibida a mensagem:

```text
====================================
ASSISTENTE DE VOZ
====================================

Estou ouvindo...
```

Faça uma pergunta ao assistente.

Exemplo:

> "O que é Inteligência Artificial?"

A resposta será exibida na tela e reproduzida em áudio.

---

# 🔄 Fluxo da Aplicação

```text
Usuário
   │
   ▼
Microfone
   │
   ▼
SpeechRecognition
   │
   ▼
Texto
   │
   ▼
Gemini API
   │
   ▼
Resposta
   │
   ▼
Edge-TTS
   │
   ▼
Áudio
   │
   ▼
Usuário
```

---

# 🔧 Ferramentas Utilizadas

- Visual Studio Code
- Git
- GitHub
- Google AI Studio
- Python Virtual Environment (venv)
- PowerShell
- Prompt de Comando (CMD)

---

# 🌎 Aplicabilidade

Este projeto pode servir como base para diversas aplicações de Inteligência Artificial, como:

- Assistentes virtuais
- Chatbots por voz
- Atendimento automatizado
- Sistemas de acessibilidade
- Automação residencial
- Educação
- Atendimento ao cliente
- Sistemas corporativos
- Integração com IoT
- Agentes Inteligentes

---

# 📚 Conteúdos Aprendidos

Durante o desenvolvimento do projeto são explorados os seguintes conceitos:

- Organização de projetos Python
- Modularização de código
- Programação orientada a funções
- Consumo de APIs REST
- Variáveis de ambiente
- Tratamento de exceções
- Registro de logs
- Inteligência Artificial Generativa
- Reconhecimento de voz
- Conversão de texto em áudio
- Arquitetura de Software

---

# 🚀 Melhorias Futuras

- Tradução automática
- Memória da conversa
- Interface gráfica com Tkinter
- Interface Web com Streamlit
- Banco de dados SQLite
- Histórico de conversas
- Comandos personalizados
- Ativação por palavra-chave ("Olá Assistente")
- Integração com WhatsApp
- Integração com Telegram
- Integração com OpenAI
- Integração com Ollama
- Funcionamento offline utilizando Whisper

---

# 👨‍💻 Autor

**Luiz Antônio Azevedo**

Projeto desenvolvido para fins de estudo e aprendizado em Inteligência Artificial utilizando Python e Google Gemini.

---

# 📄 Licença

Este projeto possui finalidade exclusivamente educacional.

Sinta-se à vontade para estudar, modificar e evoluir este código.