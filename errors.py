# Ejercicio 1: Convertir un texto en numero sin que el programa se caiga o finalice

# texto_ingresado=input("Escribe tu numero favorito:")

# try:
#     numero_favorito= int(texto_ingresado)
#     print("Tu numero Favorito multiplicado por 2 es :" ,numero_favorito*2)
# except ValueError:
#     print("Esto no es un numero entero. Ejemplo Valido 7")


#Ejercicio 2: Repartir cuenta entre amigos
# try:
#     total_cuenta=float(input("Total de cuenta en dolares:"))
#     numero_amigos=int(input("Entre cuantas personas se divide la cuenta?"))
#     pago_por_persona=total_cuenta/numero_amigos
#     print("Cada persona paga:",round(pago_por_persona,2), "dolares")
# except ValueError:
#     print("Error escribe solo numeros(usa punto para decimales)")
# except ZeroDivisionError:
#     print("Error: no se puede dividir la cuenta entre 0 personas")

pa


#Pedir la edad hasta que sea válida
while True:
    try:
        edad_usuario = int(input("¿Cuántos años tienes? "))

        if edad_usuario < 0 or edad_usuario > 120:
            print("Esa edad no es real. Escribe un valor entre 0 y 120")
        else:
            break  # El dato es correcto, salgo del ciclo

    except ValueError:
        print("Escribe solo números enteros. Intenta otra vez")

print("Gracias, registraste", edad_usuario, "años")

#comentario de prueba
#comentario de prueba2
# comentario 3 MAAR


