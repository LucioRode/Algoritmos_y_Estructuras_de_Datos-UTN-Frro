# LIBRERIAS
import getpass
import datetime
from datetime import datetime
import os
import os.path
import io
import pickle
import time

#Borrar Desde acá===================================================================================================================
user_db = ["admin@ventaspasajes777.com",
           "ceo1@ventaspasajes777.com",
           "ceo2@ventaspasajes777.com",
           "ceo3@ventaspasajes777.com",
           "ceo4@ventaspasajes777.com",
           "ceo5@ventaspasajes777.com",
           "usuario1@ventaspasajes777.com",
           "Usuario2@ventaspasajes777.com",
           "",
           ""
           ]
password_db = ["admin123",
               "ceo123",
               "ceo456",
               "ceo456",
               "ceo456",
               "ceo456",
               "usuario123",
               "usuario456",
               "",
               "",
               ]
roluser_db = ["administrador",
              "ceo",
              "ceo",
              "ceo",
              "ceo",
              "ceo",
              "usuario",
              "usuario",
              "",
              ""
              ]
novedades_db = []
aerolineas_mtz = [[""]*5 for i in range(20)]
nov_cod = [1,2,3,4,5]
nov_tex = ["Debido a tareas de mantenimiento, el aeropuerto permanecerá cerrado el próximo domingo.",
           "¡Felices fiestas! Ofrecemos un 10/100 descuento adicional en todos los vuelos para pasajeros Premium.",
           "Recordamos a los pasajeros que deben llegar al aeropuerto con al menos 3 horas de anticipación.",
           "",
           "",
           ]
nov_fec_public = ["2025-05-13",
                  "2025-05-17",
                  "2025-05-05",
                  "",
                  ""
                  ]
nov_fec_expira = ["2025-06-13",
                  "2025-06-17",
                  "2025-06-05",
                  "",
                  ""
                  ]
fil_vuelos = 20
col_vuelos = 6
col_precio = 20
vuelos_mtz = [[""]*6 for i in range(20)]#
preciosvuelos = [0 for _ in range(col_precio)]#
asientos_mtz =[[""]*7 for _ in range(800)]
codAerolinea = 0
nombreAerolinea = ""
codigoIATA = ""
descripcionAerolinea = ""
#Borrar hasta acá===================================================================================================================

# VARIABLES  ===========================================================================================================================
varpausa = ""
roles = ["administrador", "ceo", "usuario"]   #  VERIFICAR SI SE USA, SINO BORAR ARRAY
rojo = "\033[31m"
amarillo = "\033[43m"
verde = "\033[92m"
reset = "\033[0m"
errorlog = 0
loggueado = False
user = ""
password = ""
mayor = 0
mayorCodPais = ""
menor = 0
menorCodPais = ""
contArg = 0
contChi = 0
contBra = 0
mayorCodPais = ""
menorCodPais = ""
archFisicoAerolineas = "C:\\tp3\\aerolineas.dat"
archFisicoNovedades = "C:\\tp3\\novedades.dat"
archFisicoPromociones = "C:\\tp3\\promociones.dat"
archFisicoReservas = "C:\\tp3\\reservas.dat"
archFisicoUsuarios = "C:\\tp3\\usuarios.dat"
archFisicoVuelos = "C:\\tp3\\vuelos.dat"

emailUsuarioExiste = False
resp_buscarUsuario_posicion = -1
#resp_buscarUsuario_estado = False

# CLASES  ==============================================================================================================================

class Usuarios :
    def __init__(self):
        #self.codUsuario = 0
        self.nombreUsuario = ""
        self.claveUsuario = ""
        self.tipoUsuario = "" # Administrador, Ceo de Aerolinea, Usuario
        self.emailUsuario = ""
        self.telefonoUsuario = ""
        self.estado = ""

class Aerolineas :
    def __init__(self):
        #self.codAerolinea = 0
        self.nombreAerolinea = ""
        self.codigoIATA = ""
        self.descripcionAerolinea = ""
        self.codPais = ""
        self.idAutor = 0
        self.estado = ""

class Vuelos :
    def __init__(self):
        #self.codVuelo = 0
        self.codAerolinea = 0
        self.origenVuelo = ""
        self.destinoVuelo = ""
        self.fechaSalidaVuelo = ""
        self.horaSalidaVuelo = ""
        self.preciosvuelos = 0
        self.asientosDisponibles = 0
        self.idAutor = 0
        self.estado = ""

class Reservas :
    def __init__(self):
        #self.codReserva = 0
        self.codUsuario = 0
        self.codVuelo = 0
        self.fechaReserva= ""
        self.estadoReserva = "" #Pendiente de Pago, Confirmada, Cancelada
        self.estado = ""

class Novedades :
    def __init__(self):
        #self.codNovedades = 0
        self.textoNovedad = ""
        self.fechaPublicacionNovedad = ""
        self.fechaExpiracionNovedad = ""
        self.idAutor = 0
        self.estado = ""

class Promociones :
    def __init__(self):
        #self.codPromocion = 0
        self.descripcionPromocion = ""
        self.descuentoPromocion = 0.00
        self.codAerolinea = 0
        self.estadoPromocion = "" # Pendiente, Aprobada, Denegada
        self.idAutor = 0
        self.estado = ""

regAerolineas = Aerolineas()
regNovedades = Novedades()
regPromociones = Promociones()
regReservas = Reservas()
regUsuarios = Usuarios()
regVuelos = Vuelos()

#  FUNCIONES  ===========================================================================================================================

def estadisticas(contArg, contChi, contBra) :
    
    global mayor, mayorCodPais, menor, menorCodPais
    
    cleanScreen()

    if contArg > contChi:
        if contArg > contBra :
            mayor = contArg
            mayorCodPais = "ARG"
    elif contChi > contBra : 
        mayor = contChi
        mayorCodPais = "CHI"
    else :
        mayor = contBra
        mayorCodPais = "BRA"
        
    if contArg < contChi:
        if contArg < contBra :
            menor = contArg
            menorCodPais = "ARG"
    elif contChi < contBra : 
        menor = contChi
        menorCodPais = "CHI"
    else :
        menor = contBra
        menorCodPais = "BRA"
        
    print("\nEl codigo ", mayorCodPais, " con ", mayor, " es el pais con más aerolineas cargadas.\nEl codigo ", menorCodPais,  " con ", menor, " es el pais con menos aerolineas cargadas.")
    pausa()

