# LIBRERIAS
import getpass
import datetime
from datetime import datetime

# VARIABLES
useradmin = "admin@ventaspasajes777.com"
passadmin = "admin"
errorlog = 0
loggueado = False
user = ""
password = ""
codAerolinea = 0
nombreAerolinea = ""
codigoIATA = ""
descripcionAerolinea = ""
contArg = 0
contChi = 0
contBra = 0
mayor = 0
mayorCodPais = ""
menor = 0
menorCodPais = ""
codNovedad1 = 1
codNovedad2 = 2
codNovedad3 = 3
textonovedad1 = "Debido a tareas de mantenimiento, el aeropuerto permanecerá cerrado el próximo domingo."
textonovedad2 = "¡Felices fiestas! Ofrecemos un 10/100 descuento adicional en todos los vuelos para pasajeros Premium."
textonovedad3 = "Recordamos a los pasajeros que deben llegar al aeropuerto con al menos 3 horas de anticipación."
fechaPublicacionNovedad1 = "2025-05-13"
fechaPublicacionNovedad2 = "2025-05-17"
fechaPublicacionNovedad3 = "2025-05-05"
fechaExpiracionNovedad1 = "2025-06-13"
fechaExpiracionNovedad2 = "2025-06-17"
fechaExpiracionNovedad3 = "2025-06-05"

def enConstruccion() : #Cartel de aviso de sección en construcción
    print("... En Construcción...")
    
def menuAdministrador() :  #Listado de Menu Administrador
    print("\n... MENU ADMINISTRADOR ...")
    print("1-Gestión de Aerolíneas")
    print("2-Aprobar/Denegar Promociones")
    print("3-Gestión de Novedades")
    print("4-Reportes")
    print("5-Salir")

def menuGestionAerolineas() :  #Listado de Menu Gestion Aerolineas
    print("\n... MENU: GESTIÓN DE AEROLÍNEAS ...")
    print("a- Crear Aerolínea")
    print("b- Modificar Aerolínea")
    print("c- Eliminar Aerolínea")
    print("d- Volver")
    
def menuGestionNovedades() :    #Listado de Menu de Novedades
    print ("\n... MENU: GESTIÓN DE NOVEDADES ...")
    print ("a- Alta de Novedad")
    print ("b- Editar Novedad")
    print ("c- Eliminar Novedad")
    print ("d- Ver Novedades")
    print ("e- Salir")
        
def estadisticas() :
    global mayor, mayorCodPais, menor, menorCodPais
    
    menor = 100000000000000000000000000000000000000000000000
    
    if contArg > mayor and mayorCodPais != "ARG":
        mayor = contArg
        mayorCodPais = "ARG"
    
    if contChi > mayor and mayorCodPais != "CHI":
        mayor = contChi
        mayorCodPais = "CHI"
    
    if contBra > mayor and mayorCodPais != "BRA":
        mayor = contBra
        mayorCodPais = "BRA"
        
    if contArg < menor and menorCodPais != "ARG":
        menor = contArg
        menorCodPais = "ARG"
    
    if contChi < menor and menorCodPais != "CHI":
        menor = contChi
        mayorCodPais = "CHI"
    
    if contBra < menor and menorCodPais != "BRA":
        menor = contBra
        menorCodPais = "BRA"
        
    print("El codigo ", mayorCodPais, " con ", mayor, " es el pais con más aerolineas cargadas.\nEl codigo ", menorCodPais,  " con ", menor, " es el pais con menos aerolineas cargadas.")

