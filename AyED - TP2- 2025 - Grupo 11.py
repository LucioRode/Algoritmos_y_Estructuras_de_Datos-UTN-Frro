# LIBRERIAS
import getpass
import datetime
from datetime import datetime
import os
import os.path
import io
import pickle
import time
import random

# VARIABLES  ===========================================================================================================================
varpausa = ""
roles = ["ADMINISTRADOR", "CEO", "USUARIO"]   #  VERIFICAR SI SE USA, SINO BORAR ARRAY
rojo = "\033[31m"
amarillo = "\033[43m"
verde = "\033[92m"
reset = "\033[0m"
errorlog = 0
loggueado = False
user = ""
password = ""
archFisicoAerolineas = "C:\\tp3\\aerolineas.dat"
archFisicoNovedades = "C:\\tp3\\novedades.dat"
archFisicoPromociones = "C:\\tp3\\promociones.dat"
archFisicoReservas = "C:\\tp3\\reservas.dat"
archFisicoUsuarios = "C:\\tp3\\usuarios.dat"
archFisicoVuelos = "C:\\tp3\\vuelos.dat"
tamRegistros = 0  # esta variables pertenece a Usuarios solamente
tamRegistrosAerolineas = 0
tamRegistrosNovedades = 0
tamRegistrosPromociones = 0
tamRegistrosReservas = 0
tamRegistrosVuelos = 0
resp_buscarUsuario_posicion = -1
resp_buscarEmail_posicion = -1
resp_buscarAerolineas = -1
resp_buscarNovedades = -1
resp_buscarPromociones = -1
resp_buscarReservas = -1
resp_buscarVuelos = -1

# CLASES  ==============================================================================================================================

class Usuarios :
    def __init__(self):
        self.codUsuario = ""
        self.nombreUsuario = ""
        self.claveUsuario = ""
        self.tipoUsuario = "" # Administrador, Ceo de Aerolinea, Usuario
        self.emailUsuario = ""
        self.telefonoUsuario = ""
        self.estado = ""

class Aerolineas :
    def __init__(self):
        self.codAerolinea = ""
        self.nombreAerolinea = ""
        self.codigoIATA = ""
        self.descripcionAerolinea = ""
        self.codPais = ""
        self.idAutor = ""
        self.estado = ""

class Vuelos :
    def __init__(self):
        self.codVuelo = ""
        self.codAerolinea = ""
        self.origenVuelo = ""
        self.destinoVuelo = ""
        self.fechaSalidaVuelo = ""
        self.horaSalidaVuelo = ""
        self.preciosvuelos = ""
        self.idAutor = ""
        self.estado = ""

class Reservas :
    def __init__(self):
        self.codReserva = ""
        self.codUsuario = ""
        self.codVuelo = ""
        self.asientoreservado = ""
        self.fechaReserva= ""
        self.estadoReserva = "" #Pendiente de Pago, Confirmada, Cancelada
        self.estado = ""

class Novedades :
    def __init__(self):
        self.codNovedades = ""
        self.textoNovedad = ""
        self.fechaPublicacionNovedad = ""
        self.fechaExpiracionNovedad = ""
        self.idAutor = ""
        self.estado = ""

class Promociones :
    def __init__(self):
        self.codPromocion = ""
        self.descripcionPromocion = ""
        self.descuentoPromocion = "" #0.00
        self.codAerolinea = ""
        self.estadoPromocion = "" # Pendiente, Aprobada, Denegada
        self.idAutor = ""
        self.estado = ""

regAerolineas = Aerolineas()
regNovedades = Novedades()
regPromociones = Promociones()
regReservas = Reservas()
regUsuarios = Usuarios()
regVuelos = Vuelos()
user_obj = Usuarios()

class Log :
    def __init__(self) :
        self.estado = True
        self.usuario = Usuarios()
    

#  FUNCIONES  ===========================================================================================================================

def estadisticas(id) :
    global tamRegistrosAerolineas, user_obj, regAerolineas
    
    cleanScreen()
    
    archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
    tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
    tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas #calculo cantidad de registros

    obj = Usuarios()
    obj = id.usuario

    userlog = obj.codUsuario
    contArg = 0
    contChi = 0
    contBra = 0
    for i in range (0, cantRegistros) : #recorro archivo

        regAerolineas = Aerolineas()
        archLogicoAerolineas.seek(i*tamRegistrosAerolineas, 0)
        regAerolineas = pickle.load(archLogicoAerolineas)
        codPais = regAerolineas.codPais
        estado = regAerolineas.estado
        creador = regAerolineas.idAutor

        if codPais == "ARG" and estado == "A" and creador == userlog :
            contArg = contArg + 1
        if codPais == "CHI" and estado == "A" and creador == userlog :
            contChi = contChi + 1
        if codPais == "BRA" and estado == "A" and creador == userlog :
            contBra = contBra + 1
            
    archLogicoAerolineas.close()

    mayor = 0
    mayorCodPais = ""
    menor = 999999
    menorCodPais = ""
    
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

def format_Aerolinea(aerolinea) :
    aerolinea.codAerolinea = aerolinea.codAerolinea.ljust(6," ")
    aerolinea.nombreAerolinea = aerolinea.nombreAerolinea.ljust(100," ")
    aerolinea.descripcionAerolinea = aerolinea.descripcionAerolinea.ljust(200," ")
    return(aerolinea)

def crearAerolinea(id) :
    global rojo, verde, amarillo, reset, archFisicoAerolineas, tamRegistrosAerolineas, user_obj
    
    archLogicoAerolineas = open(archFisicoAerolineas, "r+b")

    crear = True
    while crear == True :
        cleanScreen()
        
        wl_cod = True
        while wl_cod == True :
        
            tamArchivo = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
            tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        
            if tamArchivo == 0 :
                codAerolinea = "0"
                wl_cod = False
            else :
                cantRegistros = tamArchivo//tamRegistrosAerolineas #calculo cantidad de registros
                codAerolinea = int(cantRegistros)
                codAerolinea = str(codAerolinea)
                wl_cod = False
    
        nombreInvalido = True
        while nombreInvalido == True: # Validar que el nombre tiene menos de 100 caracteres, sino lo vuelvo a pedir
            nombreAerolinea = input("\nIngrese Nombre Aerolinea: ")
            nombreAerolinea = nombreAerolinea.upper()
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
            codigoIATA = codigoIATA.upper()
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
        
        # ID del autor
        obj = Usuarios()
        obj = id.usuario
        
        id_autor = obj.codUsuario
        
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
                crear = False
                wl_confirmar = False
                if confirmar == "S" :
                    
                    aerolinea = Aerolineas()
                    aerolinea.codAerolinea = codAerolinea #999.999  6caracteres
                    aerolinea.nombreAerolinea = nombreAerolinea[:100]
                    aerolinea.codigoIATA = codigoIATA[:3]
                    aerolinea.descripcionAerolinea = descripcionAerolinea[:200]
                    aerolinea.codPais = codPais[:3]
                    aerolinea.idAutor = id_autor #999.999  6caracteres
                    aerolinea.estado = "A"
                    confirmar = ""
                    
                    aerolinea = format_Aerolinea(aerolinea)
                    
                    archLogicoAerolineas.seek(0,2)
                    pickle.dump(aerolinea, archLogicoAerolineas)
                    archLogicoAerolineas.flush()
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
    
    archLogicoAerolineas.close()
    estadisticas(id)