def crearAerolinea() :
    global codAerolinea, codigoIATA, contArg, contChi, contBra

    crear = True
    codAerolinea = -1
    while crear == True :
        cleanScreen()
        codAerolinea = codAerolinea + 1
    
        nombreInvalido = True
    
        while nombreInvalido == True: # Validar que el nombre tiene menos de 100 caracteres, sino lo vuelvo a pedir
            nombreAerolinea = input("\nIngrese Nombre Aerolinea: ")
            longitudNombre = len(nombreAerolinea) # Medir la longitud del nombre y asignarla a la variable
            if longitudNombre <= 100 :
                nombreInvalido = False
            else : 
                print(f"{reset}{rojo}\n Ingrese nombre con menos de 100 caracteres.\n {reset}")
                pausa()
        cleanScreen()
    
        iataInvalido = True # Carga codigo IATA
        while iataInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            codigoIATA = input("\nIngrese Codigo IATA: ")
            longitudIATA = len(codigoIATA) # Medir la longitud del codigo IATA y asignarla a la variable
            if longitudIATA <= 3 :
                iataInvalido = False
            else : 
                print(f"{reset}{rojo}\n Ingrese codigo IATA valido (3 caracteres)\n {reset}")
                pausa()
        cleanScreen()
    
        descripInvalido = True   # Carga Descripcion Aerolinea
        while descripInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            descripcionAerolinea = input("\nDescripcion de Aerolinea: ")
            longitudDescrip = len(descripcionAerolinea) # Medir la longitud de la descripcion y asignarla a la variable
            if longitudDescrip <= 200 :
                descripInvalido = False
            else : 
                print(f"{reset}{rojo}\n Ingrese descripcion hasta 200 caracteres¨\n {reset}")
                pausa()
        cleanScreen()
    
        codPaisInvalido = True
        while codPaisInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
            cleanScreen()
            print("\nCodigos de Pais Validos ARG - CHI - BRA") #Imprimimos los codigos validos
            codPais = input("\nCodigo Pais: ")
            codPais = codPais.upper()
            
            if codPais == "ARG" or codPais == "CHI" or codPais == "BRA":
                codPaisInvalido = False
            else : 
                print(f"{reset}{rojo}\n Ingrese codigo de país valido\n {reset}")
                pausa()
        
        if codPais == "ARG" :
            contArg = contArg + 1
        if codPais == "CHI" :
            contChi = contChi + 1
        if codPais == "BRA" :
            contBra = contBra + 1
            
        wl_confirmar = True
        while wl_confirmar == True :
            cleanScreen()
            
            print("\n ... CREAR AEROLINEA... ")
            print("\nCodigo:", codAerolinea)
            print("Nombre:", nombreAerolinea)
            print("Codigo IATA:", codigoIATA)
            print("Descripcion:", descripcionAerolinea)
            print("Codigo de Pais:", codPais)
            
            confirmar = input("\n¿Desea confirmar una nueva aerolinea? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    aerolineas_mtz[codAerolinea][0] = codAerolinea
                    aerolineas_mtz[codAerolinea][1] = nombreAerolinea[:100]
                    aerolineas_mtz[codAerolinea][2] = codigoIATA[:3]
                    aerolineas_mtz[codAerolinea][3] = descripcionAerolinea[:200]
                    aerolineas_mtz[codAerolinea][4] = codPais[:3]
                    confirmar = ""
                    wl_confirmar = False
                elif confirmar == "N":
                    codAerolinea = codAerolinea - 1
                    nombreAerolinea = ""
                    codigoIATA = ""
                    descripcionAerolinea = ""
                    codPais = ""
                    confirmar = ""
                    wl_confirmar = False
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()

        wl_seguir = True
        while wl_seguir == True :
            cleanScreen()
            seguir = input("\n¿Desea crear una nueva aerolinea? S - si, N - No: ")
            seguir = seguir.upper()
        
            if seguir == "S" or seguir == "N":
                if seguir == "S" :
                    wl_seguir = False
                    crear = True
                elif seguir == "N":
                    wl_seguir = False
                    crear = False
            else : 
                print(f"{reset}{rojo}\n Ingresar opción valida. {reset}")
                pausa()
                        
    cleanScreen()
    estadisticas(contArg, contChi, contBra)

def modificarAerolinea() :
    global fil_aerol, col_aerol, aerolineas_mtz
        
    mod_aerolinea = True
    while mod_aerolinea == True :
        cleanScreen()
        
        cod_aero = input("Ingrese Codigo de Aerolinea: ")
        cod_aero = int(cod_aero)
        
        #wl_mod_aero = True
        #while wl_mod_aero == True:
        flag_existe = False
        for row in aerolineas_mtz:
            if cod_aero == row[0] :
                cleanScreen()
                existe = True
                flag_existe = True
                
                print(" ... Modificar Aerolinea...")
                print("\nCodigo Aerolinea: ", aerolineas_mtz[cod_aero][0]) # codAerolinea
                print("Nombre Aerolinea: ", aerolineas_mtz[cod_aero][1]) # nombreAerolinea
                print("Codigo IATA: ", aerolineas_mtz[cod_aero][2]) # codigoIATA
                print("Descripción Aerolinea: ", aerolineas_mtz[cod_aero][3]) # descripcionAerolinea
                print("Codigo Pais: ", aerolineas_mtz[cod_aero][4]) # codPais
                pausa()
                
                edit = True
                while edit == True :
                    cleanScreen()
                    print("\n ... EDITAR ...")
                    print("1 - Nombre de Aerolinea")
                    print("2 - Codigo IATA")
                    print("3 - Descripción Aerolinea")
                    print("4 - Codigo País")
                    print("5 - Volver")
                    opcion = input("\nIngrese opción a editar: ")
                    opcion = int(opcion)
                    cleanScreen()
                    
                    if opcion >= 1 and opcion <= 5 :
                        cleanScreen()
                        if opcion == 1 : # Nombre de Aerolinea
                            print("Nombre Actual Aerolinea: ", aerolineas_mtz[cod_aero][1]) # nombreAerolinea
                            input_edit = input("\nIngrese Nombre Aerolinea: ")
                            
                            wl_conf = True
                            while wl_conf == True :
                                cleanScreen()
                                print("...CONFIRMAR NOMBRE AEROLINEA...")
                                print("\nNombre Aerolinea: ", input_edit)
                                
                                conf = input('\n¿Desea Confirmar Cambio? Si "S" - No "N": ')
                                conf = conf.upper()
                                if conf == "S" :
                                    aerolineas_mtz[cod_aero][1] = input_edit
                                    wl_conf = False
                                elif conf == "N" :
                                    input_edit = ""
                                    wl_conf = False
                                else :
                                    print(f"{amarillo}{rojo} Ingrese Opción Valida. {reset}")
                                    pausa()

                        elif opcion == 2 : # Codigo IATA
                            print("Codigo Actual IATA: ", aerolineas_mtz[cod_aero][2]) # codigoIATA
                            input_edit = input("\nIngrese Codigo IATA: ")
                            
                            wl_conf = True
                            while wl_conf == True :
                                cleanScreen()
                                print("...CONFIRMAR CODIGO IATA...")
                                print("\nCodigo IATA: ", input_edit)
                                
                                conf = input('\n¿Desea Confirmar Cambio? Si "S" - No "N": ')
                                conf = conf.upper()
                                if conf == "S" :
                                    aerolineas_mtz[cod_aero][2] = input_edit
                                    wl_conf = False
                                    edit = False
                                elif conf == "N" :
                                    input_edit = ""
                                    wl_conf = False
                                    edit = False
                                else :
                                    print(f"{amarillo}{rojo} Ingrese Opción Valida. {reset}")
                                    pausa()
                                
                        elif opcion == 3 : # Descripción Aerolinea
                            print("Descripción Actual: ", aerolineas_mtz[cod_aero][3]) #Descripción
                            input_edit = input("\nIngrese Descripción: ")
                            
                            wl_conf = True
                            while wl_conf == True :
                                cleanScreen()
                                print("..CONFIRMAR DESCRIPCIÓN...")
                                print("\nDescripción: ", input_edit)
                                
                                conf = input('\n¿Desea Confirmar Cambio? Si "S" - No "N": ')
                                conf = conf.upper()
                                if conf == "S" :
                                    aerolineas_mtz[cod_aero][3] = input_edit
                                    wl_conf = False
                                    edit = False
                                elif conf == "N" :
                                    input_edit = ""
                                    wl_conf = False
                                    edit = False
                                else :
                                    print(f"{amarillo}{rojo}Ingrese Opción Valida. {reset}")
                                    pausa()

                        elif opcion == 4 : # Codigo País
                            print("Codigo Pais Actual: ", aerolineas_mtz[cod_aero][4]) # Codigo Pais
                            input_edit = input("\nIngrese Codigo País: ")
                            
                            wl_conf = True
                            while wl_conf == True :
                                cleanScreen()
                                print("..CONFIRMAR CODIGO PAÍS...")
                                print("\Codigo Pais: ", input_edit)
                                
                                conf = input('\n¿Desea Confirmar Cambio? Si "S" - No "N": ')
                                conf = conf.upper()
                                if conf == "S" :
                                    aerolineas_mtz[cod_aero][4] = input_edit
                                    wl_conf = False
                                    edit = False
                                elif conf == "N" :
                                    input_edit = ""
                                    wl_conf = False
                                    edit = False
                                else :
                                    print(f"{amarillo}{rojo}Ingrese Opción Valida. {reset}")
                                    pausa()
                                    
                        else : # Cancelar
                            input_edit = ""
                            opcion = 0
                            edit = False
                            mod_aerolinea = False
                            cod_aero = 9999
                            
                    else :
                        print(f"{amarillo}{rojo} Ingrese opción Valida.{reset}")
                        pausa()

            else :
                existe = False
        
        if existe == False :
            if flag_existe == False :
                    print(f"{amarillo}{rojo}\n Codigo no encontrado {reset}")
                    pausa()

        wl = True
        while wl == True :
            cleanScreen()
            salir = input('\nModificar otra Aerolinea? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                if salir == "N" :
                    mod_aerolinea = False
                    wl = False
                else :
                    mod_aerolinea = True
                    wl = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()

def gestionAerolineas():
    cleanScreen()
        
    banderaGestionAerolinea = True
    while banderaGestionAerolinea == True :  # seccion Crear Aerolinea
    
        menuGestionAerolineas()

        pre_mgaopcion = input("\nSeleccione una opción: ")
        mgaopcion = ""

        if pre_mgaopcion == "a" or pre_mgaopcion == "b" or pre_mgaopcion == "c" or pre_mgaopcion == "d":
            mgaopcion = pre_mgaopcion

            if mgaopcion == "a":
                crearAerolinea()
            elif mgaopcion == "b":
                modificarAerolinea()
            elif mgaopcion == "c":
                enConstruccion()  #Eliminar Aerolinea
            if mgaopcion == "d":
                banderaGestionAerolinea = False
        else :
            cleanScreen()
            print(f"{reset}{rojo}\n Ingrese un valor entre a y d\n {reset}")
            pausa()

def gestionPromociones():
    enConstruccion()
    
def editarNovedad():
    cleanScreen()
    global nov_cod, nov_tex, nov_fec_public, nov_fec_expira

    editar = True
    
    while editar :
        
        pre_codEditar = input("\nIngrese codigo de Novedad: ")
        pre_codEditar = int(pre_codEditar)
        long_nov_cod = len(nov_cod)

        cleanScreen()
        for i in range (long_nov_cod) :
            if pre_codEditar == nov_cod[i] :
                indice = i
                print("\nCodigo Novedad: ", nov_cod[indice],
                      "\nNovedad: ", nov_tex[indice],
                      "\nFecha Publicación: ", nov_fec_public[indice],
                      "   Fecha Expiración: ", nov_fec_expira[indice])
                
                txt_new = input("\nIngrese Texto nuevo de Novedad: ")

                cleanScreen()
                mod_date_end = input("\nDesea modificar fecha de Expiración: S - si, N - No ")
                mod_date_end = mod_date_end.upper()
                if mod_date_end == "S" or mod_date_end == "N" :
                    if mod_date_end == "S" :
                        cleanScreen()
                        date_end_new = input("\nIngrese nueva fecha de Expiracion de Novedad en fotmato (AAAA-MM-DD): ")
                    elif mod_date_end == "N" :
                        date_end_new = nov_fec_expira[indice]
                    else :
                        print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                        pausa()

                datenew = datetime.today().strftime('%Y-%m-%d')
                existente = True
                break
            else : 
                existente = False
            
        if existente == False :
            print(f"{reset}{rojo}\n Codigo no encontrado. \n {reset}")
            pausa()

        cleanScreen()
        print("\nCodigo Novedad: ", nov_cod[indice])
        print("Novedad: ", txt_new)
        print("Fecha Modificación: ", datenew,
              "     Fecha Expiración: ", date_end_new)

        wl_conf_edit = True
        while wl_conf_edit == True :
            confirm_edit = input("\nDesea confirmar cambios: S - si, N - No ")
            confirm_edit = confirm_edit.upper()
        
            if confirm_edit == "S" or confirm_edit == "N" :
                wl_conf_edit = False
                if confirm_edit == "S" :
                    nov_tex[indice] = txt_new[:200]
                    nov_fec_public[indice] = datenew[:10]
                    nov_fec_expira[indice] = date_end_new[:10]
            else : 
                opcionValida()

        wl_seguir = True
        while wl_seguir == True :
            cleanScreen()
            seguirEdit = input("\nDesea editar otra Novedad: S - si, N - No ")
            seguirEdit = seguirEdit.upper()
            
            if seguirEdit == "S" or seguirEdit == "N" :
                wl_seguir = False
                if seguirEdit == "S" :
                    editar = True
                else :
                    editar = False
            else : 
                opcionValida()

def VerNovedades() :
    global nov_cod, nov_tex, nov_fec_public, nov_fec_expira

    novedades = True

    while novedades == True :

        cleanScreen()
        
        wl_nov = True
        while wl_nov == True :
            cant = input('\nVer Novedad "N" - Ver lista de Novedades "L": ')
            cant = cant.upper()
            
            if cant == "N" or cant == "L" :
                if cant == "N" :
                    wl_nov = False
                    cleanScreen()
                    id_nov = input("\nIngrese Codigo de Novedad: ")
                    id_nov = int(id_nov)
                    id_nov = id_nov - 1
                    cant = ""

                    cleanScreen()
                    print("\nCodigo Novedad: ", nov_cod[id_nov],
                          "\nNovedad: ", nov_tex[id_nov],
                              "\nFecha Publicación: ", nov_fec_public[id_nov],
                              "   Fecha Expiración: ", nov_fec_expira[id_nov])
                    pausa()
                elif cant == "L" :
                    wl_nov = False
                    cleanScreen()
                    long_nov = len(nov_cod)
                    cant = ""
                    enConstruccion()

                    #for i in range(long_nov) :
                    #    print(f"{amarillo}{rojo}\nListado de novedades - FALTA HACER{reset}")
                    
                else :
                    print(f"{amarillo}{rojo}\n Ingrese Opción Valida. \n {reset}")
                    pausa()                
            else :
                print(f"{amarillo}{rojo}\n Ingrese Opción Valida. \n {reset}")
                pausa()
        
            cleanScreen()
            salir = ""
            salir = input('\nNueva Busqueda "N" - Salir "S": ')
            salir = salir.upper()

        wl_salir = True
        while wl_salir == True :
            if salir == "S" or salir == "N" :
                if salir == "S" :
                    novedades = False
                    wl_salir = False
                else :
                    novedades = True
                    wl_salir = False
            else :
                print(f"{amarillo}{rojo}\n Ingrese Opción Valida\n {reset}")
                pausa()

def gestionNovedades():
    
    banderamenuNovedades = True
    
    while banderamenuNovedades == True :  # seccion Crear menuNovedades
    
        menuGestionNovedades()

        pre_mgnopcion = input("\nSeleccione una opción: ")
        mgnopcion = ""

        if pre_mgnopcion == "a" or pre_mgnopcion == "b" or pre_mgnopcion == "c" or pre_mgnopcion == "d" or pre_mgnopcion == "e" :
            mgnopcion = pre_mgnopcion

            if mgnopcion == "a":  #Alta de Novedad
                enConstruccion()
            elif mgnopcion == "b":   #Editar Novedad
                editarNovedad()
            elif mgnopcion == "c":   #Eliminar Novedad
                enConstruccion()
            elif mgnopcion == "d":   #Ver Novedades
                VerNovedades()
            elif mgnopcion == "e":  #Salir
                banderamenuNovedades = False
        else:
            print(f"{reset}{rojo}\n Ingrese un valor entre a y e\n {reset}")
            pausa()

def gestionReportes():
    enConstruccion()
    
def gestiondeReportesCeo() :
    enConstruccion()

def gestiondePromocionesCeo() :
    enConstruccion()

def accion_admin(id_user) :
    cleanScreen()
    
    loggueado = True  # confirmacion de logueo a bandera
    
    while loggueado != False:
        
        menuAdministrador()
        
        validar = True
        
        while validar != False :
            opcion = 0
            pre_opcion = input("\nSeleccione una opción: ")
            pre_opcion = int(pre_opcion)
                       
            if  pre_opcion <= 5 and pre_opcion >= 1 :  # Verifico que el valor ingresado corresponde a lo solicitado
                opcion = pre_opcion
                banderaMenuAdministrador = True
                validar = False
            else:
                print("Ingrese un valor entre 1 y 5\n")
                pre_opcion = input("Seleccione una opción: ")
                pre_opcion = int(pre_opcion)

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
#######################################################################################################################################
def crearVuelo() :
    global vuelos_mtz, aerolineas_mtz, preciosvuelos
    
    wl_crear_fly = True
    while wl_crear_fly == True :
        cleanScreen()
        
        # cod Vuelos
        i = 0
        flag_vacio = False
        while flag_vacio != True :
            if vuelos_mtz[i][0] == "" :
                codVuelo = i
                flag_vacio = True
            else :
                i = i + 1
###########################################################################################################################################
#    esto hay que modificar para cumplir con requerimientos

        # cod Aerolinea
        i = 0
        flag_vacio = False
        print("{:<5} {:<35}".format("Cod:", "Aerolinea:"))
        print("========================================")
        
        while flag_vacio != True :
            if aerolineas_mtz[i][0] != "" :
                cod = aerolineas_mtz[i][0]
                name = aerolineas_mtz[i][1]
                codMax = i
                print("{:<5} {:<35}".format(cod, name))
                i = i + 1
            else :
                flag_vacio = True
        
        wl_codAero = True
        while wl_codAero == True :
            codAero = input("\nIngrese Codigo Aerolinea: ")
            codAero = int(codAero)
            
            # esto validar por funcion buscarAerolinea()   lo pide por requerimiento
            if codAero <= codMax :
                wl_codAero = False
            else :
                opcionValida()
                
 #    hasta acá hay que modificar para cumplir con requerimientos               
#########################################################################################################################################
        wl_origen_v = True    # origen de vuelo
        while wl_origen_v == True :
            cleanScreen()
            origenVuelo = input("\nIngrese Origen: ") # origenVuelo (string[:50])
            long_origen = len(origenVuelo)
            
            if long_origen >= 50 :
                wl_largo = True
                while wl_largo == True :
                    cleanScreen()
                    print("\nOrigen Ingresado excede el limite de 50 caracteres.\n")
                    opc = input('Cortar "C" - Ingresar Nuevo Origen "N": ')
                    opc = opc.upper()
                    
                    if opc == "C" or opc == "N" :
                        if opc == "C" :
                            origenVuelo = origenVuelo[:50]
                            wl_largo = False
                            wl_origen_v = False
                            
                        else :
                            wl_largo = False
                    else :
                        opcionValida()
            else :
                wl_origen_v = False

        wl_destino_v = True
        while wl_destino_v == True :
            cleanScreen()
            destinoVuelo = input("\nIngrese Destino: ") # destinoVuelo (string[:50])
            long_destino = len(destinoVuelo)
            
            if long_destino >= 50 :
                wl_largo = True
                while wl_largo == True :
                    cleanScreen()
                    print("\nDestino Ingresado excede el limite de 50 caracteres.\n")
                    opc = input('Cortar "C" - Ingresar Nuevo Destino "N": ')
                    opc = opc.upper()
                    
                    if opc == "C" or opc == "N" :
                        if opc == "C" :
                            origenVuelo = origenVuelo[:50]
                            wl_largo = False
                        else :
                            wl_largo = False
                    else :
                        opcionValida()
            else :
                wl_destino_v = False

        wl_fecha_salida_v = True
        while wl_fecha_salida_v == True :
            cleanScreen()
            fec_salida_Vuelo = input("\nIngrese Fecha de Salida (DD-MM-AAAA): ") # fechaVueloSalida (string[:10])
            long_fec_salida = len(fec_salida_Vuelo)
            
            if long_fec_salida != 10 :
                cleanScreen()
                print("\nFecha Ingresada no corresponde con el formato DD-MM-AAAA.\n")
                pausa()
            else :
                wl_fecha_salida_v = False

        wl_hora_vuelo = True
        while wl_hora_vuelo == True :
            cleanScreen()
            hora_Vuelo = input("\nIngrese Hora de vuelo (HH:MM): ") # horaSalidaVuelo (string[:5])
            long_hora = len(hora_Vuelo)
            
            if long_hora != 5 :
                cleanScreen()
                print("\nHora Ingresada no corresponde con el formato HH:MM.\n")
                pausa()
            else :
                wl_hora_vuelo = False

        cleanScreen()
        precio_Vuelo = input("\nIngrese Precio de vuelo: $ ") # precioVuelo (decimal)
        precio_Vuelo = float(precio_Vuelo)
        
        cleanScreen()
        wl_asientos_disp = True
        while wl_asientos_disp == True : # asientosDisponibles (int)
            cleanScreen()
            confirmar = input('\nConfirmar 240 Asientos: Si "S" - No "N": ') 
            confirmar = confirmar.upper()
            
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    cant_asientos = 240
                    wl_asientos_disp = False
                else :
                    print("Solo se admiten 240 asientos.")
                    pausa()
            else :
                opcionValida()

        wl_conf_datos = True
        while wl_conf_datos == True :
            cleanScreen()
            
            print("\n ... CREAR VUELO ... ")
            print("\nCodigo de Vuelo: ", codVuelo)
            print("Aerolinea: ", aerolineas_mtz[codAero][1])
            print("Origen: ",origenVuelo) # 
            print("Destino: ",destinoVuelo) #
            print("Fecha de salida: ",fec_salida_Vuelo)
            print("Hora de salida: ",hora_Vuelo)
            print("Precio Boleto: $",precio_Vuelo)
            print("Cantidad de Asientos Disponibles: ",cant_asientos)
            
            confirmar = input("\n¿Desea confirmar nuevo vuelo? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    cleanScreen()
                    codVuelo = int(codVuelo)
                    vuelos_mtz[codVuelo][0] = codAero
                    vuelos_mtz[codVuelo][1] = origenVuelo
                    vuelos_mtz[codVuelo][2] = destinoVuelo
                    vuelos_mtz[codVuelo][3] = fec_salida_Vuelo
                    vuelos_mtz[codVuelo][4] = hora_Vuelo
                    vuelos_mtz[codVuelo][5] = "A"

                    preciosvuelos[codVuelo] = precio_Vuelo
                    
                    wl_conf_datos = False
                else :
                    origenVuelo = ""
                    destinoVuelo = ""
                    fec_salida_Vuelo = ""
                    hora_Vuelo = ""
                    precio_Vuelo = 0
                    wl_conf_datos = False
                    pausa()
            else : 
                opcionValida()

        wl_seguir = True
        while wl_seguir == True :
            cleanScreen()
            seguir = input('\n¿Desea crear nuevo vuelo? "S" - si, "N" - No: ')
            seguir = seguir.upper()
        
            if seguir == "S" or seguir == "N":
                wl_seguir = False
                if seguir == "S" :
                    wl_crear_fly = True
                else :
                    #ListarVuelosAerolineas()
                    pausa()
                    wl_crear_fly = False
            else : 
                opcionValida()
#######################################################################################################################################
def mostrarvuelos() :
    global vuelos_mtz, aerolineas_mtz, preciosvuelos

    cleanScreen()
    print("{:<4} {:<25} {:<15} {:<15} {:<10} {:<5} {:<8}".format("Cod:", "Aerolinea:","Origen:","Destino:","Fecha:","Hora:","Precio:"))
    print("==================================================================================")
    
    i = 0
    flag_vacio = False
    while flag_vacio != True :
        if vuelos_mtz[i][0] != "" and vuelos_mtz[i][5] == "A" :
            codvuelo = i
            codname = vuelos_mtz[i][0] #codigo de nombre de aerolinea
            name = aerolineas_mtz[codname][1] # Guardo nombre de Aerolinea en Variable
            name = name[:35] # corto a un maximo de 35 caracteres el nombre de la aerolinea
            origen = vuelos_mtz[i][1] # Origen del Vuelo
            destino = vuelos_mtz[i][2]
            fecha = vuelos_mtz[i][3]
            hora = vuelos_mtz[i][4]
            precio = preciosvuelos[i]
        #   precio = str("$ " + precio)
            codMax = i
            print("{:<4} {:<35} {:<15} {:<15} {:<10} {:<5} {:<8}".format(codvuelo, name, origen, destino, fecha, hora, precio))
            i = i + 1
        else :
            flag_vacio = True
    
    return(codMax)

def mostrarvuelo(id) :
    global vuelos_mtz, aerolineas_mtz, preciosvuelos

    cleanScreen()
    print("{:<4} {:<25} {:<15} {:<15} {:<10} {:<5} {:<8}".format("Cod:", "Aerolinea:","Origen:","Destino:","Fecha:","Hora:","Precio:"))
    print("==================================================================================")
    
    codvuelo = id
    codname = vuelos_mtz[id][0] #codigo de nombre de aerolinea
    name = aerolineas_mtz[codname][1] # Guardo nombre de Aerolinea en Variable
    name = name[:35] # corto a un maximo de 35 caracteres el nombre de la aerolinea
    origen = vuelos_mtz[id][1] # Origen del Vuelo
    destino = vuelos_mtz[id][2]
    fecha = vuelos_mtz[id][3]
    hora = vuelos_mtz[id][4]
    precio = preciosvuelos[id]
    print("{:<4} {:<35} {:<15} {:<15} {:<10} {:<5} {:<8}".format(codvuelo, name, origen, destino, fecha, hora, precio))

def buscarVuelo(id) :
    global vuelos_mtz
    
    if vuelos_mtz[id][0] != "":
        output = True
    else :
        output = False
    return(output)

def ListarVuelosAerolineas() :
    global vuelos_mtz, aerolineas_mtz
    
    cleanScreen()
    
    ar_cantFly = [0, 0, 0, 0, 0]
    ar_name = [0, 1, 2, 3, 4]
    
    # Carga de Datos
    for i in range(20) :
        aero = vuelos_mtz[i][0] #codigo de nombre de aerolinea

        if aero == 0 :
            ar_cantFly[0] = ar_cantFly[0] + 1
        elif aero == 1 :
            ar_cantFly[1] = ar_cantFly[1] + 1
        elif aero == 2 :
            ar_cantFly[2] = ar_cantFly[2] + 1
        elif aero == 3 :
            ar_cantFly[3] = ar_cantFly[3] + 1
        elif aero == 4 :
            ar_cantFly[4] = ar_cantFly[4] + 1
    
    # Los Organizo
    tam=5
    for i in range(0, tam-1) :
        for j in range(i+1, tam) :
            if ar_cantFly[i] < ar_cantFly[j] :
                auxVal = ar_cantFly[i]
                auxName = ar_name[i]
                
                ar_cantFly[i] = ar_cantFly[j]
                ar_name[i] = ar_name[j]
                
                ar_cantFly[j] = auxVal
                ar_name[j] = auxName

    # Calculos Auxiliares
    activesfly = 0
    max = ar_name[0]
    nameMax = aerolineas_mtz[max][1]
    min = ar_name[5]
    nameMin = aerolineas_mtz[min][5]
    
    for i in range(tam) :
        activesfly = activesfly + ar_cantFly[i]
        
    # Los Muestro
    print("==================================================================================")
    print("REPORTE DE VUELOS VIGENTES POR AEROLÍNEA")
    print("==================================================================================")
    print("{:<10} {:<25} {:<15}".format("POSICIÓN", "AEROLÍNEA","CANTIDAD DE VUELOS"))
    print("------------------------------------------------------------------------------------------------------")
    
    for i in range(tam) :
        cod = i
        aerolinea = ar_name[i]
        cantFly = ar_cantFly[i]
        print("{:<10} {:<25} {:<15}".format(cod, aerolinea, cantFly))
        
    print("------------------------------------------------------------------------------------------------------")
    print("TOTAL DE VUELOS VIGENTES: ", activesfly, ".")
    print("Aerolínea con MAYOR cantidad de vuelos: ", nameMax, " (", ar_cantFly[0], ").")
    print("Aerolínea con MENOR cantidad de vuelos: ", nameMin, " (", ar_cantFly[5], ").")

def listarAerolineas() :
    global aerolineas_mtz
    
    cleanScreen()
    
    print("{:<4} {:<25} {:<15} {:<15} {:<10}".format("Cod:", "Aerolinea:","Cod IATA:","Descripción :","Cod País:"))
    print("==================================================================================")

    i = 0
    flag_vacio = False
    while flag_vacio != True :
        if aerolineas_mtz[i][0] != "" :
            cod = aerolineas_mtz[i][0] #codigo de Aerolinea
            name = aerolineas_mtz[i][1] # Nombre de Aerolinea
            iata = aerolineas_mtz[i][2] # Codigo Iata
            descrip = aerolineas_mtz[i][3] # Descripcion
            pais = aerolineas_mtz[i][4] # Codigo País
            
            print("{:<4} {:<35} {:<15} {:<15} {:<10}".format(cod, name, iata, descrip, pais))
            i = i + 1
        else :
            flag_vacio = True

def buscarAerolinea(id) : # Se va a pasar cod de Aerolinea por parametro
    global aerolineas_mtz
    
    if aerolineas_mtz[id][1] != "":
        output = True
    else :
        output = False
    return(output)

def modAerolinea_inFly(id) :
    global vuelos_mtz, aerolineas_mtz
    
    wl_aero = True
    while wl_aero == True :
        
        cleanScreen()
        print(" ...MODIFICAR VUELO... ")
        print("Aerolinea actual: ", aerolineas_mtz[id][1] )
    
        aero = input("\nIngrese codigo de Aerolinea: ")
        aero = int(aero)
        
        existe = buscarAerolinea(aero)
        
        if existe == True :
            wl_conf = True
            while wl_conf == True :
                conf = input("\n¿Desea Confirmar Aerolinea Nueva? S - N: ")
                conf = conf.upper()
                
                if conf == "S" or conf == "N" :
                    wl_conf = False
                    if conf == "S" :
                        vuelos_mtz[id][0] = aero
                        wl_aero = False
                    else :
                        wl_aero = False
                else :
                    opcionValida()        
        else :
            opcionValida()

            wl = True
            while wl == True :
                op = input('Ingrese "C" para corregir, "S" para Salir')
                op = op.upper()
            
                if op == "C" or op == "S" :
                    wl = False
                    if op == "S" :
                        wl_aero = False
                else :
                    opcionValida()

def mod_inFly(id,col) :
    global vuelos_mtz
    
    wl_mod = True
    while wl_mod == True :
        cleanScreen()
        print(" ...MODIFICAR VUELO... ")
        print("Actual: ", vuelos_mtz[id][col])
    
        dato = input("\nNuevo: ")
        
        wl_conf = True
        while wl_conf == True :
            conf = input("\n¿Desea Confirmar cambio? S - N: ")
            conf = conf.upper()
            
            if conf == "S" or conf == "N" :
                wl_conf = False
                if conf == "S" :
                    vuelos_mtz[id][col] = dato
                    wl_mod = False
            else :
                opcionValida()
                wl = True
                while wl == True :
                    op = input('Ingrese "C" para corregir, "S" para Salir')
                    op = op.upper()
            
                    if op == "C" or op == "S" :
                        wl = False
                        if op == "S" :
                            wl_mod = False
                            wl_conf = False
                    else :
                        opcionValida()       

def modPrecio_inFly(id) :
    global preciosvuelos
    
    wl_mod = True
    while wl_mod == True :
        
        cleanScreen()
        print(" ...MODIFICAR VUELO... ")
        print("Actual: ", preciosvuelos[id])
    
        dato = input("\nNuevo: ")
        
        wl_conf = True
        while wl_conf == True :
            conf = input("\n¿Desea Confirmar cambio? S - N: ")
            conf = conf.upper()
            
            if conf == "S" or conf == "N" :
                wl_conf = False
                if conf == "S" :
                    preciosvuelos[id] = dato
            else :
                opcionValida()
                wl = True
                while wl == True :
                    op = input('Ingrese "C" para corregir, "S" para Salir')
                    op = op.upper()
            
                    if op == "C" or op == "S" :
                        wl = False
                        if op == "S" :
                            wl_conf = False
                            wl_mod = False
                    else :
                        opcionValida()   

def modificarVuelo() :
    global vuelos_mtz, aerolineas_mtz, preciosvuelos
    
    wl_mod_fly = True
    wl_codFly = True
    wl_edit = True
    wl_input_Fly = True
    while wl_mod_fly == True :

        while wl_codFly == True :
            cleanScreen()

            wl_vervuelos = True
            while wl_vervuelos == True :
                verFly = input("Desea ver lista de Vuelos? S - N : ")
                verFly = verFly.upper()
                if verFly == "S" or verFly == "N" :
                    wl_vervuelos = False
                    if verFly == "S" :
                        codMax = mostrarvuelos()
                else :
                    opcionValida()

            while wl_input_Fly == True :
                codFly = input("\nIngrese Codigo de Vuelo: ")
                codFly = int(codFly)
                existe = buscarVuelo(codFly)

                if existe == True :
                    wl_input_Fly = False
                    wl_codFly = False
                else :
                    opcionValida()
                    wl_input_Fly = False
      
        while wl_edit == True :
            cleanScreen()
            mostrarvuelo(codFly)
            print()
            print("1 - Modificar Aerolinea")
            print("2 - Modificar Origen")
            print("3 - Modificar Destino")
            print("4 - Modificar Fecha")
            print("5 - Modificar Hora")
            print("6 - Modificar Precio")
            print("7 - Volver")
            
            wl_validar_input = True
            while wl_validar_input == True :
                opc = input("\nIngrese Opción: ")
                opc = int(opc)
                
                if opc >= 1 and opc <= 7 :
                    wl_validar_input = False
                    wl_edit = False
                    if opc == 1 :     #  Modificar Aerolinea
                        modAerolinea_inFly(codFly)
                    elif opc == 2 :   #  Modificar Origen
                        mod_inFly(codFly, 1)
                    elif opc == 3 :   #  Modificar Destino
                        mod_inFly(codFly, 2)
                    elif opc == 4 :   #  Modificar Fecha
                        mod_inFly(codFly, 3)
                    elif opc == 5 :   #  Modificar Hora
                        mod_inFly(codFly, 4)
                    elif opc == 6 :   #  Modificar Precio
                        modPrecio_inFly(codFly)
                else :
                    opcionValida()

        wl_cierre = True
        while wl_cierre == True :
            cierre = input('Ingrese "M" para Continuar Modificando, "S" para salir de Modificar Vuelo : ')
            cierre = cierre.upper()
        
            if cierre == "M" or cierre == "S" :
                wl_cierre = False
                if cierre == "M" :
                    wl_mod_fly = True
                    wl_codFly = True
                    wl_edit = True
                    wl_input_Fly = True
                if cierre == "S" :
                    wl_mod_fly = False
            else :
                opcionValida()

def eliminarVuelo() :
    
    wl_del_fly = True
    while wl_del_fly == True :
        
        wl_coderase = True
        while wl_coderase == True :
            codMax = mostrarvuelos()
            cod_erase = input("\nIngrese Codigo Vuelo: ")
            cod_erase = int(cod_erase)
        
            if cod_erase <= codMax :
                wl_coderase = False
            else :
                opcionValida()
        
        #confirmar Aerolinea a borrar 
        wl_conf_del = True
        while wl_conf_del == True :
            mostrarvuelo(cod_erase)
            conf = input("\nDesea Eliminar Vuelo: S - si, N - No ")
            conf = conf.upper()
            
            if conf == "S" or conf == "N" :
                wl_conf_del = False
                if conf == "S" :
                    vuelos_mtz[cod_erase][5] = "B"
            else :
                opcionValida()

        wl_seguir = True
        while wl_seguir == True :
            cleanScreen()
            seguirErase = input("\nDesea Eliminar Otro Vuelo: S - si, N - No ")
            seguirErase = seguirErase.upper()
            
            if seguirErase == "S" or seguirErase == "N" :
                wl_seguir = False
                if seguirErase == "S" :
                    wl_del_fly = True
                elif seguirErase == "N":
                    wl_del_fly = False
            else : 
                opcionValida()

def gestiondevuelosCeo() :
    
    wl_gest_fly = True
    while wl_gest_fly == True :
        menu_gestion_de_vuelos()
        
        opcion = input("\nSeleccione una opción: ") 
        opcion = opcion.upper()
        
        if opcion == "A" or opcion == "B" or opcion == "C" or opcion == "D" :
            if opcion == "A" :
                crearVuelo()
            elif opcion == "B" :
                modificarVuelo()
            elif opcion == "C" :
                eliminarVuelo()
            else :
                wl_gest_fly = False
        else :
            opcionValida()
    
def accion_ceo(id) :
    wl_ceo = True
    while wl_ceo == True :
        menu_ceo()
        
        opcion = input("\nSeleccione una opción: ")
                
        if opcion == "1" or opcion == "2" or opcion == "3" or opcion == "4" :
            opcion = int(opcion)
            if opcion == 1 : # Gestion de Vuelos
                gestiondevuelosCeo()
            elif opcion == 2 : # Gestion de Promociones
                gestiondePromocionesCeo()
            elif opcion == 3 : # Reportes
                gestiondeReportesCeo()
            else :
                wl_ceo = False # Volver
        else :
            opcionValida()

def gestionReservas(id) :
    
    #SUBMENU de pasajeros
    # mestra submenu y pide opcion de accion
    # que no llevcan a ningun lado por estar en construccion

    wl_gest_reserv = True
    while wl_gest_reserv == True :
        cleanScreen()
        menu_gestion_reservas() # a b c
        
        opcion = input("\nSeleccione una opción: ")
        opcion = opcion.upper()
        
        if opcion == "A" or opcion == "B" or opcion == "C":
            if opcion == "A" : # a. Consultar Reservas
                enConstruccion()
            elif opcion == "B" : # b. Cancelar/Confirmar Reservas
                enConstruccion()
            else: # c. Volver
                wl_gest_reserv = False
        else :
            opcionValida()

def conf_date(date) :
    
    # funcion de confirmacion de fecha, devuelve un booleano TRUE o FALSE
    
    # verifica que los dias ingresados correspondan con el mes ingresado
    
    dia = date[:2]
    dia = int(dia)
    mes = date[-7:5]
    mes = int(mes)
    anio = date[-4:10]
    anio = int(anio)
    
    if anio > 999 :
        if mes >= 1 and mes <= 12 :
            if mes == 2 :
                if dia >= 1 and dia <= 29 :
                    resultado = True
                else:
                    resultado = False
            elif mes == 4 or mes == 6 or mes == 9 or mes == 11 :
                if dia >= 1 and dia <= 30 :
                    resultado = True
                else :
                    resultado = False
            else :
                if dia >= 1 and dia <= 31 :
                    resultado = True
                else :
                    resultado = False
        else :
            rtesultado = False
    else :
        resultado = False

    return(resultado)

def inv_date(date) :
    
    #esta funcion sirve para invertir la fecha, pasarla de DD-MM-AAAA a AAAAMMDD
    # devuelve un entero de 8 caracteres en formato AAAAMMDD
    
    dia = date[:2]
    mes = date[-7:5]
    anio = date[-4:10]
    dateInv = anio + mes + dia
    dateInv = int(dateInv)
    return(dateInv)

def fechaHoy() :
    
    # FechaHoy trae de sistema la fecha y hora
    # la corta en año mes y dia
    # suma los string, y los devuelve como entero numerico de 8 caracteres
    # organizados en el formato Año Mes Dia AAAAMMDD
    # para su comparacion 
    
    # la funcion devuelve un entero de 8 caracteres
    
    hoy=datetime.today()
    hoy=datetime.today().strftime('%d-%m-%Y')
    
    dia = hoy[:2]
    mes = hoy[-7:5]
    anio = hoy[-4:10]
    fechahoy = anio + mes + dia
    fechahoy = int(fechahoy)
    return(fechahoy)

def buscarVuelos(id) :
    
    #buscar vuelos lo que hace es listar los vuelos disponibles 
    # comparando Fecha de salida sea mayor a la de hoy y que el vuelo este activo
    
    global  vuelos_mtz, aerolineas_mtz, preciosvuelos
    
    wl_buscarVuelos = True
    while wl_buscarVuelos == True :
        
        wl_date = True
        while wl_date == True :
            cleanScreen()
            print(" ...MENU BUSCAR VUELOS... ")
            print("\nLa fecha debe ingresarse en formato DD-MM-AAAA")
            date = input("\nIngrese Fecha de Salida: ")
            long_date = len(date)
            cleanScreen()
            
            if long_date == 10:
                c_date = conf_date(date)
                if c_date == True :
                    print("========================================================================================================")
                    print("                         LISTADO DE VUELOS DISPONIBLES EN EL SISTEMA")
                    print("========================================================================================================")
                    print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<6} {:<6}".format("CÓDIGO", "AEROLÍNEA","ORIGEN","DESTINO", "FECHA", "HORA", "PRECIO"))
                    print("vuelo")
                    print("----------------------------------------------------------------------------------------------------------------")
                    
                    
                    #Este primer bucle while es para confirmar que hay algun vuelo, en caso de que no exista ningun vuelo cargado
                    c = 0
                    wl = True
                    while wl == True :
                        if vuelos_mtz[c][0] != "" :
                            tam = c
                        else :
                            wl = False
                        
                        c = c + 1
                    
                    fec_sal_inv = inv_date(date)
                    fec_hoy = fechaHoy()
                    totalFly = 0
                    
                    for i in range(tam) :
                        if vuelos_mtz[i][5] == "A" and fec_sal_inv >= fec_hoy :
                            cod = i
                            nom = vuelos_mtz[i][0]
                            aerolinea = aerolineas_mtz[nom][1]
                            origen = vuelos_mtz[i][1]
                            destino = vuelos_mtz[i][2]
                            fecha = vuelos_mtz[i][3]
                            hora = vuelos_mtz[i][4]
                            precio = preciosvuelos[i]
                            print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<6} {:<6}".format(cod, aerolinea, origen, destino, fecha, hora, precio))
                            totalFly = totalFly +1

                    print("-----------------------------------------------------------------------------------------------------------------")
                    print("Total de vuelos: ", totalFly)  
                    pausa()
                    wl_date = False
                    wl_buscarVuelos = False 
                else :
                    opcionValida()
            else :
                opcionValida()
########################################################################################################################################
def buscarAsientos(id) :
    
    # Aca es donde quedamos sin alcanzar a imprimir la matriz de asientos
    
    # pregunto si quiere ver los vuelos, en caso de que ingrese una opcion correcta y sea positiva imprimo los vuelos disponibles
    
    # Aca los vuelos que muestra son la totalidad de los cargados desde el dia de hoy en adelante y activos
    # tienen que cumplir esas 2 condiciones para que el vuelko se imprima en pantalla

    global  vuelos_mtz, aerolineas_mtz, preciosvuelos
    
    wl_buscarAsientos = True
    while wl_buscarAsientos == True :
        
        wl_cod_Fly = True
        while wl_cod_Fly == True :

            cleanScreen()
            
            if conf_cod_Fly == True :
                ver_Fly = input('Desea Ver Vuelos Disponibles: "S" - "N": ')
                if ver_Fly == "S"  or ver_Fly == "N":
                    conf_cod_Fly = False
                    if ver_Fly == "S" :
                        print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<6} {:<6}".format("CÓDIGO", "AEROLÍNEA","ORIGEN","DESTINO", "FECHA", "HORA", "PRECIO"))
                        print("vuelo")
                        print("----------------------------------------------------------------------------------------------------------------")
                    
                        c = 0
                        wl = True
                        while wl == True :
                            if vuelos_mtz[c][0] != "" :
                                tam = c
                            else :
                                wl = False
                        
                            c = c + 1
                    
                        fec_hoy = fechaHoy()
                        # funcion fecha hoy lo que hace es traer de sistema la fecha,
                        # cortarla y ordenarla en un solo numero de 8 caracteres
                        # con el formato Año Mes Dia  AAAAMMDD
                        # facilitando la comparacion entre fechas

                        for i in range(tam) :
                            fec_salida = vuelos_mtz[i][3]
                            fec_salida = int(fec_salida)
                            if vuelos_mtz[i][5] == "A" and fec_salida >= fec_hoy :
                                cod = i
                                nom = vuelos_mtz[i][0]
                                aerolinea = aerolineas_mtz[nom][1]
                                origen = vuelos_mtz[i][1]
                                destino = vuelos_mtz[i][2]
                                fecha = vuelos_mtz[i][3]
                                hora = vuelos_mtz[i][4]
                                precio = preciosvuelos[i]
                                print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<6} {:<6}".format(cod, aerolinea, origen, destino, fecha, hora, precio))
                                
                else :
                    opcionValida()
            else :
                opcionValida()

            cleanScreen()
            cod_Fly = input("\nIngrese Codigo de Vuelo: ")
            cod_Fly = int(cod_Fly)
            conf_cod_Fly = buscarVuelo(cod_Fly)
            fec_salida = vuelos_mtz[cod_Fly][3]
            fec_salida = int(fec_salida)
            if vuelos_mtz[cod_Fly][5] == "A" and fec_salida >= fec_hoy :
            
                iniMatriz = codVuelo * 40
                finMatriz = iniMatriz + 39
