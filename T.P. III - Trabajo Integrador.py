# Ejercicio 1

nombre = input("Ingrese el nombre del cliente: ").strip()       #Nombre

while nombre == "" or not nombre.isalpha():                     #Validación del nombre
    print("Error: El nombre debe contener solo letras y no puede estar vacio")
    nombre = input("Ingrese un nombre del cliente: ").strip()

cantidad_srt = input("Ingrese cantidad de productos: ").strip() #Cantidad de productos

while not cantidad_srt.isdigit() or int(cantidad_srt) == 0:     #Validación cantidad de productos
    print("Error: Solo se puede ingresar un numero entero positivo mayor a 0")
    cantidad_srt = input("Ingrese cantidad de productos: ").strip()

cantidad_int = int(cantidad_srt)
total_sin_descuento = 0
total_con_descuento = 0.0

for i in range(1,cantidad_int + 1):                             #Carga de precios
    precio_str = input(f"¿Cuál es el precio del producto N° {i}: ").strip()
    
    while not precio_str.isdigit() or int(precio_str) == 0:     #Validación de precios
        print("Error: Solo se pueden ingresar numeros enteros mayores a 0")
        precio_str = input(f"¿Cuál es el precio del producto N° {i}: ").strip()

    precio_int = int(precio_str)

    desc = input("descuento (S/N): ").strip().lower()           #Descuento s/n

    while desc != "s" and desc != "n":                          #Validación descuento
        print('Error: Ingrese con "S" para si o "N" para no.')
        desc = input("descuento (S/N): ").strip().lower()

    total_sin_descuento += precio_int

    if desc == "s":
        precio_final = precio_int * 0.9
    else:
        precio_final = precio_int

    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_int

print() #Salida
print(f"cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_int}")
print()
print(f"Total sin descuento ${total_sin_descuento:.2f}")
print(f"Total con descuento ${total_con_descuento:.2f}")
print(f"Ahorro ${ahorro:.2f}")
print(f"Promedio por producto ${promedio:.2f}")

# Ejercicio 2 

usuario_correcto = "alumno"                                                     #Variables escenciales
clave_correcta = "python123"

intento_usuario = input("Ingrese el usuario: ").lower().strip()
intento_clave = input("Ingrese la contraseña: ").lower().strip()
cont = 1
opción = 0

while intento_usuario != usuario_correcto or intento_clave != clave_correcta:   #ingreso de usuario
    if cont == 3:
        print("Cuenta Bloqueada")
        break
    else:  
        print("Error: El nombre de usuario o la contraseña son incorrectos.")
        intento_usuario = input("Ingrese el usuario: ").strip()
        intento_clave = input("Ingrese la contraseña: ").strip()
        cont += 1

if cont < 3:                                                                     #Ingreso correcto, menú con opciones
    while int(opción) != 4:
        print()
        print("1: Ver estado de inscripcion")
        print("2: Cambiar Clave")
        print("3: Sorpresa del día")
        print("4: Salir")
        opción = input("Seleccione una opción: ").strip()

        while not (opción).isdigit() or int(opción) < 1 or int(opción) > 4:      #Validación del menú
            print("Error: Ingrese solo un numero y seleccione una opcion valida.")
            opción = input("Seleccione una opción: ").strip()

        if int(opción) == 1:                                                     #Opciones
            print("Inscripto")
        
        elif int(opción) == 2:
            nueva_clave = input("Ingrese la nueva contraseña: ").strip()
            
            while len(nueva_clave) < 6:
                print("Error: La nueva contraseña debe contener al menos 6 caracteres.")
                nueva_clave = input("Ingrese la nueva contraseña: ").strip() 
            
            confirmar_clave = input("Confirme la nueva contraseña: ").strip()
            
            if confirmar_clave == nueva_clave:
                print("La contraseña se cambio con exito")
                clave_correcta = nueva_clave
                
            else:
                print("Error: No se cambio la contraseña porque las contraseñas no coinciden.")
        elif int(opción) == 3: 
            print("Intentalo de nuevo. Fracasa otra vez. Fracasa mejor. (Samuel Beckett)")

