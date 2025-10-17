#Inicio del programa
# Variables iniciales
saldo = 5000              # Saldo inicial de la cuenta
pin_correcto = "0943018770"     # PIN solicitado
intentos_pin = 0          # Contador de intentos de PIN
max_intentos = 3          # Maximo de intentos permitidos
retiro_maximo = 1000      # Limite maximo de retiro por transaccion
deposito_maximo = 5000    # Limite maximo de deposito por transaccion
cobro = 1
ahorro = 0
historial = []            # Lista para almacenar historial de transacciones

#Historial
def mostrar_historial(historial):
    if historial:                                            # Si hay transacciones registradas
        print("----- Historial de Transacciones -----")
        for i in range(len(historial)):                      # Recorre todas las transacciones
            print(f"{i+1}. {historial[i]}")                  # Imprime cada transacción numerada
    else:
        print("No hay transacciones registradas aun.")       # Envia un mensaje si el historial esta vacio

#Validacion del PIN
def validar_pin(pin_correcto, max_intentos):
    for i in range(max_intentos):                                       # Permite un maximo de intentos
        pin_ingresado = input("Ingrese su PIN: ")                       # Solicita al usuario el PIN
        if pin_ingresado == pin_correcto:                               # Verifica si el PIN esta correcto
            print("PIN correcto. ¡Bienvenido al cajero automatico!")    # Da el mensaje de bienvenida
            return True                                                 # Retorna True si el PIN es correcto
        else:
            intentos_restantes = max_intentos - (i + 1)                 # Calcula los intentos restantes
            print(f"PIN incorrecto. Intentos restantes: {intentos_restantes}")     # Muestra un mensaje de error
    print("Maximo de intentos alcanzado. Intentalo mas tarde.")                    # Marca el limite de intentos
    return False                                                                   # Se retorna Falso si se exceden los intentos

#Cambio del PIN
def cambiar_pin(pin_correcto):
    pin_actual = input("Ingrese su PIN actual: ")                             # Solicita PIN actual
    if pin_actual != pin_correcto:                                            # Verifica que coincida con el actual
        print("PIN incorrecto. No se puede cambiar.")                         # Envia un mensaje si es incorrecto
        return pin_correcto                                                  
    nuevo_pin = input("Ingrese nuevo PIN de 10 digitos: ")                     # Solicita nuevo PIN
    if len(nuevo_pin) != 10:                                                   # Verifica que tenga 4 digitos
        print("PIN invalido. Debe tener 10 digitos.")                          # Muestra un mensaje de error
        return pin_correcto                                                   
    if nuevo_pin == pin_correcto:                                             # Evita que el PIN sea igual al anterior
        print("El nuevo PIN no debe ser igual que el anterior.")              # Muestra mensaje de advertencia
        return pin_correcto                                                  
    print("PIN cambiado correctamente.")                                      # Muestra mensaje de exito
    return nuevo_pin  

#Consulta de saldo
def consultar_saldo(saldo):
    print(f"Su saldo actual es: ${saldo}")                         # Muestra el saldo actual de la cuenta



#Deposito del dinero
def depositar(saldo, historial, deposito_maximo):
    while True:
        monto = float(input("  Ingresar un monto a depositar: "))          # Solicita monto a depositar
        if monto <= 0:                                                   # Verifica que sea positivo
            print("El monto debe ser positivo.")                         # Muestra un mensaje de error
            continue                                     
        if monto > deposito_maximo:                                      # Verifica que no exceda el límite
            print(f"El deposito maximo permitido es ${deposito_maximo}") # Muestra un mensaje de advertencia
            continue                                     
        else:
            saldo += monto                                                   # Suma el deposito con el saldo
            historial.append(f"Deposito: +${monto} Saldo: ${saldo}")         # Registra la transacción del historial
            print(f"Deposito exitoso. Su nuuevo saldo es: ${saldo}")         # Muestra un mensaje de confirmación
            return saldo, historial                                         

