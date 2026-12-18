import requests

URL_OLLAMA = "http://localhost:11434/api/generate"
MODELO_IA = "llama3.2"

print("=== Asistente con IA ===")
print("Escribe 'salir' para terminar.")

while True:
    pregunta = input("\nTu pregunta: ")

    if pregunta.lower() == "salir":
        print("¡Hasta luego!")
        break

    if pregunta.strip() == "":
        continue

    print("Consultando a la IA, espera un momento...")

    try:
        respuesta = requests.post(URL_OLLAMA,
                                  json={"model": MODELO_IA, "prompt": pregunta, "stream": False},
                                  timeout=180)
        datos_respuesta = respuesta.json()

        if "error" in datos_respuesta:
            print("La IA respondió con un error:", datos_respuesta["error"])
            print("Prueba en la terminal: ollama pull", MODELO_IA)
        else:
            print("\nIA:", datos_respuesta["response"])

    except requests.exceptions.ConnectionError:
        print("No se pudo conectar con la IA. ¿Está abierto Ollama?")
    except requests.exceptions.Timeout:
        print("La IA tardó demasiado en responder. Intenta de nuevo.")