def crearAerolinea():
    global codAerolinea, codigoIATA, contArg, contChi, contBra, contArg, contChi, contBra, mayor, menor,menorCodPais, menorCodPais
    
    crear = True
    while crear :
        codAerolinea = codAerolinea + 1
    
        nombreInvalido = True
    
        while nombreInvalido == True: # Validar que el nombre tiene menos de 100 caracteres, sino lo vuelvo a pedir
            nombreAerolinea = input("Ingrese Nombre Aerolinea: ")
            longitudNombre = len(nombreAerolinea) # Medir la longitud del nombre y asignarla a la variable
            if longitudNombre <= 100 :
                nombreInvalido = False
            else : print("Ingrese nombre con menos de 100 caracteres\n")
    
        iataInvalido = True # Carga codigo IATA
        while iataInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            codigoIATA = input("Ingrese Codigo IATA: ")
            longitudIATA = len(codigoIATA) # Medir la longitud del codigo IATA y asignarla a la variable
            if longitudIATA <= 3 :
                iataInvalido = False
            else : print("Ingrese codigo IATA valido (3 caracteres)\n")
    
        descripInvalido = True   # Carga Descripcion Aerolinea
        while descripInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            descripcionAerolinea = input("Descripcion de Aerolinea: ")
            longitudDescrip = len(descripcionAerolinea) # Medir la longitud de la descripcion y asignarla a la variable
            if longitudDescrip <= 200 :
                descripInvalido = False
            else : print("Ingrese descripcion hasta 200 caracteres¨\n")
    
        print("Codigos de Pais Validos ARG - CHI - BRA") #Imprimimos los codigos validos
        codPaisInvalido = True
        while codPaisInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            codPais = input("Codigo Pais: ")
            if codPais == "ARG" or codPais == "CHI" or codPais == "BRA":
                codPaisInvalido = False
            else : print("Ingrese codigo de país valido\n")
        
        if codPais == "ARG" :
            contArg = contArg + 1
        elif codPais == "CHI" :
            contChi = contChi + 1
        else : contBra = contBra + 1
        
        seguir = input("Desea crear una nueva aerolinea: S - si, N - No ")
        
        if seguir == "S" or seguir == "N" or seguir == "s" or seguir == "n":
            if seguir == "S" :
                crear = True
            elif seguir == "N":
                crear = False
            if seguir == "s" :
                crear = True
            elif seguir == "n":
                crear = False
        else : print("Ingresar S o N")
        
    estadisticas()
    
    menuGestionAerolineas()

def gestionAerolineas():
        
    banderaGestionAerolinea = True
    
    while banderaGestionAerolinea == True :  # seccion Crear Aerolinea
    
        menuGestionAerolineas()

        pre_mgaopcion = input()
        mgaopcion = ""

        if pre_mgaopcion == "a" or pre_mgaopcion == "b" or pre_mgaopcion == "c" or pre_mgaopcion == "d":
            mgaopcion = pre_mgaopcion

        if mgaopcion == "a":
            crearAerolinea()
            pre_mgaopcion = input("Seleccione una opción: ") 

        if mgaopcion == "b":
            enConstruccion()
            pre_mgaopcion = input("Seleccione una opción: ") 

        if mgaopcion == "c":
            enConstruccion()
            pre_mgaopcion = input("Seleccione una opción: ") 

        if mgaopcion == "d":
            banderaGestionAerolinea = False

        else :
            print("Ingrese un valor entre a y d\n")

def gestionPromociones():
    enConstruccion()
    
def editarNovedad():
    global codNovedad1, textonovedad1, fechaPublicacionNovedad1, fechaExpiracionNovedad1, codNovedad2, textonovedad2, fechaPublicacionNovedad2, fechaExpiracionNovedad2,codNovedad3, textonovedad3, fechaPublicacionNovedad3, fechaExpiracionNovedad3
    
    editar = True
    
    while editar :
        
        codEditar = 0
        pre_codEditar = int(input("Ingrese codigo de Novedad: "))
                
                
        if pre_codEditar == 1 or pre_codEditar == 2 or pre_codEditar == 3 :
            codEditar = pre_codEditar
        else : print("Codigo no encontrado")
            
        if codEditar == 1:
            print("\nCodigo Novedad: ", codNovedad1, "\nNovedad: ", textonovedad1, "\nFecha Publicación: ", fechaPublicacionNovedad1, "\nFecha Expiración: ", fechaExpiracionNovedad1)
            textonovedad1 = input("Ingrese Texto nuevo de Novedad: ")
            fechaPublicacionNovedad1 = datetime.today().strftime('%Y-%m-%d')
            
        if codEditar == 2:
            print("\nCodigo Novedad: ", codNovedad2, "\nNovedad: ", textonovedad2, "\nFecha Publicación: ", fechaPublicacionNovedad2, "\nFecha Expiración: ", fechaExpiracionNovedad2)
            textonovedad2 = input("Ingrese Texto nuevo de Novedad: ")
            fechaPublicacionNovedad1 = datetime.today().strftime('%Y-%m-%d')
            
        if codEditar == 3:
            print("\nCodigo Novedad: ", codNovedad3, "\nNovedad: ", textonovedad3, "\nFecha Publicación: ", fechaPublicacionNovedad3, "\nFecha Expiración: ", fechaExpiracionNovedad3)
            textonovedad3 = input("Ingrese Texto nuevo de Novedad: ")
            fechaPublicacionNovedad1 = datetime.today().strftime('%Y-%m-%d')
                
        seguirEdit = input("Desea editar otra Novedad: S - si, N - No ")
        
        if seguirEdit == "S" or seguirEdit == "N" or seguirEdit == "s" or seguirEdit == "n":
            if seguirEdit == "S" :
                editar = True
                codEditar = 0
            elif seguirEdit == "N":
                editar = False
                menuGestionNovedades()
            if seguirEdit == "s" :
                editar = True
                codEditar = 0
            elif seguirEdit == "n":
                editar = False
                menuGestionNovedades()
        else : print("Ingresar S o N")

