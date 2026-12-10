#Funciones
#Llamar a una funcion

# def mostrar_menu():
#     print("1- Registrar usuarios")
#     print("2- Consultar usuarios")
#     print("3-Eliminar usuario")
#     print("4- Salir")

# mostrar_menu()

# def ingresar_numero():
#     try:
#         numero=int(input("Ingrese numero:"))
#         print("Numero ingresado:",numero)
#     except ValueError:
#         print("Error: Debe ingresar un numero entero")
    
# ingresar_numero()

#Calcular el promedio(funciones con parametros, argumentos)

# def calcular_promedio(nota1,  nota2,  nota3 ):
#     try:
#         nota1=float(nota1)
#         nota2=float(nota2)
#         nota3=float(nota3)
#         promedio= (nota1+nota2+nota3) /3
#         print(f"Promedio: {promedio:.2f}")
#         if promedio >=7:
#             print("Aprobado")
#         else:
#             print("Reprobado")
#     except ValueError:
#         print("Error, las notas deben ser numeros")

# calcular_promedio(8,9,7)
# calcular_promedio(6,"Hola",10)


#VERIFICAR LOS PUERTOS



# def verificar_puertos(puertos):
#     try:
#         for puerto in puertos:
            
#             puerto=int(puerto) # == sirve para comparar,  = asignacion
#             if puerto == 22:
#                 print(puerto,"->SSH")
#             elif puerto ==80:
#                 print(puerto,"->HTTP")
#             elif puerto ==443:
#                 print(puerto,"->HTTPS")
#             elif puerto<0 or puerto >65535:
#                 print(puerto,"->Puerto Privado")
#             else:
#                 print(puerto,"->Otro puerto")
#     except ValueError:
#         print("Error: Puerto debe ser numerico")

# verificar_puertos([22,80,443,8080,9000])

# verificar_puertos([22,80,"Hola",8080,9000])

#Uso del return

# def calcular_total(precio,cantidad):
#     try:
#         precio=float(precio)
#         cantidad=int(cantidad)
#         subtotal=precio*cantidad
#         iva=subtotal*0.15
#         total=subtotal+iva
#         return total
#     except ValueError:
#         return None

# resultado=calcular_total(100,2)

# if resultado is not None:
#     print("Total a pagar:",resultado)
# else:
#     print("Error al calcular el total")


#Retornar multiples valores

def operaciones(numero1,numero2):
    suma=numero1+numero2
    resta=numero1-numero2
    multiplicacion=numero1*numero2

    return suma,resta,multiplicacion

suma,resta,multiplicacion= operaciones(10,5)
print(suma)
print(resta)
print(multiplicacion)