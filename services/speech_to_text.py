import speech_recognition as sr

def ouvir():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Ajustando ao ruído ambiente...")
        recognizer.adjust_for_ambient_noise(source, duration=2)

        print("Pode falar...")
        audio = recognizer.listen(source)

    try:
        texto = recognizer.recognize_google(
            audio,
            language="pt-BR"
        )

        print("Você disse:", texto)

        return texto

    except sr.UnknownValueError:
        print("Não consegui entender o que foi dito.")

    except sr.RequestError as e:
        print("Erro ao acessar o serviço:", e)

    except Exception as e:
        print("Erro:", e)

    return None