def VerNovedades() :
    print("\nCodigo Novedad: ", codNovedad1, "\nNovedad: ", textonovedad1, "\nFecha Publicación: ", fechaPublicacionNovedad1, "\nFecha Expiración: ", fechaExpiracionNovedad1)
    print("\nCodigo Novedad: ", codNovedad2, "\nNovedad: ", textonovedad2, "\nFecha Publicación: ", fechaPublicacionNovedad2, "\nFecha Expiración: ", fechaExpiracionNovedad2)
    print("\nCodigo Novedad: ", codNovedad3, "\nNovedad: ", textonovedad3, "\nFecha Publicación: ", fechaPublicacionNovedad3, "\nFecha Expiración: ", fechaExpiracionNovedad3)

def gestionNovedades():
    
    banderamenuNovedades = True
    
    while banderamenuNovedades == True :  # seccion Crear menuNovedades
    
        menuGestionNovedades()

        pre_mgnopcion = input("Seleccione una opción: ")
        mgnopcion = ""

        if pre_mgnopcion == "a" or pre_mgnopcion == "b" or pre_mgnopcion == "c" or pre_mgnopcion == "d" or pre_mgnopcion == "e" :
            mgnopcion = pre_mgnopcion

        if mgnopcion == "a":  #Alta de Novedad
            enConstruccion()
            pre_mgnopcion = input("Seleccione una opción: ") 

        if mgnopcion == "b":   #Editar Novedad
            editarNovedad()
            pre_mgnopcion = input("Seleccione una opción: ") 

        if mgnopcion == "c":   #Eliminar Novedad
            enConstruccion()
            pre_mgnopcion = input("Seleccione una opción: ")
        
        if mgnopcion == "d":   #Ver Novedades
            VerNovedades()
            pre_mgnopcion = input("Seleccione una opción: ") 

        if mgnopcion == "e":  #Salir
            banderamenuNovedades = False

        else:
            print("Ingrese un valor entre a y e\n")

def gestionReportes():
    enConstruccion()

def log() :
    
    loggueado = True  # confirmacion de logueo a bandera

    while loggueado != False:
        
        menuAdministrador()  # MENU ADMINISTRADOR (MENU PRINCIPAL)
        
        validar = True
        
        while validar != False :
            opcion = 0
            pre_opcion = int(input("Seleccione una opción: "))  # Ingreso Valor entero
                       
            if  pre_opcion <= 5 and pre_opcion >= 1 :  # Verifico que el valor ingresado corresponde a lo solicitado
                opcion = pre_opcion
                banderaMenuAdministrador = True
                validar = False

            else:
                print("Ingrese un valor entre 1 y 5\n")
                pre_opcion = int(input("Seleccione una opción: "))

        while banderaMenuAdministrador == True:

            if opcion == 1 and banderaMenuAdministrador == True:  # While de MENU GESTION AEROLINEAS
                gestionAerolineas()
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 2 and banderaMenuAdministrador == True:
                gestionPromociones()
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 3 and banderaMenuAdministrador == True:
                gestionNovedades()
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 4 and banderaMenuAdministrador == True:
                gestionReportes()
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 5 and banderaMenuAdministrador == True:
                opcion = 0
                loggueado = False
                banderaMenuAdministrador = False

# Inicio del sistema ====================================================================================================================

for i in range(3):
    user = input("Ingrese Usuario:  ")
    password = getpass.getpass("Ingrese Contraseña:  ")

    if user == useradmin and password == passadmin :  # Sumo 1 al contador de veces que puso mal la contraseña
        
        log() #Funcion del sistema una vez ya loggueado
        
    else:                # Imprimo en Pantalla que Usuario o Contraseña no son correctos
        print(
            "Error de Usuario/Contraseña"
        )


#====================================================================================================================
# Alumnos:
#  Delgado Lucio Rodrigo
#  Falcone Gianella
#  Pesenti Macarena Luzmila
#  Portillo Federico Ian
#====================================================================================================================