# Ejercicio 3

menú = 0                                                                            #Variables escenciales
lunes = 4
martes = 3
paciente = "x"
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = "" 
martes3 = ""

operador = input("Ingrese el nombre del operador: ").strip()                        #Ingreso de nombre

while not operador.isalpha():                                                       #Validación nombre
    print("Error: Solo se pueden ingresar letras.")
    operador = input("Ingrese el nombre del operador: ").strip()

while int(menú) != 5:                                                               #Menú con opciones
    print()
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    menú = input("Seleccione una opción: ").strip()

    while not menú.isdigit() or int(menú) > 5 or int(menú) < 0:                     #Validacion de menú
        print("Error: Ingrese una opción válida.")
        menú = input("Seleccione una opción: ").strip()
    
    if int(menú) == 1:                                                              #Opciones 1.
        print()
        print("Qué día desea reservar turno?")
        print(f"1. Lunes {lunes} turnos disponibles.")
        print(f"2. Martes {martes} turnos disponibles.")
        dia = input("Seleccione el día: ").strip()

        while not dia.isdigit() or int(dia) > 2 or int(dia) < 0:                    #Validación de opcion 1
            print("Error: Ingrese una opción válida.")
            dia = input("Seleccione el día: ").strip()
        
        if int(dia) == 1 and lunes == 0 or int(dia) == 2 and martes == 0:
            print("No hay turnos disponibles para ese día")
        
        else:
            paciente = input("Ingrese el nombre del paciente: ").strip()

            while not paciente.isalpha():
                print("Error: Solo se permiten ingresar letras.")
                paciente = input("Ingrese el nombre del paciente: ").strip()

            if int(dia) == 1:
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("Error: El paciente ya tiene un turno reservado para este día.")
                else:
                    if lunes1 == "":
                        lunes1 = paciente
                    elif lunes2 == "":
                        lunes2 = paciente
                    elif lunes3 == "":
                        lunes3 = paciente
                    elif lunes4 == "":
                        lunes4 = paciente
                    print("Turno agendado con exito")
                    lunes -=1

            else:
                if paciente == martes1 or paciente == martes2 or paciente == martes3:    
                    print("Error: El paciente ya tiene un turno reservado para este día.")
                else:
                    if martes1 == "":
                        martes1 = paciente
                    elif martes2 == "":
                        martes2 = paciente
                    elif martes3 == "":
                        martes3 = paciente
                    print("Turno agendado con exito")
                    martes -=1
    
    elif int(menú) == 2:                                                    #Opción 2
        print()
        print("Qué día desea cancelar turno?")
        print(f"1. Lunes")
        print(f"2. Martes")
        dia = input("Seleccione el día: ").strip()

        while not dia.isdigit() or int(dia) > 2 or int(dia) < 0:            #Validacion Opción 2
            print("Error: Ingrese una opción válida.")
            dia = input("Seleccione el día: ").strip()
        
        paciente = input("Ingrese el nombre del paciente: ").strip()

        while not paciente.isalpha():
            print("Error: Solo se permiten ingresar letras.")
            paciente = input("Ingrese el nombre del paciente: ").strip()
        
        if int(dia) == 1:
            if paciente == lunes1:
                lunes1 = ""
                print("Se elimino el turno con exito.")
            elif paciente == lunes2:
                lunes2 = ""
                print("Se elimino el turno con exito.")
            elif paciente == lunes3:
                lunes3 = ""
                print("Se elimino el turno con exito.")
            elif paciente == lunes4:
                lunes4 = ""
                print("Se elimino el turno con exito.")
            else:
                print("El paciente no tenia un turno para ese día.")
            lunes +=1
        else:
            if paciente == martes1:
                martes1 = ""
                print("Se elimino el turno con exito.")
            elif paciente == martes2:
                martes2 = ""
                print("Se elimino el turno con exito.")
            elif paciente == martes3:
                martes3 = ""
                print("Se elimino el turno con exito.")
            else:
                print("El paciente no tenia un turno para ese día.")
            martes +=1
    
    if int(menú) == 3:                                                              #Opción 3
        print("Qué día desea ver?")
        print(f"1. Lunes")
        print(f"2. Martes")
        dia = input("Seleccione el día: ").strip()

        while not dia.isdigit() or int(dia) > 2 or int(dia) < 0:                    #Validación opción 3
            print("Error: Ingrese una opción válida.")
            dia = input("Seleccione el día: ").strip()

        if int(dia) == 1:
            print()
            print("Estos son los turnos del día Lunes")
            print(f"Lunes turno 1: {'libre' if lunes1 == '' else lunes1}")
            print(f"Lunes turno 2: {'libre' if lunes2 == '' else lunes2}")
            print(f"Lunes turno 3: {'libre' if lunes3 == '' else lunes3}")
            print(f"Lunes turno 4: {'libre' if lunes4 == '' else lunes4}")

        else:
            print()
            print("Estos son los turnos del día Martes")
            print(f"Martes turno 1: {'libre' if martes1 == '' else martes1}")
            print(f"Martes turno 2: {'libre' if martes2 == '' else martes2}")
            print(f"Martes turno 3: {'libre' if martes3 == '' else martes3}")

    elif int(menú) == 4:     #Opción 4
        print()
        if lunes > 0: 
            print(f"Hay {4 - lunes} turnos ocupados para el día lunes. Quedan {lunes} turnos disponibles.")
        else: 
            print(f"Hay {4 - lunes} turnos ocupados para el día lunes. No quedan turnos disponibles.")
        if martes > 0: 
            print(f"Hay {3 - martes} turnos ocupados para el día Martes. Quedan {martes} turnos disponibles.")
        else: 
            print(f"Hay {3 - martes} turnos ocupados para el día Martes. No quedan turnos disponibles.")

        if 4 - lunes > 3 - martes :
            print("El Lunes es el día con mas turnos.")
        elif 4 - lunes == 3 - martes :
            print("Ambos dias tienen la misma cantidad de turnos.")
        else:
            print("El martes es el dia con mas turnos.")

