# LIBRERIAS
import getpass
import datetime
from datetime import datetime
import os
import os.path
import io
import pickle


archFisicoAerolineas = "C:\\tp3\\aerolineas.dat"
archFisicoNovedades = "C:\\tp3\\novedades.dat"
archFisicoPromociones = "C:\\tp3\\promociones.dat"
archFisicoReservas = "C:\\tp3\\reservas.dat"
archFisicoUsuarios = "C:\\tp3\\usuarios.dat"
archFisicoVuelos = "C:\\tp3\\vuelos.dat"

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

def pausa():

#PAUSA de programa,
#por medio de un Input a una variable se genera una parada de sistema,
#hasta que el usuario ingrese algo por medio de teclado

    global varpausa
    varpausa = input("\nPresione Enter para continuar")

def cleanScreen() :
# cleanScreen función de limpiar la pantalla
# cada vez que se la llame va a limpiar la consola
    
    os.system("cls")

def opcionValida() :
# esta funcion va a imprimir en pantalla un cartel de de aviso 
# solicitando el ingreso de opcion valida.
# se utiliza en los IF de validacion de entrada de datos...    
    
    print(f"{amarillo}{rojo} Ingrese Opción Valida. {reset}")
    pausa()

def buscarUsuario(userdado) :
    
    global archLogicoUsuarios, regUsuarios, resp_buscarUsuario_estado, resp_buscarUsuario_posicion
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    tamArchivo = os.path.getsize(archFisicoUsuarios)
    tamArchivo = int(tamArchivo)
    
    if tamArchivo == 0 :
        resp_buscarUsuario_estado = False
        resp_buscarUsuario_posicion = -17
    else :
        archLogicoUsuarios.seek(0,0) #posiciono puntero al inicio de archivo
        regUsuarios = pickle.load(archLogicoUsuarios) #Traigo primer usuario
        tamRegistro = archLogicoUsuarios.tell() #pregunto donde esta el puntero y guardo
        tamArchivo = os.path.getsize(archFisicoUsuarios) #pregunto tamaño de archivo
        tamArchivo = int(tamArchivo) #convierto en entero tamaño de archivo
        cantRegistros = tamArchivo//tamRegistro #calculo cantidad de registros
        
        busqueda_flag = False

        for i in range (0, cantRegistros) : #recorro archivo buscando al usuario
            archLogicoUsuarios.seek(i*tamRegistro, 0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            datotraido = regUsuarios.nombreUsuario
            
            userdado = user.ljust(50," ")
            datotraido = datotraido.ljust(50," ")
            
            if busqueda_flag == False :
            
                if userdado == datotraido :
                    resp_buscarUsuario_estado = False
                    resp_buscarUsuario_posicion = i
                    busqueda_flag == True
                else :
                    resp_buscarUsuario_estado = False
                    resp_buscarUsuario_posicion = -17
        
    archLogicoUsuarios.close()

def format_User(usuario) :
    usuario.nombreUsuario = usuario.nombreUsuario.ljust(50," ")
    usuario.claveUsuario = usuario.claveUsuario.ljust(8," ")
    usuario.tipoUsuario = usuario.tipoUsuario.ljust(13," ")
    usuario.emailUsuario = usuario.emailUsuario.ljust(100," ")
    usuario.telefonoUsuario = usuario.telefonoUsuario.ljust(100," ")

    return(usuario)

def crearUsuario(rol) :
    global roles, rojo, verde, amarillo, reset, roles, archFisicoUsuarios, resp_buscarUsuario_estado, resp_buscarUsuario_posicion

    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
    
    wl_user = True
    while wl_user == True :
        cleanScreen()
        username = input("\nIngrese Usuario: ")
        longUser = len(username)
        
        print("Ahora va a buscar")
        buscarUsuario(username)
        print("Ahora va a entrar al If")
        pausa()
        if longUser > 0 and resp_buscarUsuario_estado == False :
            wl_user = False
        else :
            if resp_buscarUsuario_estado == True :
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
        
        confirma = input('\nIngrese "S" para confirmar "N" para cancelar.')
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

# Inicio del sistema ===================================================================================================================

iniciodesistema = True

while iniciodesistema == True :
    cleanScreen()
    confirmarDB()
    menu_inicio()
    
    preSelect = input("\nSeleccione una opción: ")
    
    if preSelect == "1" or preSelect == "2" or preSelect == "3" or preSelect == "C1A" :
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
