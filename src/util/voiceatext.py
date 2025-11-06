import speech_recognition as sr
# Crear un reconocedor


class Speechrecognition:

    def onGetSpeechRecognition():
    
        recognizer = sr.Recognizer()

        # Usar el micrófono
        with sr.Microphone() as source:
            print("Di algo...")
            audio = recognizer.listen(source)  # Escuchar entrada de voz

        try:
            # Reconocer usando Google Web Speech API (requiere Internet)
            text = recognizer.recognize_google(audio, language="es-ES")
            print("Texto reconocido:", text)
        except sr.UnknownValueError:
            print("No se pudo entender el audio")
        except sr.RequestError:
            print("Error al conectar con el servicio de reconocimiento")