#Ejercicio 4
energia = 100                                                       #Variables escenciales
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar = 0
bloqueo = False
agente = input("¿Cuál es su nombre?: ").strip()                     #Nombre

while not agente.isalpha():                                         #Validación de nombre
    print("Error: Solo se permiten letras.")
    agente = input("¿Cuál es su nombre?: ").strip()

while cerraduras_abiertas != 3 and energia > 0 and tiempo > 0 and not bloqueo:      #Menú con opciones
    print(f"Energia = {energia}")
    print(f"Tiempo = {tiempo}")
    print()
    print("1. Forzar cerradura (costo: -20 energía, -2 tiempo)")
    print("2. Hackar panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: + 15 energía (máx 100, -1 tiempo; si alarma on: -10 energía extra))")
    opción = input("Elija una opción: ").strip()

    while not opción.isdigit() or int(opción) > 3 or int(opción) < 1:       #Validación del menú
        print('Error: La opción no es válida. Seleccione "1", "2" o "3".')
        opción = input("Elija una opción: ").strip()
    
    if int(opción) == 1:                                                    #Forzar cerradura
        if forzar >= 2 and not alarma:
            print("¡La cerradura se trabo y se ha activado la alarma!")
            alarma = True
        
        elif alarma:
            print("No puedes forzar una cerradura mientras la alarma este activada")

        elif energia < 40:                                                  #Riesgo de alarma            
            print()         
            print("1. ???")
            print("2. ???") 
            print("3. ???")
            riesgo = input("Elija una opcion secreta: ").strip()
            
            while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                print('Error: La opción no es válida. Seleccione "1", "2" o "3".')
                riesgo = input("Elija una opcion secreta: ").strip()

            if int(riesgo) == 3:
                alarma = True
                print("¡Se ha activado la alarma!")
            else:
                print("¡Has abierto una cerradura!")
                cerraduras_abiertas +=1
        else:
                print("¡Has abierto una cerradura!")
                cerraduras_abiertas +=1
        forzar += 1
        codigo_parcial = ""
        energia -= 20
        tiempo -=2
    
    elif int(opción) == 2:                                          #Hackear panel
        for i in range (4):
            codigo_parcial += "X"
            print(f"{codigo_parcial}")
        
        print()
        
        if len(codigo_parcial) == 8:
            cerraduras_abiertas += 1
            print("¡Has abierto una cerradura!")
            codigo_parcial = ""
        
        energia -= 10
        tiempo -=2
        forzar = 0
    
    else:                                                           #Descansar
        print("Recuperaste fuerzas")
        energia += 15 if not alarma else + 5
        tiempo -= 1
        forzar = 0
        if energia > 100:
            energia = 100

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True

