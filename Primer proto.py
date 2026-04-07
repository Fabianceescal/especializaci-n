#Ingreso de datos
nombre = input ("¿Cómo te llamas? ")
edad = int (input("¿Cuántos años tines? "))
#Revisar
if edad >= 18:
    print(f"Hola {nombre}, eres mayor de edad")
else:
    print(f"Hola {nombre}, eres menor de edad")