def modificarAerolinea(id) :
    global tamRegistrosAerolineas, user_obj, regAerolineas
    
    wl_modificarAerolinea = True
    wl_mostrar = True
    wl_codigoAerolineaValido = True
    wl_seg = True
    
    while wl_modificarAerolinea == True :
        
        while wl_mostrar == True :
            cleanScreen()
            mostrar = input("Desea ver listado de Aerolineas: S - N: ")
            mostrar = mostrar.upper()
            
            if mostrar == "S" or mostrar == "N" :
                wl_mostrar = False
                if mostrar == "S" :
                    listarAerolineasAdmin(id)
            else :
                opcionValida()
        
        archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
        tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
        tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas
    
        obj = Usuarios()
        obj = id.usuario
        userlog = obj.codUsuario
        
        while wl_codigoAerolineaValido == True :
            
            tamArchivo = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
            tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
            cantRegistros = tamArchivo//tamRegistrosAerolineas #calculo cantidad de registros
            
            cod_input = input("\nIngrese Codigo de Aerolinea: ")
            vacio = cod_input
            cod_input = int(cod_input)
            
            if vacio != "" and cod_input < cantRegistros :
                
                regAerolineas = Aerolineas()
                archLogicoAerolineas.seek(cod_input*tamRegistrosAerolineas, 0)
                regAerolineas = pickle.load(archLogicoAerolineas)
                creador = regAerolineas.idAutor
                
                if creador == userlog and cod_input < cantRegistros :
                    wl_codigoAerolineaValido = False
                    wl_edit = True
                else :
                    opcionValida()

            else :
                opcionValida()
        
        while wl_edit == True :
            print("\n... EDITAR AEROLINEA ...")
            print("\n1 - Editar Nombre de Aerolinea")
            print("2 - Editar Codigo IATA")
            print("3 - Editar Descripción de Aerolinea")
            print("4 - Editar Codigo de País")
            print("5 - Re-Activar Aerolinea")
            print("6 - Salir")
            
            inputEdit = input("\nIngrese opción: ")
            
            if inputEdit == "1" or inputEdit == "2" or inputEdit == "3" or inputEdit == "4" or inputEdit == "5" or inputEdit == "6" :
                wl_codigoAerolineaValido = False
                wl_confirmar = True
                wl_seg = True
                wl_edit = False
                
                if inputEdit == "1" :
                    nombreInvalido = True
                    while nombreInvalido == True: # Validar que el nombre tiene menos de 100 caracteres, sino lo vuelvo a pedir
                        cleanScreen()
                        print("\nNombre Actual de Aerolinea: ", regAerolineas.nombreAerolinea)
                        nombreAerolinea = input("\nIngrese Nombre Aerolinea: ")
                        nombreAerolinea = nombreAerolinea.upper()
                        longitudNombre = len(nombreAerolinea) # Medir la longitud del nombre y asignarla a la variable
                        if longitudNombre <= 100 :
                            nombreInvalido = False
                            regAerolineas.nombreAerolinea = nombreAerolinea
                        else : 
                            print(f"{reset}{rojo}\n Ingrese nombre con menos de 100 caracteres.\n {reset}")
                            pausa()
                elif inputEdit == "2" :
                    iataInvalido = True # Carga codigo IATA
                    while iataInvalido == True: # Validar que el nombre codigo IATA tiene 3 caracteres, sino lo vuelvo a pedir
                        cleanScreen()
                        print("\nCodigo IATA Actual de Aerolinea: ", regAerolineas.codigoIATA)
                        codigoIATA = input("\nIngrese Codigo IATA: ")
                        codigoIATA = codigoIATA.upper()
                        longitudIATA = len(codigoIATA) # Medir la longitud del codigo IATA y asignarla a la variable
                        if longitudIATA <= 3 :
                            iataInvalido = False
                            regAerolineas.codigoIATA = codigoIATA
                        else : 
                            print(f"{reset}{rojo}\n Ingrese codigo IATA valido (3 caracteres)\n {reset}")
                            pausa()
                elif inputEdit == "3" :
                    descripInvalido = True
                    while descripInvalido == True :
                        cleanScreen()
                        print("\nDescripción Actual de Aerolinea: ", regAerolineas.descripcionAerolinea)
                        descripcionAerolinea = input("\nDescripcion de Aerolinea: ")
                        longitudDescrip = len(descripcionAerolinea) # Medir la longitud de la descripcion y asignarla a la variable
                        if longitudDescrip <= 200 :
                            descripInvalido = False
                            regAerolineas.descripcionAerolinea = descripcionAerolinea
                        else : 
                            print(f"{reset}{rojo}\n Ingrese descripcion hasta 200 caracteres¨\n {reset}")
                            pausa()
                elif inputEdit == "4" :
                    codPaisInvalido = True
                    while codPaisInvalido == True:
                        cleanScreen()
                        print("\nCodigo de País Actual de Aerolinea: ", regAerolineas.codPais)
                        print("\nCodigos de País Validos ARG - CHI - BRA") #Imprimimos los codigos validos
                        codPais = input("\nCodigo Pais: ")
                        codPais = codPais.upper()
                        if codPais == "ARG" or codPais == "CHI" or codPais == "BRA":
                            codPaisInvalido = False
                            regAerolineas.codPais = codPais
                        else : 
                            print(f"{reset}{rojo}\n Ingrese codigo de país valido\n {reset}")
                            pausa()
                elif inputEdit == "5" :
                    wl_cargeState = True
                    while wl_cargeState == True :
                        varchange = input("Desea Cambiar estado de Aerolinea a ACTIVA? S - N: ")
                        varchange = varchange.upper()
                        if varchange == "S" or varchange == "N" :
                            wl_cargeState = False
                            if varchange == "S" :
                                regAerolineas.estado = "A"
                        else :
                            opcionValida()
                else :
                    wl_modificarAerolinea = False
                    wl_codigoAerolineaValido = False
                    wl_edit = False
                    wl_confirmar = False
                    wl_seg = False
            else :
                opcionValida()
        
        while wl_confirmar == True :
            confirmar = input("\n¿Confirmar Modificación de Aerolinea? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                wl_confirmar = False
                
                if confirmar == "S" :
                    confirmar = ""
                    
                    regAerolineas = format_Aerolinea(regAerolineas)
   
                    archLogicoAerolineas.seek(cod_input*tamRegistrosAerolineas,0)
                    pickle.dump(regAerolineas, archLogicoAerolineas)
                    archLogicoAerolineas.flush()
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
        
        archLogicoAerolineas.close()
        
        while wl_seg == True :
            cleanScreen()
            salir = input('\nModificar otra Aerolinea? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                wl_seg = False
                if salir == "S" :
                    wl_modificarAerolinea = True
                    wl_mostrar = True
                    wl_codigoAerolineaValido == True
                else :
                    wl_modificarAerolinea = False
                    wl_mostrar = False
                    wl_codigoAerolineaValido == False
                    wl_edit = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()

def eliminarAerolinea(id) :
    global tamRegistrosAerolineas, user_obj, regAerolineas
    
    wl_eliminarAerolina = True
    while wl_eliminarAerolina == True :
        
        wl_mostrar = True
        while wl_mostrar == True :
            cleanScreen()
            mostrar = input("Desea ver listado de Aerolineas: S - N: ")
            mostrar = mostrar.upper()
            
            if mostrar == "S" or mostrar == "N" :
                wl_mostrar = False
                if mostrar == "S" :
                    listarAerolineasAdmin(id)
            else :
                opcionValida()
    
        archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
        tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
        tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas
    
        obj = Usuarios()
        obj = id.usuario
        userlog = obj.codUsuario
        
        wl_codigoAerolineaValido = True
        while wl_codigoAerolineaValido == True :
            
            cod_input = input("\nIngrese Codigo de Aerolinea: ")
            cod_input = int(cod_input)
            
            regAerolineas = Aerolineas()
            archLogicoAerolineas.seek(cod_input*tamRegistrosAerolineas, 0)
            regAerolineas = pickle.load(archLogicoAerolineas)
            creador = regAerolineas.idAutor
            
            if creador == userlog and cod_input < cantRegistros :
                wl_codigoAerolineaValido = False
            else :
                opcionValida()
        
        wl_confirmar = True
        while wl_confirmar == True :
            confirmar = input("\n¿Confirmar BAJA LOGICA de aerolinea? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    regAerolineas.estado = "B"
                    confirmar = ""
                    
                    regAerolineas = format_Aerolinea(regAerolineas)
                    
                    archLogicoAerolineas.seek(cod_input*tamRegistrosAerolineas,0)
                    pickle.dump(regAerolineas, archLogicoAerolineas)
                    archLogicoAerolineas.flush()
                    
                    wl_confirmar = False

            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
        
        archLogicoAerolineas.close()
        
        wl_seg = True
        while wl_seg == True :
            cleanScreen()
            salir = input('\nEliminar otra Aerolinea? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                wl_seg = False
                if salir == "N" :
                    wl_eliminarAerolina = True
                else :
                    wl_eliminarAerolina = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()

def gestionAerolineas(id):
    cleanScreen()
        
    banderaGestionAerolinea = True
    while banderaGestionAerolinea == True :  # seccion Crear Aerolinea
    
        menuGestionAerolineas()

        pre_mgaopcion = input("\nSeleccione una opción: ")
        mgaopcion = ""

        if pre_mgaopcion == "a" or pre_mgaopcion == "b" or pre_mgaopcion == "c" or pre_mgaopcion == "d":
            mgaopcion = pre_mgaopcion
            pre_mgaopcion = ""
            
            if mgaopcion == "a":
                crearAerolinea(id)
            elif mgaopcion == "b":
                modificarAerolinea(id)
            elif mgaopcion == "c":
                eliminarAerolinea(id)
            if mgaopcion == "d":
                banderaGestionAerolinea = False
        else :
            cleanScreen()
            print(f"{reset}{rojo}\n Ingrese un valor entre a y d\n {reset}")
            pausa()

def gestionPromociones(id):
    enConstruccion()

def fechaPublicacion() :
    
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
    fecha = dia + "-" + mes + "-" + anio
    return(fecha)

def fechaExpiracion() :
    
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
    
    mes = int(mes)
    anio = int(anio)
    
    if mes == 12 :
        mes = 1
        anio = anio + 1
    else :
        mes = mes + 1
    
    mes = str(mes)
    anio = str(anio)
    
    fecha = dia + "-" + mes + "-" + anio
    return(fecha)

def format_Novedad(novedad) :
    novedad.codNovedades.ljust(6," ") # 6 caracteres
    novedad.textoNovedad.ljust(200," ") # 200 caracteres
    novedad.fechaPublicacionNovedad.ljust(10," ") # 10 caracteres
    novedad.fechaExpiracionNovedad.ljust(10," ") # 10 caracteres
    novedad.idAutor.ljust(6," ") # 6 caracteres
    return(novedad)

def bajaAutoNov() :
    global tamRegistrosNovedades, user_obj, regNovedades
    
    archLogicoNovedades = open(archFisicoNovedades, "r+b")
    tamArchivoNovedades = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
    tamArchivoNovedades = int(tamArchivoNovedades) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivoNovedades//tamRegistrosNovedades #calculo cantidad de registros
    
    regNovedades = Novedades()
    
    fecHoy = fechaHoy()
    
    for i in range (0, cantRegistros) :
        archLogicoNovedades.seek(i*tamRegistrosNovedades, 0)
        regNovedades = pickle.load(archLogicoNovedades)
        
        fecTraida = regNovedades.fechaExpiracionNovedad
        
        fecTeInv = inv_date(fecTraida)
        
        if fecHoy > fecTeInv :
            regNovedades.estado = "B"
            
            regNovedades = format_Novedad(regNovedades)
   
            archLogicoNovedades.seek(i*tamRegistrosNovedades,0)
            pickle.dump(regNovedades, archLogicoNovedades)
            archLogicoNovedades.flush()
            
    archLogicoNovedades.close()

def verNovedades(id) :
    global tamRegistrosNovedades, user_obj, regNovedades
    
    bajaAutoNov()
    
    wl_list = True
    while wl_list == True :
        cleanScreen()
        print("\n1 - Listar Todas las Novedades")
        print("2 - Listar Novedades ACTIVAS")
        print("3 - Listar Novedades con BAJA LOGICA")
        
        opcion = input("Ingrese opcion: ")
        
        if opcion == "1" or opcion == "2" or opcion == "3" :
            wl_list = False
        else :
            opcionValida()
    
    cleanScreen()
    print("{:<6} {:<30} {:<20} {:<20} {:<10}".format("Cod:", "Novedad:","Fec. Publicación:","Fec. Finalización:", "Estado: "))
    print("==================================================================================")
    
    archLogicoNovedades = open(archFisicoNovedades, "r+b")
    tamArchivoNovedades = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
    tamArchivoNovedades = int(tamArchivoNovedades) #convierto en entero tamaño de archivo
    cantRegistrosNov = tamArchivoNovedades//tamRegistrosNovedades #calculo cantidad de registros
    
    obj = Usuarios()
    obj = id.usuario
    userlog = obj.codUsuario
    
    for i in range (0, cantRegistrosNov) : #recorro archivo
        regNovedades = Novedades()
        archLogicoNovedades.seek(i*tamRegistrosNovedades, 0)
        regNovedades = pickle.load(archLogicoNovedades)
        estado = regNovedades.estado
        creador = regNovedades.idAutor
        
        if opcion == "1" and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regNovedades.codNovedades, regNovedades.textoNovedad[:30], regNovedades.fechaPublicacionNovedad, regNovedades.fechaExpiracionNovedad,  regNovedades.estado))
        
        if opcion == "2" and estado == "A"  and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regNovedades.codNovedades, regNovedades.textoNovedad[:30], regNovedades.fechaPublicacionNovedad, regNovedades.fechaExpiracionNovedad,  regNovedades.estado))
        
        if opcion == "3" and estado == "B"  and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regNovedades.codNovedades, regNovedades.textoNovedad[:30], regNovedades.fechaPublicacionNovedad, regNovedades.fechaExpiracionNovedad,  regNovedades.estado))

    archLogicoNovedades.close()

