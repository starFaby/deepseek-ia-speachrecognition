import pyttsx3


def onGetVoice(texto):

    # Inicializar el motor
    engine = pyttsx3.init()

    # Configurar propiedades (opcional)
    engine.setProperty('rate', 150)  # Velocidad de habla
    engine.setProperty('volume', 0.9)  # Volumen (0.0 a 1.0)

    # Convertir texto a voz
    engine.say(texto)

    # Esperar a que termine de hablar
    engine.runAndWait()
