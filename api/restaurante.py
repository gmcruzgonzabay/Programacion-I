#Consulta a un API 
import requests

#llamo o almaceno la URL del endpoint o servicio a consultar
url= "https://www.themealdb.com/api/json/v1/1/random.php"

try:
    #Hacer el pedido GET al endpoint
    respuesta= requests.get(url,timeout=10) #Tiempo de espera de la respuesta

    #Mostrar el codigo de estado si es 200 significa que todo esta Ok
    print("Codigo de estado:",respuesta.status_code)

    #Si el servidor respondio con error aqui podemos lanzar una excepcion
    respuesta.raise_for_status()

    #Convertir el texto JSON de la respuesta a un diccionario en Python
    datos= respuesta.json()

    #tomar el primer plato consultado
    plato=datos["meals"][0]
    
    #MOstramos los datos principales del plato
    print("*********Plato del Dia***********")
    print("Plato:",plato["strMeal"])
    print("Categoria:",plato["strCategory"])
    print("Pais:",plato["strArea"])

except requests.exceptions.Timeout:
    print("La API tarda demasiado en responder")
except requests.exceptions.ConnectionError:
    print("No hay conexion a internet, revisa tu internet")
except requests.exceptions.HTTPError as error:
    print("EL api respondio con error",error)
