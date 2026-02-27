# Biblioteca usada:
# pyttsx3 -> converte texto em fala (Text To Speech)
import pyttsx3

def falar_texto(texto):
    # Inicializo o motor de voz
    engine = pyttsx3.init()

    # Aqui eu mando o texto para ser falado
    engine.say(texto)

    # Executa a fala
    engine.runAndWait()