########################################################################################################################################
def accion_pasajero(id) :
    
    # Accion Pasajero se dispara cuando el usuario que inicia  session tiene un rol de Usuario/Pasajero
    
    # Llamo a funcion Menu de Pasajeros, y con una entrada de datos pido la opcion a la que quiere ir
    # valido que la opcion ingresada es valida, sino vuelvo a pedir opcion
    
    
    wl_pasajero = True
    while wl_pasajero == True :
        menu_pasajero()  # 1 a 7
        
        opcion = input("\nSeleccione una opción: ")
                
        if opcion == "1" or opcion == "2" or opcion == "3" or opcion == "4" or opcion == "5" or opcion == "6" or opcion == "7" :
            opcion = int(opcion)
            if opcion == 1 :
                buscarVuelos(id)
            elif opcion == 2 :
                buscarAsientos(id)
            elif opcion == 3 : # Reservar Vuelos
                enConstruccion()
            elif opcion == 4 : # Gestionar Reservas
                gestionReservas(id)
            elif opcion == 5 : # Ver Historial de Compras
                enConstruccion()
            elif opcion == 6 : # Ver Novedades
                enConstruccion()
            else :# Cerrar Sesión
                wl_pasajero = False
        else :
            opcionValida()

def accion(id) :
    
    # Accion lo que hace es recibir por parametro el ID que devuelve la funcion de Inicio de Session
    # que basicamente es la posicion donde se encuentra el usuario,
    # con esa posicion busca el rol y llama a la funcion correspondiente
    # segun el rol que tenga el usuario que inicio session, y pasarle por parametro el ID/Posicion
    
    # Acá, se aclara que en este momento no hace nada,
    # sino que esta pensado para mas adelante registrar individualmente a cada pasaje de cada usuario
    
    global roluser_db
    
    roluser =  roluser_db[id]
    
    cleanScreen()
    if roluser == "administrador" :
        accion_admin(id) # ahora no se usa el ID, pero mas adelante si, al momento de identificar el usuario puntualmente
    elif roluser == "ceo" :
        accion_ceo(id)
    elif roluser == "usuario" :
        accion_pasajero(id)

