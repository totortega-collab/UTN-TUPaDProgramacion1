import math

# Ejercicio 1
print("Hola mundo!")
      

# Ejercicio 2
nombre = input("Escribe tu nombre: ")
print(f"Hola {nombre}!")


# Ejercicio 3
nombre = input("¿Cuál es tu nombre?: ")
apellido = input("¿Cuál es tu apellido?: ")
edad = int(input("¿Cuantos años tenes edad?: "))
residencia = input("¿Donde vivís?: ")
print(f"Soy {nombre} {apellido}, tengo {edad} y vivo en {residencia}")


# Ejercicio 4
radio = float(input("¿Cuál es el radio del circulo en cm? "))
perimetro = (2 * math.pi * radio)
area = math.pi * radio ** 2 
print(f"El area del circulo es de {area}cm² y su perimetro es de {perimetro}cm")


# Ejercicio 5 
seg = int(input("Indique la cantidad de segundos: "))
horas = seg // 3600 
min = int(seg / 60)

while True:  
    if min >= 60:
     min = min - 60
    else: break

if horas == 1:
    if min== 1:
        print(f"{seg} Segundos equivalen a {horas} hora con {min} minuto.")
    else: 
        print(f"{seg} Segundos equivalen a {horas} hora con {min} minutos.")
else:
    if min == 1:
        print(f"{seg} Segundos equivalen a {horas} horas con {min} minuto.")
    else: print(f"{seg} Segundos equivalen a {horas} horas con {min} minutos.")

    
# Ejercicio 6
número = int(input("Ingrese un numero: "))
print(f"La tabla de multiplicar de {número} es:\n{número} x 0 = {número * 0}\n{número} x 1 = {número * 1}\n{número} x 2 = {número * 2}\n{número} x 3 = {número * 3}\n{número} x 4 = {número * 4}\n{número} x 5 = {número * 5}\n{número} x 6 = {número * 6}\n{número} x 7 = {número * 7}\n{número} x 8 = {número * 8}\n{número} x 9 = {número * 9}\n{número} x 10 = {número * 10}\n")


# Ejercicio 7 
número = 0
while True:
    if número == 0:
        número = int(input("Ingrese un numero distinto a 0: "))
    else: break
número2 = 0
while True:
    if número2 == 0:
        número2 =int(input("Ingrese otro numero distinto a 0: "))
    else: break
print(f"{número} + {número2} = {número + número2}\n{número} / {número2} = {número / número2}\n{número} x {número2} = {número * número2}\n{número} - {número2} = {número - número2}")
    

# Ejercicio 8
peso = float(input("Indique su peso en kilogramos: "))
altura = float(input("Indique su altura centimetros: ")) / 100 
imc = peso / altura ** 2
print (f"Su indice de masa corporal es: {imc:.2f}")


# Ejercicio 9
celsius = int(input("Ingrese la temperatura en grados Celsius "))
Fah = 9 / 5 * celsius + 32
print (f"La temperatura en Fahrenheit es de {Fah:.0f}°")

# Ejercicio 10
a = float(input("Ingrese el primer número "))
b = float(input("Ingrese el segundo número "))
c = float(input("Ingrese el tercer número "))
promedio = (a + b + c) / 3
print (f"El promedio entre {a}, {b} y {c} es de {promedio:.2f}")