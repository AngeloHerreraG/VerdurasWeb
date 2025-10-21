import re
import filetype
import database.db as db

#Creamos las dos clases para la base de datos
class Producto:
    def __init__(self, tipo, producto, region, comuna, foto):
        self.tipo = tipo
        self.producto = producto
        self.region = region
        self.comuna = comuna
        self.foto = foto
        
class Pedido:
    def __init__(self, tipo, producto, region, comuna, comprador):
        self.tipo = tipo
        self.producto = producto
        self.region = region
        self.comuna = comuna
        self.comprador = comprador
    
#Y voy a crear una clase maestra para poder tener toda la info
#de un producto o pedido en un solo lugar, en caso de tener que 
#hacer una busqueda o enviar la info a otra pagina
class Info:
    def __init__(self, tipo, opciones:list, descripcion, region, comuna, foto:list, nombre, email, telefono):
        self.tipo = tipo
        self.opciones = opciones
        self.descripcion = descripcion
        self.region = region
        self.comuna = comuna
        self.foto = foto
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        
        #booleanos que indican si la info es valida
        self.tipo_valido = False
        self.opciones_valido = False
        self.descripcion_valido = False
        self.region_valido = False
        self.comuna_valido = False
        self.foto_valido = False
        self.nombre_valido = False
        self.email_valido = False
        self.telefono_valido = False
        
        #mensajes de error para cada campo
        self.tipo_error = 'Escoge entre Fruta o Verdura'
        self.opciones_error = 'Escoge entre 1 a 5 opciones'
        self.descripcion_error = 'Demasiado largo, maximo 1000 caracteres'
        self.region_error = 'Escoge una region'
        self.comuna_error = 'Escoge una comuna'
        self.foto_error = 'Debes subir al menos una foto'
        self.nombre_error = 'El nombre debe tener entre 3 y 80 caracteres'
        self.email_error = 'El correo no es valido'
        self.telefono_error = 'El formato del telefono no es valido'
        
    
    #Validaremos solo en caso de que producto o pedido no sea valido
    def validar(self):
        self.tipo_valido = validarTipo(self.tipo)
        self.opciones_valido = validarOpciones(self.opciones)
        self.descripcion_valido = validarDescripcion(self.descripcion)
        self.region_valido = validarRegion(self.region)
        self.comuna_valido = validarComuna(self.comuna)
        self.foto_valido = validarFotos(self.foto)
        self.nombre_valido = validarNombre(self.nombre)
        self.email_valido = validarEmail(self.email)
        self.telefono_valido = validarTelefono(self.telefono)
          
#Y ahora vamos a crear las validaciones para los productos
def validarProducto(tipo, opciones, descripcion, fotos, region, comuna, nombre, email, telefono):
    return validarTipo(tipo)               and\
           validarOpciones(opciones)       and\
           validarDescripcion(descripcion) and\
           validarFotos(fotos)             and\
           validarRegion(region)           and\
           validarComuna(comuna)           and\
           validarNombre(nombre)           and\
           validarEmail(email)             and\
           validarTelefono(telefono)
           
#Y ahora vamos a crear las validaciones para los pedidos, la 
#diferencia es que no se necesita validar las fotos, por lo que 
#podemos reutilizar funciones

def validarPedido(tipo, opciones, descripcion, region, comuna, nombre, email, telefono):
    return validarTipo(tipo)               and\
           validarOpciones(opciones)       and\
           validarDescripcion(descripcion) and\
           validarRegion(region)           and\
           validarComuna(comuna)           and\
           validarNombre(nombre)           and\
           validarEmail(email)             and\
           validarTelefono(telefono)
        
def validarTipo(tipo):
    #El tipo de producto debe ser Fruta o Verdura
    return tipo in ['fruta', 'verdura']

def validarOpciones(opciones):
    #Opciones es una lista con las opciones
    #Se deben escoger entre 1 y 5 opciones y las opciones
    #deben estar en la lista
    con = db.getConnection()
    cur = con.cursor()
    cur.execute('SELECT nombre FROM tipo_verdura_fruta')
    frutasVerduras = cur.fetchall()
    frutasVerduras = [opcion[0] for opcion in frutasVerduras]
    con.close()
    for opcion in opciones:
        if opcion not in frutasVerduras:
            return False
    return len(opciones) in range(1,6)

def validarDescripcion(descripcion):
    #Aca no hay mucho que validar
    return len(descripcion) < 1000

def validarFotos(fotos: list):
    #Debemos tener mucho cuidado con los archivos, por que pueden
    #aun que sean imagenes, pueden tener codigo malicioso o ser 
    #demasiado pesados y botar el servidor
    ALLOWED_EXTENSIONS = ['png', 'jpg', 'jpeg']
    ALLOWED_MIMETYPES = ['image/png', 'image/jpeg']
    
    #Primero chequeamos si se subieron fotos, fotos es una lista
    #de archivos, por lo que si no se subio nada, la lista sera vacia
    if not fotos:
        return False
    
    #Luego chequeamos si la pagina subio un archivo vacio, aun que
    #no es tan necesario por que con flask directamente
    #filtro que ningun archivo sea vacio, pero por si acaso
    for foto in fotos:
        # print(foto)
        if foto.filename == '':
            return False
    
    #Ahora chequeamos si el archivo es una imagen
    for foto in fotos:
        file_type_guess = filetype.guess(foto)
        if file_type_guess.extension not in ALLOWED_EXTENSIONS:
            print(1)
            return False
        if file_type_guess.mime not in ALLOWED_MIMETYPES:
            print(2)
            return False
    return True

def validarRegion(region):
    #Se debe escoger una region de la lista
    #Obtenemos la lista
    con = db.getConnection()
    cur = con.cursor()
    cur.execute('SELECT nombre FROM region')
    regiones = cur.fetchall()
    regiones = [region[0] for region in regiones]
    con.close()
    #Chequeamos si la region esta en la lista
    return region in regiones  

def validarComuna(comuna):
    #Se debe escoger una comuna de la lista
    #obtenemos la lista
    con = db.getConnection()
    cur = con.cursor()
    cur.execute('SELECT nombre FROM comuna')
    comunas = cur.fetchall()
    comunas = [comuna[0] for comuna in comunas]
    con.close()
    #Chequeamos si la comuna esta en la lista
    return comuna in comunas

def validarNombre(nombre: str):
    #El nombre debe tener entre 3 y 80 caracteres
    #No hay restricciones sobre si puede tener numeros
    #o caracteres especiales
    return len(nombre) in range(3,81)

def validarEmail(email: str):
    #El email debe tener un y solo un @
    #tambien debe tener al menos un punto, y este debe estar
    #despues del @
    return bool(re.search(r'@\w+\.', email))

def validarTelefono(telefono: int):
    #El telefono debe tener 9 digitos y 
    #no se deben aceptar letras, pero puede tener espacios
    #entremedio sin problemas
    telefono = telefono.replace(' ', '')
    return len(telefono) == 9 and telefono.isdigit()