def buscarUsuario(userdado : str) :
    
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_posicion
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    tamArchivo = os.path.getsize(archFisicoUsuarios)
    tamArchivo = int(tamArchivo)
    
    resultado = False
    
    if tamArchivo == 0 :
        resultado = False
        resp_buscarUsuario_posicion = -1
    else :
        archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
        regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
        tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivo//tamRegistro #calculo cantidad de registros
        
        for i in range (0, cantRegistros) :
            archLogicoUsuarios.seek(i*tamRegistro, 0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            
            nombreUsuario = str(regUsuarios.nombreUsuario)
            userdado = str(userdado.ljust(50," "))
            
            if nombreUsuario == userdado :
                resultado = True
                resp_buscarUsuario_posicion = i

            i = (i + 1)
            
    archLogicoUsuarios.close()
    return(resultado)

def buscarEmaildeUsuario(email) :
    
    global archLogicoUsuarios, regUsuarios, emailUsuarioExiste
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    tamArchivo = os.path.getsize(archFisicoUsuarios)
    tamArchivo = int(tamArchivo)
    
    if tamArchivo == 0 :
        emailUsuarioExiste = False
    else :
        archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
        regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
        tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivo//tamRegistro #calculo cantidad de registros

        for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
            archLogicoUsuarios.seek(i*tamRegistro, 0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            nombreUsuario = regUsuarios.nombreUsuario

    archLogicoUsuarios.close()

def format_User(usuario) :
    usuario.nombreUsuario = usuario.nombreUsuario.ljust(50," ")
    usuario.claveUsuario = usuario.claveUsuario.ljust(8," ")
    usuario.tipoUsuario = usuario.tipoUsuario.ljust(13," ")
    usuario.emailUsuario = usuario.emailUsuario.ljust(100," ")
    usuario.telefonoUsuario = usuario.telefonoUsuario.ljust(100," ")

    return(usuario)

def crearUsuario(rol) :
    global roles, rojo, verde, amarillo, reset, roles, archFisicoUsuarios, resp_buscarUsuario_posicion, resp_buscarUsuario_estado

    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    
    wl_user = True
    while wl_user == True :
        cleanScreen()
        
        username = input("\nIngrese Usuario: ")
        
        buscar = buscarUsuario(username)
        
        if buscar == False :
            wl_user = False
        else :
            if buscar == True :
                print(f"{amarillo}{rojo}El Usuario ingresado se ya encuentra registrado. {reset}")
                pausa()
            else :
                print(f"{amarillo}{rojo}Ingrese Usuario Valido{reset}")
                pausa()

    wl_pass = True
    while wl_pass == True :
        cleanScreen()
        print("\nLa contraseña debe contener entre 2 y 8 caracteres.")
        password = getpass.getpass("\nIngrese Contraseña: ")
        largo = len(password)
        
        if largo >= 2 and largo <= 8 :
            wl_pass = False
        else :
            print(f"{amarillo}{rojo}La contraseña debe contener entre 2 y 8 caracteres.{reset}")
            pausa()
    
    wl_email = True
    while wl_email == True :
        cleanScreen()
        email = input("\nIngrese E-mail: ")
        if "@" in email :
            wl_email = False
        else : 
            print(f"{amarillo}{rojo}Ingrese un Email Valido.{reset}")
            pausa()
    
    cleanScreen()
    wl_phone = True
    while wl_phone == True :
        phone = input("\nIngrese Telefono: ")
        largo = len(phone)
            
        if largo >= 10 :
            wl_phone = False

    cleanScreen()
    wl_rol = True
    while wl_rol == True:
        
        if rol == "admin" :
            tipo = roles[0]
            wl_rol = False
        else :
            print("1 - Ceo\n2 - Pasajero")
            
            try :
                rolInput = int(input("Ingrese Rol: "))
                if rolInput == 1 or rolInput == 2 :
                    tipo = roles[rolInput]
                    wl_rol= False
                else:
                    opcionValida()
            except :
                opcionValida()
    
    wl_confirmar = True
    while wl_confirmar == True :
        cleanScreen()
        print("\n... CONFIRMACIÓN DE DATOS ...")
        print("\nUsuario: ", username)
        print("Rol: ", tipo)
        print("E-mail: ", email)
        print("Telefono: ", phone)
        
        confirma = input('\nIngrese "S" para confirmar "N" para cancelar: ')
        confirma = confirma.upper()
        
        if confirma == "S" or confirma == "N" :
            if confirma == "S" :
                usuario = Usuarios()
                usuario.nombreUsuario = username
                usuario.claveUsuario = password
                usuario.tipoUsuario = tipo
                usuario.emailUsuario = email
                usuario.telefonoUsuario = phone
                usuario.estado = "A"

                usuario = format_User(usuario)
                
                archLogicoUsuarios.seek(0,2)
                pickle.dump(usuario, archLogicoUsuarios)
                archLogicoUsuarios.flush()
                wl_confirmar = False
  
            else :
                wl_confirmar = False
        else :
            opcionValida()
    
    archLogicoUsuarios.close()

def registro_usuarios() :
    tamarchivo = int(os.path.getsize(archFisicoUsuarios))

    if tamarchivo == 0 :
        crearUsuario("admin")
    else :
        crearUsuario("crear")

def iniciosesion() :
    
    # Inicio de Sesion lo que hace es mantener el bucle de 3 errores al poner la contraseña, 
    # Lo primero que hace es solicitar el Usuario y buscarlo,
    # una vez que lo encuentra activa una bandera, que inhabilita el aviso de que no encontro usuario
    # y habilita a pedir contraseña
    # al finalizar revuelve un ID, que es la posicion en la que encontro el Usuario

    global user_db, password_db, roluser_db, roles, rojo, verde, amarillo, reset
    
    t = 1
    while t <= 3 :
        cleanScreen()
        username = input("\nIngrese Usuario: ")
        
        flag_existe = False
        for i in range(10):
            if user_db[i] == username:
                indice = i
                existente = True
                flag_existe = True
                i = 10
            else :
                if flag_existe == False :
                    existente = False
                    indice = 11

        # Aviso de que no encontro al Usuario
        if existente == False :
            print(f"{reset}{rojo}\n Usuario No registrado. {reset}")
            pausa()

        # Pide contraseña
        if existente == True :
            cleanScreen()
            password = getpass.getpass("\nIngrese Contraseña: ")
            if password_db[indice] == password :
                informar = indice
                t = 3
            else :
                print(f"{reset}{rojo}\n Contraseña Incorrecta. {reset}")
                indice = 11
                pausa()
                
        t = t + 1
                
    return(informar)

def menuGestiondePromociones() :
    cleanScreen()
    print("\n... MENU GESTION DE PROMOCIONES ...")
    print("\na - Crear Promoción")
    print("b - Modificar Promoción")
    print("c - Eliminar Promoción")
    print("d - Volver")

def reportes() :
    cleanScreen()
    print("\n... MENU GESTION DE VUELOS ...")
    print("\na - Reporte de ventas de mi Aerolinea")
    print("b - Reporte de ocupación de Vuelos de mi Aerolinea")
    print("c - Volver")
#  MENUES  ===============================================================================================================================
def menuGestiondeVuelos() :
    cleanScreen()
    print("\n... MENU GESTION DE VUELOS ...")
    print("\na - Crear Vuelo")
    print("b - Modificar Vuelo")
    print("c - Eliminar Vuelo")
    print("d - Volver")

def menuAdministrador() :
    cleanScreen()
    print("\n... MENU ADMINISTRADOR ...")
    print("1-Gestión de Aerolíneas")
    print("2-Aprobar/Denegar Promociones")
    print("3-Gestión de Novedades")
    print("4-Reportes")
    print("5-Salir")

def menuGestionAerolineas() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE AEROLÍNEAS ...")
    print("a- Crear Aerolínea")
    print("b- Modificar Aerolínea")
    print("c- Eliminar Aerolínea")
    print("d- Volver")
    
def menuGestionNovedades() :
    cleanScreen()
    print ("\n... MENU: GESTIÓN DE NOVEDADES ...")
    print ("a- Alta de Novedad")
    print ("b- Editar Novedad")
    print ("c- Eliminar Novedad")
    print ("d- Ver Novedades")
    print ("e- Salir")

# SUB-MENU de Gestion de Vuelos, desde menu de CEO
def menu_gestion_de_vuelos() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE VUELOS ...")
    print("a. Crear Vuelo")
    print("b. Modificar Vuelo")
    print("c. Eliminar Vuelo")
    print("d. Volver")

# SUB-MENU de Promociones, desde menu de CEO
def menu_gestion_de_promociones() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE PROMOCIONES ...")
    print("a. Crear Promoción")
    print("b. Modificar Promoción")
    print("c. Eliminar Promoción")
    print("d. Volver")

# SUB-MENU de Reportes, desde menu de CEO
def menu_gestion_de_reportes_Ceo() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE REPORTES ...")
    print("a. Reporte de Ventas de mi Aerolínea")
    print("b. Reporte de Ocupación de Vuelos de mi Aerolínea")
    print("c. Volver")

# MANU de CEO 
def menu_ceo() :
    cleanScreen()
    print ("\n... MENU CEO ...")
    print("1 - Gestión de Vuelos")
    print("2 - Gestión de Promociones")
    print("3 - Reportes")
    print("4 - Cerrar Sesión\n")

# SUB-MENU de gestion de Reservas de menu de Pasajeros.
def menu_gestion_reservas() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE RESERVAS ...")
    print("a. Consultar Reservas")
    print("b. Cancelar/Confirmar Reservas")
    print("c. Volver")

# MENU de pasajeros
def menu_pasajero() :
    cleanScreen()
    print ("\n... MENU PASAJEROS ...")
    print("1 - Buscar Vuelos")
    print("2 - Buscar asientos")
    print("3 - Reservar Vuelos")
    print("4 - Gestionar Reservas")
    print("5 - Ver Historial de Compras")
    print("6 - Ver Novedades")
    print("7 - Cerrar Sesión\n")

# 1 Menu del sistema
def menu_inicio() :
    print(
        "\n1 - Registrarme",
        "\n2 - Iniciar Sesión",
        "\n3 - Cerrar Sistema\n"
    )

def opcionValida() :
# esta funcion va a imprimir en pantalla un cartel de de aviso 
# solicitando el ingreso de opcion valida.
# se utiliza en los IF de validacion de entrada de datos...    
    
    print(f"{amarillo}{rojo} Ingrese Opción Valida. {reset}")
    pausa()

def cleanScreen() :
# cleanScreen función de limpiar la pantalla
# cada vez que se la llame va a limpiar la consola
    
    os.system("cls")

def salir():

#SALIR solo actua cerrando el loggeo de usuario...
# (No estoy seguro pero me parece que no se usa)

    global loggueado
    loggueado = ""

def pausa():

#PAUSA de programa,
#por medio de un Input a una variable se genera una parada de sistema,
#hasta que el usuario ingrese algo por medio de teclado

    global varpausa
    varpausa = input("\nPresione Enter para continuar")

def pausa3S() :
    time.sleep(3)

def enConstruccion() :
    
# ENCONSTRUCCION solo imprime en pantalla un cartel de aviso
# que la seccion a la que desea ingresar se encuentra en construcción

    cleanScreen()
    
    global rojo, amarillo, reset
    
    print(f"{rojo}{amarillo} ... En Construcción... {reset}")
    pausa()

def confirmarDB() :
    
    global archFisicoAerolineas, archFisicoNovedades, archFisicoPromociones, archFisicoReservas, archFisicoUsuarios, archFisicoVuelos

    valida_aerolineas = os.path.exists(archFisicoAerolineas)
    valida_novedades = os.path.exists(archFisicoNovedades)
    valida_promociones = os.path.exists(archFisicoPromociones)
    valida_reservas = os.path.exists(archFisicoReservas)
    valida_usuarios = os.path.exists(archFisicoUsuarios)
    valida_vuelos = os.path.exists(archFisicoVuelos)
        
    if valida_aerolineas == False :
        archLogicoAerolineas = open(archFisicoAerolineas, "w+b")
        archLogicoAerolineas.close()
        
    if valida_novedades == False :
        archLogicoNovedades = open(archFisicoNovedades, "w+b")
        archLogicoNovedades.close()
        
    if valida_promociones == False :
        archLogicoPromociones = open(archFisicoPromociones, "w+b")
        archLogicoPromociones.close()

    if valida_reservas == False :
        archLogicoReservas = open(archFisicoReservas, "w+b")
        archLogicoReservas.close()

    if valida_usuarios == False  :
        archLogicoUsuarios = open(archFisicoUsuarios, "w+b")
        archLogicoUsuarios.close()
        
    if valida_vuelos == False :
        archLogicoVuelos = open(archFisicoVuelos, "w+b")
        archLogicoVuelos.close()

def funC1A() :
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_estado, resp_buscarUsuario_posicion
    
    wl_func1a = True
    while wl_func1a == True :
        cleanScreen()
        print()
        print("1 - Cambiar Rol de un Usuario")
        print("2 - Cambiar Estado de un Usuario")
        print("3 - Listar Usuarios")
        print("4 - Salir")

        var_input = input("\nIngrese opcion")
        var_input = int(var_input)
        
        archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
        archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
        regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
        tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivo//tamRegistro #calculo cantidad de registros
        
        if var_input >= 1 and var_input <=4 :
                
        
            print("==================================================================================")
            print(" LISTADO DE USUARIOS REGISTRADOS")
            print("==================================================================================")
            print("{:<20} {:<13} {:<30} {:<15} {:<1}".format("USUARIO","ROL","EMAIL","TELEFONO","ESTADO"))
            print("------------------------------------------------------------------------------------------------------")
    
            for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
                archLogicoUsuarios.seek(i*tamRegistro, 0)
                regUsuarios = pickle.load(archLogicoUsuarios)
                nombreUsuario = regUsuarios.nombreUsuario[:20]
                tipoUsuario = regUsuarios.tipoUsuario
                emailUsuario = regUsuarios.emailUsuario[:30]
                telefonoUsuario = regUsuarios.telefonoUsuario[:15]
                estado = regUsuarios.estado
            
                print("{:<20} {:<13} {:<30} {:<15} {:<1}".format(nombreUsuario, tipoUsuario, emailUsuario, telefonoUsuario, estado))
    
    archLogicoUsuarios.close()

def listUsuarios() :
    
    cleanScreen()
    
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_estado, resp_buscarUsuario_posicion
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
    regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
    tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
    tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
    tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivo//tamRegistro #calculo cantidad de registros
    
    print("==================================================================================")
    print(" LISTADO DE USUARIOS REGISTRADOS")
    print("==================================================================================")
    print("{:<20} {:<13} {:<30} {:<15} {:<1}".format("USUARIO", "ROL","EMAIL","TELEFONO","ESTADO"))
    print("------------------------------------------------------------------------------------------------------")
    
    for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
            archLogicoUsuarios.seek(i*tamRegistro, 0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            nombreUsuario = regUsuarios.nombreUsuario[:20]
            tipoUsuario = regUsuarios.tipoUsuario
            emailUsuario = regUsuarios.emailUsuario[:30]
            telefonoUsuario = regUsuarios.telefonoUsuario[:15]
            estado = regUsuarios.estado
            
            print("{:<20} {:<13} {:<30} {:<15} {:<1}".format(nombreUsuario, tipoUsuario, emailUsuario, telefonoUsuario, estado))
    
    archLogicoUsuarios.close()
    pausa()

# Inicio del sistema ===================================================================================================================

iniciodesistema = True

while iniciodesistema == True :
    cleanScreen()
    confirmarDB()
    menu_inicio()
    
    preSelect = input("\nSeleccione una opción: ")
    
    if preSelect == "1" or preSelect == "2" or preSelect == "3" or preSelect == "C1A" or preSelect == "LU" :
        if preSelect == "1" :
            registro_usuarios()
        elif preSelect == "2" :
            id_user = iniciosesion()
            if id_user < 10 and id_user >= 0 :
                accion(id_user)
        elif preSelect == "3" :
            iniciodesistema = False
        elif preSelect == "C1A" :
            funC1A()
        elif preSelect == "LU" :
            listUsuarios()
    else :
        opcionValida()

#======================================================================================================================================
#   ALGORITMOS Y ESTRUCTURAS DE DATOS
#   ... TRABAJO PRACTICO N3 ...
#    Alumnos:
#   Delgado Lucio Rodrigo, Legajo: 35915
#   Falcone Gianella Agostina, Lejago: 56060
#   Galarza Juan Cruz, Legajo: 56291
#   Pesenti Macarena Luzmila, Legajo: 55754
#======================================================================================================================================