#Retirar el dinero
def retirar(saldo, historial, retiro_maximo, cobro):
    while True:
        monto = float(input("Ingrese el monto a retirar: "))               # Solicita un monto a retirar
        if monto <= 0:                                                     # Verifica que sea positivo
            print("El monto debe ser positivo.")                           # Muestra un mensaje de error
            continue                                         
        if monto > retiro_maximo:                                          # Verifica que no exceda el límite de retiro
            print(f"El retiro maximo permitido es de: ${retiro_maximo}")    # Muestra un mensaje de advertencia
            continue
        if monto > cobro:
            saldo -= cobro
            print(f"Se le cobrara una comision: ${cobro}")
        else:
         if monto > saldo:                                                 # Verifica que haya suficiente saldo
            print("Fondos insuficientes.")                                 # Muestra un mensaje de error
        saldo -= monto                                                     # Resta el monto retirado al saldo
        historial.append(f"Retiro: -${monto} la comision fue de: -${cobro} Su saldo es: ${saldo}")       # Registra la transacción en el historial
        print(f"Retiro exitoso. Su nuevo saldo es: ${saldo}")              # Muestra un mensaje de confirmación
        return saldo, historial

#Ahorro programado
def ahorro(saldo, historial, ahorro):
     while True:
        monto = float(input("Ingrese una cantidad: "))
        if monto <= 0: 
            print("El monto debe ser valido")
            continue
        if monto > saldo:
            print(f"Su retiro por ahorro: {saldo}")
            continue
        else:
            if monto > ahorro:
             saldo -= ahorro
            print(f"Sus ahorros: ${ahorro}")                                               
        historial.append(f"Retiro: -${ahorro} Su saldo es: ${saldo}")       
        print(f"Retiro exitoso. Su nuevo saldo es: ${saldo}")             
        return saldo, historial
   

        
#Menú principal
def menu(saldo, pin_correcto, historial):
    menu_activo = True                                                                                                     # Controla el menu
    while menu_activo:                                                                                                     # Bucle principal del menu
        print("\n----- Menu Principal -----")                                                                              # Encabezado del menu
        
        opciones = ["Consultar saldo", "Depositar dinero", "Retirar dinero", "Cambiar PIN", "Ver historial","Ahorro programado", "Salir"]      # Lista de opciones
        for i in range(len(opciones)):                                                                                    # Recorre las opciones
            print(f"{i+1}. {opciones[i]}")                               # Muestra cada opcion numerada
        
        opcion = input("Seleccione una opcion: ")                        # Solicita la opcion del usuario

        if opcion == "1":                                                # Consulta el saldo
            consultar_saldo(saldo)
        elif opcion == "2":                                              # Deposita el dinero
            saldo, historial = depositar(saldo, historial, deposito_maximo)
        elif opcion == "3":                                              # Retira el dinero
            saldo, historial = retirar(saldo, historial, retiro_maximo,cobro)
        elif opcion == "4":                                              # Cambio del PIN
            pin_correcto = cambiar_pin(pin_correcto)
        elif opcion == "5":                                              # Ver historial
            mostrar_historial(historial)
        elif opcion == "6":
            ahorro(saldo, historial,ahorro)
        elif opcion == "7":                                              # Salir
            print("Gracias por usar el cajero automatico. ¡Hasta Pronto!.")
            menu_activo = False                                          # Terminamos el menu
        else:                                                            # Opcion invalida
            print("Opcion invalida. Intentelo nuevamente.")
    return saldo, pin_correcto, historial                                

#Final del programa
if validar_pin(pin_correcto, max_intentos):                                # Validamos el PIN antes de entrar al menu
    saldo, pin_correcto, historial = menu(saldo, pin_correcto, historial)  # Inicia el menu
#Uso de variables, ciclos,funciones,condiciones y listas.