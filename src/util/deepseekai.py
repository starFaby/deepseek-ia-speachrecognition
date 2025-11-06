from openai import OpenAI
from src.util.voice import onGetVoice

class Deepseekai:
    
    def onGetDeepSeekAi(buscar):
        try:
            client = OpenAI(api_key="", base_url="https://openrouter.ai/api/v1")

            chat = client.chat.completions.create(
                model="deepseek/deepseek-r1:free",
                messages=[
                    {
                    "role": "user",
                    "content":buscar
                    }
                ]
            )

            textoEdit = chat.choices[0].message.content
            cadena = textoEdit
            caracter_a_eliminar = "#"

            texto = cadena.replace(caracter_a_eliminar, "")
            print(texto)

            onGetVoice(texto)

        except:
            print("Existio un error al obtener la informacion desde deep")