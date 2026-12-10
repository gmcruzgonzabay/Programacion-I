#Crear clases dentro de Python

class Persona:
    def __init__(self,nombre, edad,correo,cedula,direccion):
        self.nombre=nombre
        self.edad=edad
        self.correo=correo
        self.cedula=cedula
        self.direccion=direccion
    def mostrar_datos(self):
        print(f"Nombre:{self.nombre}") 
        print(f"Edad:{self.edad}") 
        print(f"Correo:{self.correo}")   
        print(f"Cedula:{self.cedula}") 
        print(f"Direccion:{self.direccion}") 
    def actualizar_direccion(self,nueva_direcion):
        self.direccion=nueva_direcion
    def validar_cedula(self):
        if len(self.cedula) ==10 and self.cedula.isdigit():
            print("Formato Correcto")
        else:
            print("Formato Incorrecto")    
        

# persona1= Persona("Carlos",20,"admin@admin.com","092222222","Guayaquil")
# persona1.validar_cedula()
# persona1.mostrar_datos()
# persona1.actualizar_direccion("Daule")
# print("************")
# persona1.mostrar_datos()

#Correo, cedula, direccion

#Ingreso por teclado
nombre=input("Ingrese Nombre:")
edad=input("Ingrese Edad:")
correo=input("Ingrese correo:")
cedula=input("Ingrese Cedula:")
direccion=input("Ingrese Direccion:")

persona1=Persona(nombre,edad,correo,cedula,direccion)
persona1.mostrar_datos()
