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


# CLASES  ==============================================================================================================================

class Usuarios :
    def __init__(self):
        #self.codUsuario = 0
        self.nombreUsuario = ""
        self.claveUsuario = ""
        self.tipoUsuario = "" # Administrador, Ceo de Aerolinea, Usuario
        self.emailUsuario = ""
        self.telefonoUsuario = ""

class Aerolineas :
    def __init__(self):
        #self.codAerolinea = 0
        self.nombreAerolinea = ""
        self.codigoIATA = ""
        self.descripcionAerolinea = ""
        self.codPais = ""
        self.idAutor = 0
        self.estado = 0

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

class Reservas :
    def __init__(self):
        #self.codReserva = 0
        self.codUsuario = 0
        self.codVuelo = 0
        self.fechaReserva= ""
        self.estadoReserva = "" #Pendiente de Pago, Confirmada, Cancelada

class Novedades :
    def __init__(self):
        #self.codNovedades = 0
        self.textoNovedad = ""
        self.fechaPublicacionNovedad = ""
        self.fechaExpiracionNovedad = ""
        self.idAutor = 0

class Promociones :
    def __init__(self):
        #self.codPromocion = 0
        self.descripcionPromocion = ""
        self.descuentoPromocion = 0.00
        self.codAerolinea = 0
        self.estadoPromocion = "" # Pendiente, Aprobada, Denegada
        self.idAutor = 0
 
regAerolineas = Aerolineas()
regNovedades = Novedades()
regPromociones = Promociones()
regReservas = Reservas()
regUsuarios = Usuarios()
regVuelos = Vuelos()

class Existe :
    def __init__(self):
        self.existe = False
        self.posicion = 0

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

def buscarUsuario(userName) :
    global archLogicoUsuarios, regUsuarios
    
    archLogicoUsuarios = open(archFisicoUsuarios, "r+b")
       
    tamRegistro = int(archLogicoUsuarios.tell())
    tamArchivo = int(os.path.getsize(archFisicoUsuarios))
    
    
    if tamArchivo != 0:
        cantRegistros = int(tamArchivo/tamRegistro)
        busqueda = True
        while busqueda == True :
            archLogicoUsuarios.seek(0,0)
            regUsuarios = pickle.load(archLogicoUsuarios)
            posicion = posicion + 1
            if regUsuarios.nombreUsuario == userName :
                respuesta = True
                busqueda = False
            
    else :
        respuesta = False
        posicion = -1
        
    archLogicoUsuarios.close()    
    return(respuesta, posicion)




var = "administrador"
largo = len(var)
print(largo)
var = input()

