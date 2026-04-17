#Ejercicio 1
edad = int(input("¿Cuál es su edad?: "))
if edad > 18:
    print ("Es mayor de edad.")
else :
    print ("No es mayor de edad.")

#Ejercicio 2
nota = int(input("indique su nota: "))
if nota >= 6:
    print("Aprobado")
else :
    print("Desaprobado")

#Ejercicio 3 
número = int(input("Ingrese un número par: "))
if número % 2 == 0 :
    print("Ha ingresado un número par.")
else :
    print ("Por favor, Ingrese un número par.")

#Ejercicio 4
edad = int(input("¿Cuál es su edad?: "))
if edad < 12 :
    print ("Niño/a")
elif edad >= 12 and edad < 18 :
    print ("Adolescente")
elif edad >= 18 and edad < 30:
    print ("Adulto/a joven")
else:
    print ("Adulto")

#Ejercicio 5
contraseña = (input("Ingrese una contraseña de entre 8 a 14 caracteres: "))
if len(contraseña) >= 8 and len(contraseña) <= 14 :
    print("Ha ingresado una contraseña correcta.")
else :
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres.")

#Ejercicio 6
consumo = float(input("Indique el consumo mensual de energía eléctrica en kilovatios (kWh): "))
if consumo < 150 :
    print("Consumo bajo")
elif consumo >= 150 and consumo <= 300 :
    print("Consumo medio")
elif consumo > 300 and consumo <= 500 :
    print ("Consumo alto")
else :
    print ("Consumo alto \nConsidere medidas de ahorro energético")

#Ejercicio 7
texto = input("Ingrese un texto: ")
if texto[-1] == "a" or texto[-1] == "e" or texto[-1] == "i" or texto[-1] == "o" or texto[-1] == "u":
    print(f"{texto}!")
else :
    print(f"{texto}")

#Ejercicio 8 
opción = int(input("Indique que opción prefiere:\nPresione 1 para poner su nombre en mayusculas\nPresione 2 para poner su nombre en minusculas\nPresione 3 para poner su nombre con la primer letra en mayusculas\n"))
nombre = (input("Ingrese su nombre: "))
if opción == 1 :
    nombre = nombre.upper()
elif opción == 2 :
    nombre = nombre.lower()
elif opción == 3 :
    nombre = nombre.title()
else: pass
print(nombre)

#Ejercicio 9
magnitud = float(input("Ingrese la magnitud del terremoto en escala de Richter: "))
if magnitud < 3 :
    print("Muy leve (imperceptible)")
elif magnitud >= 3 and magnitud < 4 :
    print("Leve (ligeramente perceptible)")
elif magnitud >= 4 and magnitud < 5 :
    print("Moderado (sentido por personas, pero no causa daños)")
elif magnitud >= 5 and magnitud < 6 :
    print("Fuerte (puede causar daños en estructuras débiles)")
elif magnitud >= 6 and magnitud < 7 :
    print("Muy fuerte (puede causar daños significativos)")
else :
    print("Extremo (puede causar graves daños a gran escala)")

#Ejercicio 10
hemisferio = input("¿En qué hemisferio se encuentra? (¿Norte o sur?): ").lower()
mes = input("¿En qué mes del año se encuentra?: ").lower()
día = int(input("¿Qué día del mes es hoy?: "))
if hemisferio == "norte" :
    if mes == "enero" or mes == "febrero" or (mes == "diciembre" and día >= 21) or (mes == "marzo" and día < 21) :
        print("Es invierno")
    elif mes == "mayo" or mes == "abril" or (mes == "marzo" and día >= 21) or (mes == "junio" and día < 21) :
        print("Es primavera")
    elif mes == "julio" or mes == "agosto" or (mes == "junio" and día >= 21) or (mes == "septiembre" and día < 21) :
        print("Es verano")
    elif mes == "octubre" or mes == "noviembre" or (mes == "septiembre" and día >= 21) or (mes == "diciembre" and día < 21) :
        print("Es otoño")
    else :
        print("Los datos son incorrectos")
elif hemisferio == "sur" :
    if mes == "enero" or mes == "febrero" or (mes == "diciembre" and día >= 21) or (mes == "marzo" and día < 21) :
        print("Es verano")
    elif mes == "mayo" or mes == "abril" or (mes == "marzo" and día >= 21) or (mes == "junio" and día < 21) :
        print("Es otoño")
    elif mes == "julio" or mes == "agosto" or (mes == "junio" and día >= 21) or (mes == "septiembre" and día < 21) :
        print("Es invierno")
    elif mes == "octubre" or mes == "noviembre" or (mes == "septiembre" and día >= 21) or (mes == "diciembre" and día < 21) :
        print("Es primavera")
    else :
        print("Los datos son incorrectos")
else :
    print ("Error: El hemisferio declarado no existe")