def eliminarNovedad(id) :
    global tamRegistrosNovedades, user_obj, regNovedades
    
    wl_eliminarNovedad = True
    while wl_eliminarNovedad == True :
        
        wl_mostrar = True
        while wl_mostrar == True :
            cleanScreen()
            mostrar = input("Desea ver listado de Novedades: S - N: ")
            mostrar = mostrar.upper()
            
            if mostrar == "S" or mostrar == "N" :
                wl_mostrar = False
                if mostrar == "S" :
                    verNovedades(id)
            else :
                opcionValida()
    
        archLogicoNovedades = open(archFisicoNovedades, "r+b")
        tamArchivoNovedades = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
        tamArchivoNovedades = int(tamArchivoNovedades) #convierto en entero tamaño de archivo
        cantRegistrosNov = tamArchivoNovedades//tamRegistrosNovedades
    
        obj = Usuarios()
        obj = id.usuario
        userlog = obj.codUsuario
        
        wl_codNov = True
        while wl_codNov == True :
            
            cod_input = input("\nIngrese Codigo de Novedad: ")
            cod_input = int(cod_input)
            
            regNovedades = Novedades()
            archLogicoNovedades.seek(cod_input*tamRegistrosNovedades, 0)
            regNovedades = pickle.load(archLogicoNovedades)
            creador = regNovedades.idAutor
            
            if creador == userlog and cod_input < cantRegistrosNov :
                wl_codNov = False
            else :
                opcionValida()
        
        wl_confirmar = True
        while wl_confirmar == True :
            confirmar = input("\n¿Confirmar BAJA LOGICA de Novedad? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    regNovedades.estado = "B"
                    confirmar = ""
                    
                    regNovedades = format_Novedad(regNovedades)
                    
                    archLogicoNovedades.seek(cod_input*tamRegistrosNovedades,0)
                    pickle.dump(regNovedades, archLogicoNovedades)
                    archLogicoNovedades.flush()
                    
                    wl_confirmar = False

            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
        
        archLogicoNovedades.close()
        
        wl_seg = True
        while wl_seg == True :
            cleanScreen()
            salir = input('\nEliminar otra Novedad? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                wl_seg = False
                if salir == "S" :
                    wl_eliminarNovedad = True
                else :
                    wl_eliminarNovedad = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()

def editarNovedad(id) :
    global tamRegistrosNovedades, user_obj, regNovedades
    
    wl_modificarNovedad = True
    wl_mostrarListNovedad = True
    wl_codigoNov = True
    wl_segEditNov = True
    
    while wl_modificarNovedad == True :
        
        while wl_mostrarListNovedad == True :
            cleanScreen()
            mostrarNov = input("Desea ver listado de Novedades: S - N: ")
            mostrarNov = mostrarNov.upper()
            
            if mostrarNov == "S" or mostrarNov == "N" :
                wl_mostrarListNovedad = False
                if mostrarNov == "S" :
                    verNovedades(id)
            else :
                opcionValida()
        
        archLogicoNovedades = open(archFisicoNovedades, "r+b")
        tamArchivoNovedades = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
        tamArchivoNovedades = int(tamArchivoNovedades) #convierto en entero tamaño de archivo
        cantRegistrosNov = tamArchivoNovedades//tamRegistrosNovedades
    
        obj = Usuarios()
        obj = id.usuario
        userlog = obj.codUsuario
        
        while wl_codigoNov == True :
            
            cod_input = input("\nIngrese Codigo de Novedad: ")
            vacio = cod_input
            cod_input = int(cod_input)
            
            if vacio != "" and cod_input < cantRegistrosNov :
                
                regNovedades = Novedades()
                archLogicoNovedades.seek(cod_input*tamRegistrosNovedades, 0)
                regNovedades = pickle.load(archLogicoNovedades)
                creadorNov = regNovedades.idAutor
                
                if creadorNov == userlog and cod_input < cantRegistrosNov :
                    wl_codigoNov = False
                    wl_edit = True
                else :
                    opcionValida()

            else :
                opcionValida()
        
        while wl_edit == True :
            cleanScreen()
            print("Texto Actual: ", regNovedades.textoNovedad)
            textoNovedad = input("\nIngrese Texto de Novedad: ")
            longitudTexto = len(textoNovedad) # Medir la longitud del nombre y asignarla a la variable
            if longitudTexto <= 200 :
                newFecPub = fechaPublicacion()
                wl_edit = False
                modfec = True
                wl_confirmar = True
            else : 
                print(f"{reset}{rojo}\n Ingrese nombre con menos de 200 caracteres.\n {reset}")
                pausa()
        
        while modfec == True :
            cleanScreen()
            print("\nFecha de Expiración Actual: ",regNovedades.fechaExpiracionNovedad)
            change_date = input("\n¿Desea modificar fecha de expiracion? S - N : ")
            change_date = change_date.upper()
            
            if change_date == "S" or change_date == "N" :
                modfec = False
                if change_date == "S" :
                    newFecEx = fechaExpiracion()
                else :
                    newFecEx = regNovedades.fechaExpiracionNovedad
                    
            else :
                opcionValida()
        
        while wl_confirmar == True :
            cleanScreen()
            confirmar = input("\n¿Confirmar Modificación de Novedad? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                wl_confirmar = False
                
                if confirmar == "S" :
                    confirmar = ""
                    regNovedades.textoNovedad = textoNovedad[:200]
                    regNovedades.fechaPublicacionNovedad = newFecPub
                    regNovedades.fechaExpiracionNovedad = newFecEx
                    
                    regNovedades = format_Novedad(regNovedades)
   
                    archLogicoNovedades.seek(cod_input*tamRegistrosNovedades,0)
                    pickle.dump(regNovedades, archLogicoNovedades)
                    archLogicoNovedades.flush()
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
        
        archLogicoNovedades.close()
        
        while wl_segEditNov == True :
            cleanScreen()
            salir = input('\nModificar otra Novedad? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                wl_segEditNov = False
                if salir == "S" :
                    wl_modificarNovedad = True
                    wl_mostrarListNovedad = True
                    wl_codigoNov = True
                else :
                    wl_modificarNovedad = False
                    wl_mostrarListNovedad = False
                    wl_codigoNov == False
                    wl_edit = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()

def crearNovedades(id) :
    global rojo, verde, amarillo, reset, archFisicoNovedades, tamRegistrosNovedades
    
    archLogicoNovedades = open(archFisicoNovedades, "r+b")
    
    fecPublicacion = ""
    fecExpiracion = ""
    fecPublicacion = fechaPublicacion()
    fecExpiracion = fechaExpiracion()

    crearNov = True
    while crearNov == True :
        cleanScreen()
        
        wl_cod = True
        while wl_cod == True :
        
            tamArchivoNovedades = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
            tamArchivoNovedades = int(tamArchivoNovedades) #convierto en entero tamaño de archivo
        
            if tamArchivoNovedades == 0 :
                codNovedad = "0"
                wl_cod = False
            else :
                cantRegistrosNovedades = tamArchivoNovedades//tamRegistrosNovedades #calculo cantidad de registros
                codNovedad = int(cantRegistrosNovedades)
                codNovedad = str(codNovedad)
                wl_cod = False
    
        textoInvalido = True
        while textoInvalido == True: # Validar que el nombre tiene menos de 100 caracteres, sino lo vuelvo a pedir
            textoNovedad = input("\nIngrese Texto de Novedad: ")
            longitudTexto = len(textoNovedad) # Medir la longitud del nombre y asignarla a la variable
            if longitudTexto <= 200 :
                textoInvalido = False
            else : 
                print(f"{reset}{rojo}\n Ingrese nombre con menos de 200 caracteres.\n {reset}")
                pausa()
        
        # ID del autor
        obj = Usuarios()
        obj = id.usuario
        id_autor = obj.codUsuario
        
        wl_confirmar = True
        while wl_confirmar == True :
            cleanScreen()
            print("\n ... CREAR NOVEDAD ... ")
            print("\nCodigo: ", codNovedad)
            print("Cuerpo de Novedad: ", textoNovedad)
            print("Fecha Publicación: ", fecPublicacion)
            print("Fecha Expiración: ", fecExpiracion)
            
            confirmar = input("\n¿Desea confirmar nueva Novedad? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                crearNov = False
                wl_confirmar = False
                if confirmar == "S" :
                    novedad = Novedades()
                    novedad.codNovedades = codNovedad #999.999  6caracteres
                    novedad.textoNovedad = textoNovedad[:200]
                    novedad.fechaPublicacionNovedad = fecPublicacion
                    novedad.fechaExpiracionNovedad = fecExpiracion
                    novedad.idAutor = id_autor #999.999  6caracteres
                    novedad.estado = "A"
                    confirmar = ""
                    
                    # de aca para abajo esta corregido
                    novedad = format_Novedad(novedad)
                    
                    archLogicoNovedades.seek(0,2)
                    pickle.dump(novedad, archLogicoNovedades)
                    archLogicoNovedades.flush()
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
    
    archLogicoNovedades.close()

def gestionNovedades(id):
    
    banderamenuNovedades = True
    
    while banderamenuNovedades == True :  # seccion Crear menuNovedades
    
        menuGestionNovedades()

        pre_mgnopcion = input("\nSeleccione una opción: ")
        mgnopcion = ""

        if pre_mgnopcion == "a" or pre_mgnopcion == "b" or pre_mgnopcion == "c" or pre_mgnopcion == "d" or pre_mgnopcion == "e" :
            mgnopcion = pre_mgnopcion

            if mgnopcion == "a":  #Alta de Novedad
                crearNovedades(id)
            elif mgnopcion == "b":   #Editar Novedad
                editarNovedad(id)
            elif mgnopcion == "c":   #Eliminar Novedad
                eliminarNovedad(id)
            elif mgnopcion == "d":   #Ver Novedades
                verNovedades(id)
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

def accion_admin(id) :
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
                gestionAerolineas(id)
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 2 and banderaMenuAdministrador == True:
                gestionPromociones(id)
                opcion = 0
                banderaMenuAdministrador = False

            if opcion == 3 and banderaMenuAdministrador == True:
                gestionNovedades(id)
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

def format_Vuelo(fly) :
    fly.codVuelo = fly.codVuelo.ljust(6," ") # 6 caracteres
    fly.origenVuelo = fly.origenVuelo.ljust(50," ") # 50 caracteres
    fly.destinoVuelo = fly.destinoVuelo.ljust(50," ") # 50 caracteres
    fly.fechaSalidaVuelo = fly.fechaSalidaVuelo.ljust(10," ") # 10 caracteres
    fly.horaSalidaVuelo = fly.horaSalidaVuelo.ljust(5," ") # 5 caracteres
    fly.preciosvuelos = fly.preciosvuelos.ljust(10," ") # 6 caracteres
    return(fly)
#######################################################################################################################################

def verVuelosCeo(id) :
    global tamRegistrosVuelos, user_obj, regVuelos
    
    # Crear funcion de baja autoimatica
    #bajaAutoVuelos()
    
    wl_list = True
    while wl_list == True :
        cleanScreen()
        print("\n1 - Listar Todas los Vuelos")
        print("2 - Listar Vuelos ACTIVOS")
        print("3 - Listar Vuelos con BAJA LOGICA")
        
        opcion = input("\nIngrese opcion: ")
        
        if opcion == "1" or opcion == "2" or opcion == "3" :
            wl_list = False
        else :
            opcionValida()
    
    cleanScreen()
    print("{:<6} {:<30} {:<20} {:<20} {:<10}".format("COD:", "AEROLINEA:","ORIGEN:","DESTINO:", "FECHA: "))
    print("==================================================================================")
    
    archLogicoVuelos = open(archFisicoVuelos, "r+b")
    tamArchivoVuelos = os.path.getsize(archFisicoVuelos) #pregunto tamaño de archivo
    tamArchivoVuelos = int(tamArchivoVuelos) #convierto en entero tamaño de archivo
    cantRegistrosVuelos = tamArchivoVuelos//tamRegistrosVuelos #calculo cantidad de registros
    
    obj = Usuarios()
    obj = id.usuario
    userlog = obj.codUsuario
    
    for i in range (0, cantRegistrosVuelos) : #recorro archivo
        regVuelos = Vuelos()
        archLogicoVuelos.seek(i*tamRegistrosVuelos, 0)
        regVuelos = pickle.load(archLogicoVuelos)
        estado = regVuelos.estado
        creador = regVuelos.idAutor
        '''
        self.horaSalidaVuelo = ""
        self.preciosvuelos = ""
        self.idAutor = ""
        self.estado = ""
        '''
        if opcion == "1" and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regVuelos.codVuelo, regVuelos.codAerolinea, regVuelos.origenVuelo, regVuelos.destinoVuelo, regVuelos.fechaSalidaVuelo ))
        
        if opcion == "2" and estado == "A"  and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regVuelos.codVuelo, regVuelos.codAerolinea, regVuelos.origenVuelo, regVuelos.destinoVuelo, regVuelos.fechaSalidaVuelo ))
        
        if opcion == "3" and estado == "B"  and creador == userlog :
            print("{:<6} {:<30} {:<20} {:<20} {:<10}".format(regVuelos.codVuelo, regVuelos.codAerolinea, regVuelos.origenVuelo, regVuelos.destinoVuelo, regVuelos.fechaSalidaVuelo ))

    archLogicoVuelos.close()

def modificarVuelo(id) :
    global rojo, verde, amarillo, reset, archFisicoVuelos, tamRegistrosVuelos, user_obj
    
    print(" Se siguie trabajando, no terminado")
    pausa()
    
    archLogicoVuelos = open(archFisicoVuelos, "r+b")
#-------------------------------------------------------------
def eliminarVuelo(id) :
    global tamRegistrosVuelos, user_obj, regVuelos
    
    wl_eliminarVuelo = True
    while wl_eliminarVuelo== True :
        
        wl_mostrar = True
        while wl_mostrar == True :
            cleanScreen()
            mostrar = input("Desea ver listado de Vuelos: S - N: ")
            mostrar = mostrar.upper()
            
            if mostrar == "S" or mostrar == "N" :
                wl_mostrar = False
                if mostrar == "S" :
                    verVuelosCeo(id)
            else :
                opcionValida()
    
        archLogicoVuelos = open(archFisicoVuelos, "r+b")
        tamArchivoVuelos = os.path.getsize(archFisicoVuelos) #pregunto tamaño de archivo
        tamArchivoVuelos = int(tamArchivoVuelos) #convierto en entero tamaño de archivo
        cantRegistrosVuelos = tamArchivoVuelos//tamRegistrosVuelos
    
        obj = Usuarios()
        obj = id.usuario
        userlog = obj.codUsuario
        
        wl_codNov = True
        while wl_codNov == True :
            
            cod_input = input("\nIngrese Codigo de Vuelo: ")
            cod_input = int(cod_input)
            
            regVuelos = Vuelos()
            archLogicoVuelos.seek(cod_input*tamRegistrosVuelos, 0)
            regVuelos = pickle.load(archLogicoVuelos)
            creador = regVuelos.idAutor
            
            if creador == userlog and cod_input < cantRegistrosVuelos :
                wl_codNov = False
            else :
                opcionValida()
        
        wl_confirmar = True
        while wl_confirmar == True :
            confirmar = input("\n¿Confirmar BAJA LOGICA de Vuelo? S - si, N - No: ")
            confirmar = confirmar.upper()
            if confirmar == "S" or confirmar == "N":
                if confirmar == "S" :
                    regVuelos.estado = "B"
                    confirmar = ""
                    
                    regVuelos = format_Novedad(regVuelos)
                    
                    archLogicoVuelos.seek(cod_input*tamRegistrosVuelos,0)
                    pickle.dump(regVuelos, archLogicoVuelos)
                    archLogicoVuelos.flush()
                    
                    wl_confirmar = False

            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
        
        archLogicoVuelos.close()
        
        wl_seg = True
        while wl_seg == True :
            cleanScreen()
            salir = input('\nEliminar otra Novedad? Si "S" - No "N": ')
            salir = salir.upper()
            
            if salir == "N" or salir == "S" :
                wl_seg = False
                if salir == "S" :
                    wl_eliminarNovedad = True
                else :
                    wl_eliminarNovedad = False
            else :
                print(f"{reset}{rojo} Ingrese opción valida.{reset}")
                pausa()
#-------------------------------------------------------------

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
#-----------------------------
'''
def modificarVuelo(id) :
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
'''
#-----------------------------
#######################################################################################################################################
def crearVuelo(id) :
    global rojo, verde, amarillo, reset, archFisicoVuelos, tamRegistrosVuelos, user_obj
    
    wl_cod = True
    wl_mostrar = True
    wl_codigoNov = True
    wl_origen_v = True
    wl_destino_v = True
    wl_fecha_salida_v = True
    wl_hora_vuelo = True
    
    archLogicoVuelos = open(archFisicoVuelos, "r+b")

    crear = True
    while crear == True :
        cleanScreen()
        
        ###############################################################################################################################
        # CODIGO DE VUELO
        while wl_cod == True :
        
            tamArchivoVuelos = os.path.getsize(archFisicoVuelos) #pregunto tamaño de archivo
            tamArchivoVuelos = int(tamArchivoVuelos) #convierto en entero tamaño de archivo
        
            if tamArchivoVuelos == 0 :
                codVuelo = "0"
                wl_cod = False
            else :
                cantRegistros = tamArchivoVuelos//tamRegistrosVuelos #calculo cantidad de registros
                codVuelo = int(cantRegistros)
                codVuelo = str(codVuelo)
                wl_cod = False
                
        while wl_mostrar == True :
            cleanScreen()
            mostrar = input("Desea ver listado de Aerolineas: S - N: ")
            mostrar = mostrar.upper()
            
            if mostrar == "S" or mostrar == "N" :
                wl_mostrar = False
                if mostrar == "S" :
                    listarAerolineasActivas()
            else :
                opcionValida()
        
        archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
        tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
        tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
        cantRegistrosAerolineas = tamArchivoAerolineas//tamRegistrosAerolineas
        
        ###############################################################################################################################
        # AEROLINEA
        while wl_codigoNov == True :
            
            cod_input = input("\nIngrese Codigo de Aerolinea: ")
            vacio = cod_input
            cod_input = int(cod_input)
            
            if vacio != "" and cod_input < cantRegistrosAerolineas :
                
                regAerolineas = Aerolineas()
                archLogicoAerolineas.seek(cod_input*tamRegistrosAerolineas, 0)
                regAerolineas = pickle.load(archLogicoAerolineas)
                nombreAerolinea = regAerolineas.nombreAerolinea
                
                if cod_input < cantRegistrosAerolineas :
                    wl_codigoNov = False
                else :
                    opcionValida()

            else :
                opcionValida()
        
        ###############################################################################################################################
        # ORIGEN DE VUELO
        while wl_origen_v == True :
            cleanScreen()
            origenVuelo = input("\nIngrese Origen: ") # origenVuelo (string[:50])
            origenVuelo = origenVuelo.upper()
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
                
        ###############################################################################################################################
        # DESTINO DE VUELO
        while wl_destino_v == True :
            cleanScreen()
            destinoVuelo = input("\nIngrese Destino: ") # destinoVuelo (string[:50])
            destinoVuelo = destinoVuelo.upper()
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
        
        ###############################################################################################################################
        # FECHA DE SALIDA DEL VUELO
        while wl_fecha_salida_v == True :
            cleanScreen()
            fec_salida_Vuelo = input("\nIngrese Fecha de Salida (DD-MM-AAAA): ") # fechaVueloSalida (string[:10])
            long_fec_salida = len(fec_salida_Vuelo)
            
            if long_fec_salida == 10 :
                resp = conf_date(fec_salida_Vuelo)
                
                if resp == True :
                    wl_fecha_salida_v = False
                else :
                    cleanScreen()
                    print(f"{amarillo}{rojo}\nIngrese Fecha Valida.\n{reset}")
                    pausa()
                
            else :
                cleanScreen()
                print(f"{amarillo}{rojo}\nFecha Ingresada no corresponde con el formato DD-MM-AAAA.\n{reset}")
                pausa()
            
        ###############################################################################################################################
        # HORA DE SALIDA DEL VUELO 
        while wl_hora_vuelo == True :
            cleanScreen()
            hora_Vuelo = input("\nIngrese Hora de vuelo (HH:MM): ") # horaSalidaVuelo (string[:5])
            long_hora = len(hora_Vuelo)
            
            if long_hora == 5 :
                resp = conf_hs(hora_Vuelo)
                
                if resp == True :
                    wl_hora_vuelo = False
                else :
                    cleanScreen()
                    print(f"{amarillo}{rojo}\nIngrese Hora Valida.\n{reset}")
                    pausa()
                
            else :
                cleanScreen()
                print("\nHora Ingresada no corresponde con el formato HH:MM.\n")
                pausa()
                
        ###############################################################################################################################
        # PRECIO POR PASAJE
        cleanScreen()
        precio_Vuelo = input("\nIngrese Precio de vuelo: $ ") # precioVuelo (decimal)
        precio_Vuelo = float(precio_Vuelo)
        precio_Vuelo = round(precio_Vuelo, 2)
        precio_Vuelo = str(precio_Vuelo)
        
        ###############################################################################################################################
        # ID AUTOR
        obj = Usuarios()
        obj = id.usuario
        id_autor = obj.codUsuario
                
        ###############################################################################################################################
        # ID AUTOR
        wl_confirmar = True
        while wl_confirmar == True :
            cleanScreen()
            
            print("\n ... CREAR VUELO ... ")
            print("\nCodigo de Vuelo: ", codVuelo)
            print("Aerolinea: ", nombreAerolinea)
            print("Origen del Vuelo: ", origenVuelo)
            print("Origen del Vuelo: ", destinoVuelo)
            print("Fecha y Hora de Salida: ", fec_salida_Vuelo, " ", hora_Vuelo, "hs.")
            print("Precio: $", precio_Vuelo)
            
            confirmar = input("\n¿Desea confirmar nuevo vuelo? S - si, N - No: ")
            confirmar = confirmar.upper()
            
            if confirmar == "S" or confirmar == "N":
                crear = False
                wl_confirmar = False
                if confirmar == "S" :
                    
                    vuelo_obj = Vuelos()
                    
                    vuelo_obj.codVuelo = codVuelo #999.999  6caracteres
                    vuelo_obj.codAerolinea = cod_input
                    vuelo_obj.origenVuelo = origenVuelo
                    vuelo_obj.destinoVuelo = destinoVuelo
                    vuelo_obj.fechaSalidaVuelo = fec_salida_Vuelo
                    vuelo_obj.horaSalidaVuelo = hora_Vuelo
                    vuelo_obj.preciosvuelos = precio_Vuelo
                    vuelo_obj.idAutor = id_autor #999.999  6caracteres
                    vuelo_obj.estado = "A"
                    confirmar = ""
                    
                    vuelo_obj = format_Vuelo(vuelo_obj)
                    
                    archLogicoVuelos.seek(0,2)
                    pickle.dump(vuelo_obj, archLogicoVuelos)
                    archLogicoVuelos.flush()
                    
            else : 
                print(f"{reset}{rojo}\n Ingresar S o N\n {reset}")
                pausa()
                
        archLogicoVuelos.close()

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

def listarVuelosAerolineas() :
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
    cleanScreen()
    global tamRegistrosAerolineas, user_obj, regAerolineas
    
    archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
    tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
    tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas #calculo cantidad de registros
    
    print("{:<6} {:<20} {:<10} {:<30} {:<3}".format("Cod:", "Aerolinea:","Cod IATA:","Descripción :","Cod País:"))
    print("==================================================================================")
    
    for i in range (0, cantRegistros) : #recorro archivo
        regAerolineas = Aerolineas()
        archLogicoAerolineas.seek(i*tamRegistrosAerolineas, 0)
        regAerolineas = pickle.load(archLogicoAerolineas)
        estado = regAerolineas.estado

        if estado == "A" :
            cod = regAerolineas.codAerolinea
            name = regAerolineas.nombreAerolinea[:20]
            iata = regAerolineas.codigoIATA
            descrip = regAerolineas.descripcionAerolinea[:30] # Descripcion
            pais = regAerolineas.codPais
            
            print("{:<6} {:<20} {:<10} {:<30} {:<3}".format(cod, name, iata, descrip, pais))

    archLogicoAerolineas.close()

def listarAerolineasActivas() :
    global tamRegistrosAerolineas, regAerolineas
    
    cleanScreen()
    
    print("{:<6} {:<20} {:<40} {:<10}".format("Cod:", "Aerolinea:", "Descripción :", "Cod País:"))
    print("==================================================================================")

    archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
    tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
    tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas #calculo cantidad de registros
    
    for i in range (0, cantRegistros - 1) : #recorro archivo
        regAerolineas = Aerolineas()
        archLogicoAerolineas.seek(i*tamRegistrosAerolineas, 0)
        regAerolineas = pickle.load(archLogicoAerolineas)
        estado = regAerolineas.estado
        
        if estado == "A" :
            print("{:<6} {:<20} {:<40} {:<10}".format(regAerolineas.codAerolinea, regAerolineas.nombreAerolinea[:20], regAerolineas.descripcionAerolinea[:40], regAerolineas.codPais ))
    
    
    archLogicoAerolineas.close()

def listarAerolineasAdmin(id) :
    global tamRegistrosAerolineas, user_obj, regAerolineas
    
    wl_list = True
    while wl_list == True :
        cleanScreen()
        print("\n1 - Listar Todas las Aerolineas")
        print("2 - Listar Aerolineas ACTIVAS")
        print("3 - Listar Aerolineas con BAJA LOGICA")
        
        opcion = input("Ingrese opcion: ")
        
        if opcion == "1" or opcion == "2" or opcion == "3" :
            wl_list = False
        else :
            opcionValida()
    cleanScreen()
    print("{:<6} {:<20} {:<10} {:<30} {:<10} {:<10}".format("Cod:", "Aerolinea:","Cod IATA:","Descripción :","Cod País:", "Estado: "))
    print("==================================================================================")
    
    archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
    tamArchivoAerolineas = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
    tamArchivoAerolineas = int(tamArchivoAerolineas) #convierto en entero tamaño de archivo
    cantRegistros = tamArchivoAerolineas//tamRegistrosAerolineas #calculo cantidad de registros
    
    obj = Usuarios()
    obj = id.usuario
    userlog = obj.codUsuario
    
    for i in range (0, cantRegistros) : #recorro archivo
        regAerolineas = Aerolineas()
        archLogicoAerolineas.seek(i*tamRegistrosAerolineas, 0)
        regAerolineas = pickle.load(archLogicoAerolineas)
        estado = regAerolineas.estado
        creador = regAerolineas.idAutor
        
        if opcion == "1" and creador == userlog :
            print("{:<6} {:<20} {:<10} {:<30} {:<10} {:<10}".format(regAerolineas.codAerolinea, regAerolineas.nombreAerolinea[:20], regAerolineas.codigoIATA, regAerolineas.descripcionAerolinea[:30], regAerolineas.codPais, regAerolineas.estado))
        
        if opcion == "2" and estado == "A"  and creador == userlog :
            print("{:<6} {:<20} {:<10} {:<30} {:<10} {:<10}".format(regAerolineas.codAerolinea, regAerolineas.nombreAerolinea[:20], regAerolineas.codigoIATA, regAerolineas.descripcionAerolinea[:30], regAerolineas.codPais, regAerolineas.estado))
        
        if opcion == "3" and estado == "B"  and creador == userlog :
            print("{:<6} {:<20} {:<10} {:<30} {:<10} {:<10}".format(regAerolineas.codAerolinea, regAerolineas.nombreAerolinea[:20], regAerolineas.codigoIATA, regAerolineas.descripcionAerolinea[:30], regAerolineas.codPais, regAerolineas.estado))

    archLogicoAerolineas.close()

def buscarAerolinea(id) : # Se va a pasar cod de Aerolinea por parametro
    global aerolineas_mtz
    
    if aerolineas_mtz[id][1] != "":
        output = True
    else :
        output = False
    return(output)
#----------------------------------------------------------------------------------------------------------------------------------------
def gestiondevuelosCeo(id) :
    
    wl_gest_fly = True
    while wl_gest_fly == True :

        menu_gestion_de_vuelos()
        
        opcion = input("\nSeleccione una opción: ") 
        opcion = opcion.upper()
        
        if opcion == "A" or opcion == "B" or opcion == "C" or opcion == "D" :
            if opcion == "A" :
                crearVuelo(id)
            elif opcion == "B" :
                modificarVuelo(id)
            elif opcion == "C" :
                eliminarVuelo(id)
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
                gestiondevuelosCeo(id)
            elif opcion == 2 : # Gestion de Promociones
                gestiondePromocionesCeo()
            elif opcion == 3 : # Reportes
                gestiondeReportesCeo()
            else :
                wl_ceo = False # Volver
        else :
            opcionValida()

def gestionReservas() :
    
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

def conf_hs(hs) :
    
    # funcion de confirmacion de hora, devuelve un booleano TRUE o FALSE
    
    # verifica que los dias ingresados correspondan con el hora valida
    
    hour = hs[:2]
    hour = int(hour)
    mins = hs[-2:5]
    mins = int(mins)
    
    if hour >= 0 and hour <= 23 :
        if mins >= 0 and mins <= 59 :
            resultado = True
        else :
            resultado = False
    else :
        resultado = False

    return(resultado)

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
            resultado = False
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
    
    global  regVuelos, tamRegistrosVuelos
    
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
                    print("{:<6} {:<20} {:<20} {:<20} {:<10} {:<5} {:<10}".format("CÓDIGO", "AEROLÍNEA","ORIGEN","DESTINO", "FECHA", "HORA", "PRECIO"))
                    print("----------------------------------------------------------------------------------------------------------------")

                    archLogicoVuelos = open(archFisicoVuelos, "r+b")
                    tamArchivoVuelos = os.path.getsize(archFisicoVuelos) #pregunto tamaño de archivo
                    tamArchivoVuelos = int(tamArchivoVuelos) #convierto en entero tamaño de archivo
                    cantRegistrosVuelos = tamArchivoVuelos//tamRegistrosVuelos #calculo cantidad de registros
                    
                    obj = Usuarios()
                    obj = id.usuario
                    userlog = obj.codUsuario
                    
                    fec_sal_inv = inv_date(date)
                    fec_hoy = fechaHoy()
                    totalFly = 0
                    
                    for i in range (0, cantRegistrosVuelos) : #recorro archivo
                        regVuelos = Vuelos()
                        archLogicoVuelos.seek(i*tamRegistrosVuelos, 0)
                        regVuelos = pickle.load(archLogicoVuelos)
                        
                        cod = regVuelos.codVuelo
                        aerolinea = regVuelos.codAerolinea
                        origen = regVuelos.origenVuelo
                        destino = regVuelos.destinoVuelo
                        fecha = regVuelos.fechaSalidaVuelo
                        hora = regVuelos.horaSalidaVuelo
                        precio = regVuelos.preciosvuelos
                        
                        estado = regVuelos.estado
                        creador = regVuelos.idAutor

                        if estado == "A" :
                            print("{:<6} {:<20} {:<20} {:<20} {:<10} {:<5} {:<10}".format(cod, aerolinea, origen, destino, fecha, hora, precio))
                            totalFly = totalFly + 1
                        
                    archLogicoVuelos.close()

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
def buscarAsientos() :
    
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
    
    user_obj = id.usuario
    rolUser = int(user_obj.tipoUsuario)
    
    cleanScreen()
    if rolUser == 0 : # Administrador
        accion_admin(id) # ahora no se usa el ID, pero mas adelante si, al momento de identificar el usuario puntualmente
    elif rolUser == 1 : # Ceo
        accion_ceo(id)
    elif rolUser == 2 : # Usuario
        accion_pasajero(id)

def buscarUsuario(userdado : str) : #Devuelve un resultado
    
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_posicion, tamRegistros
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    tamArchivo = os.path.getsize(archFisicoUsuarios)
    tamArchivo = int(tamArchivo)
    
    resultado = False
    
    if tamArchivo == 0 :
        resultado = False
        resp_buscarUsuario_posicion = -1
    else :
        #archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
        #regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
        #tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivo//tamRegistros #calculo cantidad de registros
        
        for i in range (0, cantRegistros) :
            archLogicoUsuarios.seek(i*tamRegistros, 0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            
            nombreUsuario = str(regUsuarios.nombreUsuario)
            userdado = str(userdado.ljust(50," "))
            
            if nombreUsuario == userdado :
                resultado = True
                resp_buscarUsuario_posicion = i

            i = (i + 1)
            
    archLogicoUsuarios.close()
    return(resultado)

def buscarEmail(email : str) : #Devuelve un resultado
    
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_posicion, resp_buscarEmail_posicion
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    tamArchivo = os.path.getsize(archFisicoUsuarios)
    tamArchivo = int(tamArchivo)
    
    resultado = False
    
    if tamArchivo == 0 :
        resultado = False
        resp_buscarEmail_posicion = -1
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
            
            emailUsuario = str(regUsuarios.emailUsuario)
            emaildado = str(email.ljust(100," "))
            
            if emailUsuario == emaildado :
                resultado = True
                resp_buscarEmail_posicion = i

            i = (i + 1)
            
    archLogicoUsuarios.close()
    return(resultado)

def format_User(usuario) :
    usuario.codUsuario = usuario.codUsuario.ljust(6," ")
    usuario.nombreUsuario = usuario.nombreUsuario.ljust(50," ")
    usuario.claveUsuario = usuario.claveUsuario.ljust(8," ")
    usuario.emailUsuario = usuario.emailUsuario.ljust(100," ")
    usuario.telefonoUsuario = usuario.telefonoUsuario.ljust(100," ")
    return(usuario)

def crearUsuario(rol) :
    global roles, rojo, verde, amarillo, reset, roles, archFisicoUsuarios, resp_buscarUsuario_posicion 

    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    
    wl_cod = True
    while wl_cod == True :
        
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        
        if tamArchivo == 0 :
            codUser = "0"
            wl_cod = False
        else :
            archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
            regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
            cantRegistros = tamArchivo//tamRegistros #calculo cantidad de registros
            codUser = int(cantRegistros)
            codUser = str(codUser)
            wl_cod = False
    
    wl_user = True
    while wl_user == True :
        cleanScreen()
        
        username = input("\nIngrese Usuario: ")
        username = username.upper()
        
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
        email = email.upper()
        
        resultado = False
        
        if "@" in email :
            resultado = buscarEmail(email)
            
            if resultado == True :
                print(f"{amarillo}{rojo}El Email ingresado se ya encuentra registrado. {reset}")
                pausa()
            else :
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

    wl_rol = True
    while wl_rol == True:
        cleanScreen()
        
        if rol == "admin" :
            tipo = "0"
            wl_rol = False
        else :
            print("1 - Ceo\n2 - Pasajero")
            
            rolInput = input("Ingrese Rol: ")
            
            if rolInput == "1" or rolInput == "2" :
                tipo = str(rolInput)
                wl_rol= False
            else:
                opcionValida()
    
    wl_confirmar = True
    while wl_confirmar == True :
        cleanScreen()
        print("\n... CONFIRMACIÓN DE DATOS ...")
        print("Codigo de Usuario: ", codUser)
        print("Usuario: ", username)
        tipo_mostrar = int(tipo)
        print("Rol: ", roles[tipo_mostrar])
        print("E-mail: ", email)
        print("Telefono: ", phone)
        
        confirma = input('\nIngrese "S" para confirmar "N" para cancelar: ')
        confirma = confirma.upper()
        
        if confirma == "S" or confirma == "N" :
            if confirma == "S" :
                usuario = Usuarios()
                usuario.codUsuario = codUser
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
    # al finalizar revuelve el codigo de usuario

    global rojo, verde, amarillo, reset, resp_buscarUsuario_posicion, tamRegistros
    
    regUsuarios = Usuarios()
    
    informar = Log()
    cont = 0
    bandera = False
    while cont <= 3 and bandera == False :
        cleanScreen()
        cont = cont + 1
        username = input("\nIngrese Usuario: ")
        username = username.upper()
        password = getpass.getpass("\nIngrese Contraseña: ")
        password = password.ljust(8," ")
        
        resultado = buscarUsuario(username)
        
        if resultado == False or resp_buscarUsuario_posicion == -1 :
            print(f"{reset}{rojo}\n Usuario\Contraseña Incorrecta. {reset}")
            informar.estado = False
            pausa()
        
        if resultado == True :
            archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
            archLogicoUsuarios.seek(tamRegistros*resp_buscarUsuario_posicion,0) #posiciono puntero al inicio de archivo
            regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
            contraseña = regUsuarios.claveUsuario
            archLogicoUsuarios.close()

            if contraseña == password :
                informar.estado = True
                informar.usuario = regUsuarios
                bandera = True
            else :
                print(f"{reset}{rojo}\n Usuario\Contraseña Incorrecta. {reset}")
                informar.estado = False
                pausa()
    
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
    print("\n1-Gestión de Aerolíneas")
    print("2-Aprobar/Denegar Promociones")
    print("3-Gestión de Novedades")
    print("4-Reportes")
    print("5-Salir")

def menuGestionAerolineas() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE AEROLÍNEAS ...")
    print("\na- Crear Aerolínea")
    print("b- Modificar Aerolínea")
    print("c- Eliminar Aerolínea")
    print("d- Volver")
    
def menuGestionNovedades() :
    cleanScreen()
    print ("\n... MENU: GESTIÓN DE NOVEDADES ...")
    print ("\na- Alta de Novedad")
    print ("b- Editar Novedad")
    print ("c- Eliminar Novedad")
    print ("d- Ver Novedades")
    print ("e- Salir")

# SUB-MENU de Gestion de Vuelos, desde menu de CEO
def menu_gestion_de_vuelos() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE VUELOS ...")
    print("\na. Crear Vuelo")
    print("b. Modificar Vuelo")
    print("c. Eliminar Vuelo")
    print("d. Volver")

# SUB-MENU de Promociones, desde menu de CEO
def menu_gestion_de_promociones() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE PROMOCIONES ...")
    print("\na. Crear Promoción")
    print("b. Modificar Promoción")
    print("c. Eliminar Promoción")
    print("d. Volver")

# SUB-MENU de Reportes, desde menu de CEO
def menu_gestion_de_reportes_Ceo() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE REPORTES ...")
    print("\na. Reporte de Ventas de mi Aerolínea")
    print("b. Reporte de Ocupación de Vuelos de mi Aerolínea")
    print("c. Volver")

# MANU de CEO 
def menu_ceo() :
    cleanScreen()
    print ("\n... MENU CEO ...")
    print("\n1 - Gestión de Vuelos")
    print("2 - Gestión de Promociones")
    print("3 - Reportes")
    print("4 - Cerrar Sesión\n")

# SUB-MENU de gestion de Reservas de menu de Pasajeros.
def menu_gestion_reservas() :
    cleanScreen()
    print("\n... MENU: GESTIÓN DE RESERVAS ...")
    print("\na. Consultar Reservas")
    print("b. Cancelar/Confirmar Reservas")
    print("c. Volver")

# MENU de pasajeros
def menu_pasajero() :
    cleanScreen()
    print ("\n... MENU PASAJEROS ...")
    print("\n1 - Buscar Vuelos")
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
    
    global archFisicoAerolineas, archFisicoNovedades, archFisicoPromociones, archFisicoReservas, archFisicoUsuarios, archFisicoVuelos, tamRegistros, tamRegistrosAerolineas, tamRegistrosNovedades, tamRegistrosVuelos

    valida_aerolineas = os.path.exists(archFisicoAerolineas)
    valida_novedades = os.path.exists(archFisicoNovedades)
    valida_promociones = os.path.exists(archFisicoPromociones)
    valida_reservas = os.path.exists(archFisicoReservas)
    valida_usuarios = os.path.exists(archFisicoUsuarios)
    valida_vuelos = os.path.exists(archFisicoVuelos)
        
    if valida_aerolineas == False :
        archLogicoAerolineas = open(archFisicoAerolineas, "w+b")
        archLogicoAerolineas.close()
    else :
        tamArchivo = os.path.getsize(archFisicoAerolineas) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        if tamArchivo > 0 :
            archLogicoAerolineas = open(archFisicoAerolineas, "r+b")
            archLogicoAerolineas.seek(0,0) #posiciono puntero al inicio de archivo
            regAerolineas = pickle.load(archLogicoAerolineas) #Traigo primer usuario
            tamRegistrosAerolineas = archLogicoAerolineas.tell() #pregunto donde esta el puntero y guardo
            archLogicoAerolineas.close()
            
    if valida_novedades == False :
        archLogicoNovedades = open(archFisicoNovedades, "w+b")
        archLogicoNovedades.close()
    else :
        tamArchivo = os.path.getsize(archFisicoNovedades) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        if tamArchivo > 0 :
            archLogicoNovedades = open(archFisicoNovedades, "r+b")
            archLogicoNovedades.seek(0,0) #posiciono puntero al inicio de archivo
            regNovedades = pickle.load(archLogicoNovedades) #Traigo primer usuario
            tamRegistrosNovedades = archLogicoNovedades.tell() #pregunto donde esta el puntero y guardo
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
    else :
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        if tamArchivo > 0 :
            archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
            archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
            regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
            tamRegistros = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
            archLogicoUsuarios.close()
        
    if valida_vuelos == False :
        archLogicoVuelos = open(archFisicoVuelos, "w+b")
        archLogicoVuelos.close()
    else :
        tamArchivo = os.path.getsize(archFisicoVuelos) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        if tamArchivo > 0 :
            archLogicoVuelos = open(archFisicoVuelos, "r+b")
            archLogicoVuelos.seek(0,0) #posiciono puntero al inicio de archivo
            regVuelos = pickle.load(archLogicoVuelos) #Traigo primer usuario
            tamRegistrosVuelos = archLogicoVuelos.tell() #pregunto donde esta el puntero y guardo
            archLogicoVuelos.close()

def listUsuarios() :
    global archFisicoUsuarios, regUsuarios, roles
    
    cleanScreen()
    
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
    print("{:<6} {:<20} {:<13} {:<30} {:<15} {:<1}".format("COD", "USUARIO", "ROL","EMAIL","TELEFONO","ESTADO"))
    print("------------------------------------------------------------------------------------------------------")

    for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
        archLogicoUsuarios.seek(i*tamRegistro, 0)
        regUsuarios = pickle.load(archLogicoUsuarios)
        cod = regUsuarios.codUsuario
        nombreUsuario = regUsuarios.nombreUsuario[:20]
        tipo = int(regUsuarios.tipoUsuario)
        tipoUsuario = roles[tipo]
        emailUsuario = regUsuarios.emailUsuario[:30]
        telefonoUsuario = regUsuarios.telefonoUsuario[:15]
        estado = regUsuarios.estado
        
        print("{:<6} {:<20} {:<13} {:<30} {:<15} {:<1}".format(cod, nombreUsuario, tipoUsuario, emailUsuario, telefonoUsuario, estado))

    print("------------------------------------------------------------------------------------------------------")
    archLogicoUsuarios.close()
    print()
    pausa()

def uc() :
    global archFisicoUsuarios, regUsuarios
    
    cleanScreen()
    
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
    print("{:<6} {:<20} {:<8} {:<1}".format("COD", "USUARIO", "CONTRASEÑA", "ESTADO"))
    print("------------------------------------------------------------------------------------------------------")

    for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
        archLogicoUsuarios.seek(i*tamRegistro, 0)
        regUsuarios = pickle.load(archLogicoUsuarios)
        cod = regUsuarios.codUsuario
        nombreUsuario = regUsuarios.nombreUsuario[:20]
        claveUsuario = regUsuarios.claveUsuario
        estado = regUsuarios.estado
        
        print("{:<6} {:<20} {:<8} {:<1}".format(cod, nombreUsuario, claveUsuario, estado))

    print("------------------------------------------------------------------------------------------------------")
    archLogicoUsuarios.close()
    print()
    pausa()

def traerUser(posicion : int) :
    global archLogicoUsuarios, regUsuarios, tamRegistros
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    archLogicoUsuarios.seek(posicion*tamRegistros, 0)
    regUsuarios = pickle.load(archLogicoUsuarios)
    archLogicoUsuarios.close()
    return(regUsuarios)

def funC1A() :
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_posicion, resp_buscarEmail_posicion, roles, tamRegistros
    
    wl_func1a = True
    while wl_func1a == True :
        cleanScreen()
        print()
        print("1 - Modificar Usuario")
        print("2 - Listar Usuarios")
        print("3 - Salir")

        var_input = input("\nIngrese opcion: ")
        
        if var_input == "1" or var_input == "2" or  var_input == "3" :
            
            archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
            
            if var_input == "1" :
                wl_uno= True
                while wl_uno == True :
                    cleanScreen()
                    print()
                    print("1 - Buscar por Codigo de Usuario")
                    print("2 - Buscar por Usuario")
                    print("3 - Buscar por Email Usuario")

                    buscar = input("\nIngrese opcion: ")
                    
                    usuarioaeditar = Usuarios()
                
                    if buscar == "1" or buscar == "2" or buscar == "3" :
                        if buscar == "1" :
                            cleanScreen()
                            codigoBuscado = input("Ingrese Codigo de Usuario: ")
                            codigoBuscado = int(codigoBuscado)
                            usuarioaeditar = traerUser(codigoBuscado)
                        elif buscar == "2" :
                            cleanScreen()
                            usuarioBuscado = input("Ingrese Usuario: ")
                            usuarioBuscado = usuarioBuscado.upper()
                            resultado = buscarUsuario(usuarioBuscado)
                            posicion = resp_buscarUsuario_posicion
                            usuarioaeditar = traerUser(posicion)
                        elif buscar == "3" :
                            cleanScreen()
                            emailBuscado = input("Ingrese Email: ")
                            emailBuscado = emailBuscado.upper()
                            resultado =  buscarEmail(emailBuscado)
                            posicion = resp_buscarEmail_posicion
                            usuarioaeditar = traerUser(posicion)
                    else :
                        opcionValida()

                    cleanScreen()
                    print()
                    print("1 - Editar Rol de Usuario")
                    print("2 - Editar Estado de Usuario")
                    print("3 - Salir")
                    
                    wl_edita = input("\nIngrese opcion: ")
                    if wl_edita == "1" or wl_edita == "2" or wl_edita == "3" :
                        if wl_edita == "1" :
                            wl_rol = True
                            while wl_rol == True :
                                cleanScreen()
                                print("1 - Administrador")
                                print("2 - Ceo")
                                print("3 - Usuario")
                            
                                op_ingresado = input("\nIngrese Rol de Usuario: ")
                                
                                if op_ingresado == "1" or op_ingresado == "2" or op_ingresado == "3" :
                                    op_ingresado = int(op_ingresado)
                                    rolNuevo = roles[op_ingresado - 1]
                                    rolNuevo = rolNuevo.ljust(13," ")
                                    usuarioaeditar.tipoUsuario = rolNuevo
                                    
                                    
                    
                    
                                    wl_rol = False
                                    wl_uno = False
                                else :
                                    opcionValida()
                                    
                        elif wl_edita == "2" :
                            wl_estado = True
                            while wl_estado == True :
                                cleanScreen()
                                print("A - Activo")
                                print("B - Baja")

                                op_ingresado = input("\nIngrese Estado de Usuario: ")
                                op_ingresado = op_ingresado.upper()
                                
                                if op_ingresado == "A" or op_ingresado == "B" :
                                    usuarioaeditar.estado = op_ingresado
                                    wl_estado = False
                                    wl_uno = False
                                else :
                                    opcionValida()
                        else :
                            wl_uno = False
                    else :
                        opcionValida()
                        
                    print("Ahora voy a mandar info")
                    print(posicion)
                    pausa()
                    
                    archLogicoUsuarios.seek(posicion*tamRegistros,0)
                    pickle.dump(usuarioaeditar, archLogicoUsuarios)
                    archLogicoUsuarios.flush()
                    archLogicoUsuarios.close()
                
                    
                     
            elif var_input == "2" :
                listUsuarios()
            else :
                wl_func1a = False
        else :
            opcionValida()

# Inicio del sistema ===================================================================================================================

iniciodesistema = True

while iniciodesistema == True :
    cleanScreen()
    confirmarDB()
    menu_inicio()
    
    preSelect = input("\nSeleccione una opción: ")
    
    if preSelect == "1" or preSelect == "2" or preSelect == "3" or preSelect == "C1A" or preSelect == "LU" or preSelect == "LA" or preSelect == "UC" or preSelect == "PF" :
        if preSelect == "1" :
            registro_usuarios()
        elif preSelect == "2" :
            id_user = Log()
            id_user = iniciosesion()
            resultadologgueo = id_user.estado
            if resultadologgueo == True :
                accion(id_user)
        elif preSelect == "3" :
            iniciodesistema = False
        elif preSelect == "C1A" :
            funC1A()
        elif preSelect == "LU" :
            listUsuarios()
        elif preSelect == "LA" :
            listarAerolineas()
            pausa()
        elif preSelect == "UC" :
            uc()
        elif preSelect == "PF" :
            listarAerolineasActivas()
            pausa()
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