if cerraduras_abiertas == 3:                                        #Salida
    print("¡Lograste abrir la boveda!")
    print("¡Mision cumplida!")

elif bloqueo:
    print("¡El sistema se bloqueo!")
    print("¡Has sido atrapado!")

elif energia <= 0 or tiempo <= 0:
    print("Te has quedado sin recursos.")
    print("¡Has sido atrapado!")

# Ejercicio 5

gladiador = str(input("Por favor Gladiador, dinos tu nombre: ")).strip() #Ingreso de nombre

while not gladiador.isalpha(): #Validación de nombre
    print("Error: Solo se permiten letras.")
    gladiador = str(input("Por favor Gladiador, dinos tu nombre: ")).strip()

gladidador_hp = 100 #Variables escenciales
enemigo_hp = 100
pociones = 3
daño_base = 15
daño_base_enemigo = 12
turno_gladiador = True #Tengo dudas sobre esta, no la utilize realmente.

while gladidador_hp > 0 and enemigo_hp > 0: #Turno del jugador
    print()
    print(f"Tienes {gladidador_hp} hp")
    print(f"Tu enemigo tiene {enemigo_hp} hp")
    print(f"Te quedan {pociones} pociones")
    print()
    print("1. Ataque pesado")
    print("2. Rafaga veloz")
    print("3 Utilizar poción")
    opcion = input("¿Qué deseas hacer? ").strip()

    while not opcion.isdigit() or int(opcion) > 3 or int(opcion) < 1: #Validación de opciones
        print("Error: Elije una opción valida.")
        opcion = input("¿Qué deseas hacer? ").strip()
    
    print()

    if int(opcion) == 1: #Ataque pesado
        if enemigo_hp < 20:
            daño_base *= 1.5
            print("¡Golpe critico!")
        
        enemigo_hp -= daño_base
        print(f"¡Atacaste al enemigo por {daño_base} puntos de daño!")

    elif int(opcion) == 2: #Rafaga (Esto quedaria hermoso con un random<3)
        for i in range (3):
            enemigo_hp -= 5
            print("Golpe conectado por 5 de daño") 
        print("Daño total 15hp")
    
    elif int(opcion) == 3 and pociones > 0: #Curarse
        gladidador_hp += 30
        pociones -= 1
        print("Has recuperado 30 de salud.")
    
    else:
        print("¡No te quedean pociones!")
    
    gladidador_hp -= 12 #Turno enemigo
    print("El enemigo te atacó por 12 puntos de daño")

print()
if gladidador_hp > 0: #Final
    print(f"¡VICTORIA! {gladiador} ha ganado la batalla")

else:
    print(f"DERROTA. Has caido en combate.")