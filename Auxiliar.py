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
roles = ["ADMINISTRADOR", "CEO", "USUARIO"]   #  VERIFICAR SI SE USA, SINO BORAR ARRAY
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

resp_buscarUsuario_posicion = -1
resp_buscarEmail_posicion = -1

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

    
listUsuarios()
print("Fin de Programa")
pausa()