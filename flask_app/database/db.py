import pymysql
import static.utils.validadores as utils
from flask import url_for

# Creamos las variables para la conexión a la base de datos

HOST = 'localhost'
PORT = 3306
DB = 'tarea2'
USER = 'cc5002'
PASSWD = 'programacionweb'
CHARSET = 'utf8'

def getConnection():
    conn = pymysql.connect(host=HOST, 
                           port=PORT, 
                           db=DB, 
                           user=USER, 
                           passwd=PASSWD, 
                           charset=CHARSET)
    return conn

#####################################
# Funciones para obtener cosas de la base de datos 
#####################################

#Creamos otra funcion para obtener todas las frutas y verduras de la base de datos
#y la retornamos en forma de diccionario/lista
def obtenerFrutasVerduras():
    query = "SELECT id, nombre FROM tipo_verdura_fruta"
    conn = getConnection()
    cursor = conn.cursor()
    
    cursor.execute(query)
    dictFrutasVerduras = {}
    dictFrutasVerduras['Frutas'] = []
    dictFrutasVerduras['Verduras'] = []
    frutasverduras = cursor.fetchall()
    
    #Hay que tener ojo si por que la id de las frutas es menor a 37
    #y la de las verduras es mayor, por lo que debemos separarlas
    #y ademas hay frutas y verduras duplicadas, por lo que debemos
    #sacarlas
    for opcion in frutasverduras:
        if opcion[0] <= 37:
            if opcion[1] not in dictFrutasVerduras['Frutas']:
                dictFrutasVerduras['Frutas'].append(opcion[1])
        else:
            if opcion[1] not in dictFrutasVerduras['Verduras']:
                dictFrutasVerduras['Verduras'].append(opcion[1])
    #El problema de esto es que la complejidad es O(n^2), pero como
    #n es muy pequeño, no deberia haber problemas, y lo otro es que si
    #se insertan nuevas frutas o verduras, puede cambiar el id 37, pero eso
    #es problema de como esta hecha la base de datos, no de nosotros xd
    
    #Antes de retornar ordenamos las listas para mayor legibilidad del usuario
    dictFrutasVerduras['Frutas'].sort()
    dictFrutasVerduras['Verduras'].sort()
    
    cursor.close()
    conn.close()
    
    return dictFrutasVerduras

#Creamos otra funcion para obtener todas las regiones y comunas de la base de datos
#y la retornamos en forma de diccionario
def obtenerRegionesComunas():
    queryRegiones = "SELECT id, nombre FROM region"
    queryComunas = "SELECT nombre FROM comuna WHERE region_id=%s"
    diccionario = {}
    
    conn = getConnection()
    cursor = conn.cursor()
    
    cursor.execute(queryRegiones)
    regiones = cursor.fetchall()
    for region in regiones:
        cursor.execute(queryComunas, (region[0],))
        comunas = cursor.fetchall()
        comunas = [comuna[0] for comuna in comunas]
        diccionario[region[1]] = comunas
    
    cursor.close()
    conn.close()
    
    return diccionario

#Finalmente necesitamos dos funciones para obtener estadisticas de la base de datos

#La primera funcion nos dara las estadisticas de los productos, queremos
#obtener el conteo de productos por tipo, fruta o verdura
def obtenerEstadisticasProductos():
    resultado = {}
    
    query = "select TVF.nombre, count(*) from producto_verdura_fruta PVF, tipo_verdura_fruta TVF where PVF.tipo_verdura_fruta_id = TVF.id group by TVF.nombre;"
    conn = getConnection()
    cursor = conn.cursor()
    
    cursor.execute(query)
    productos = cursor.fetchall()
    
    #Ahora simplemente contamos cuantas frutas y verduras hay
    for producto in productos:
        resultado[producto[0]] = producto[1]
    
    cursor.close()
    conn.close()
    
    return resultado

def obtenerEstadisticasPedidos():
    resultado = {}
    
    query = "SELECT C.nombre, count(*) FROM pedido P, comuna C WHERE P.comuna_id = C.id GROUP BY C.nombre;"
    conn = getConnection()
    cursor = conn.cursor()
    
    cursor.execute(query)
    productos = cursor.fetchall()
    
    #Ahora simplemente contamos cuantas frutas y verduras hay
    for producto in productos:
        resultado[producto[0]] = producto[1]
    
    cursor.close()
    conn.close()
    
    return resultado
    

#####################################
# Funciones para insertar productos #
#####################################

def insertarProducto(tipo, opciones, descripcion, fotos, comuna, nombre_productor, email_productor, celular_productor):
    query = "INSERT INTO producto (tipo, descripcion, comuna_id, nombre_productor, email_productor, celular_productor) VALUES (%s,%s,%s,%s,%s,%s)"
    conn = getConnection()
    cursor = conn.cursor()
    
    #No tenemos la id de la comuna, solo el nombre, por lo que buscamos la id en la tabla comuna
    cursor.execute("SELECT id FROM comuna WHERE nombre = %s", (comuna,))
    comuna_id = cursor.fetchone()[0]   #Ahora si tenemos la id de la comuna
    
    #Aca ya no hay problema con ejecutar un query con parametros, ya que no se esta concatenando strings
    #y ademas todos los datos estan validados
    cursor.execute(query, (tipo, descripcion, comuna_id, nombre_productor, email_productor, celular_productor))
    
    #Ahora obtendremos el id del producto que acabamos de insertar, por que lo usaremos
    #en dos inserciones mas
    cursor.execute("SELECT LAST_INSERT_ID()")
    id_producto = cursor.fetchone()[0]
    
    conn.commit()
    cursor.close()
    conn.close()

    #Una vez que insertamos el producto sacamos su id y termianmos de insertar los datos
    #insertamos el tipo de verdura o fruta y las fotos
    insertarProductoFrutaVerdura(id_producto, opciones)
    insertarFoto(id_producto, fotos)
    
    
def insertarProductoFrutaVerdura(id_producto, tipo_verdura_fruta):
    query = "INSERT INTO producto_verdura_fruta (producto_id, tipo_verdura_fruta_id) VALUES (%s,%s)"
    conn = getConnection()
    cursor = conn.cursor()
    
    #Antes de hacer la insercion, es importante ver que tipo_verdura_fruta es una lista
    #de strings, por lo que debemos insertar cada uno de ellos
    for tipo in tipo_verdura_fruta:
        #primero obtenemos el id del tipo de verdura o fruta
        cursor.execute("SELECT id FROM tipo_verdura_fruta WHERE nombre = %s", (tipo,))
        id_tipo = cursor.fetchone()[0]
        
        #Ahora si insertamos el producto con el tipo de verdura o fruta
        cursor.execute(query, (id_producto, id_tipo))
        
    conn.commit()
    cursor.close()
    conn.close()
    
def insertarFoto(id_producto, fotos):
    query = 'INSERT INTO foto (ruta_archivo, nombre_archivo, producto_id) VALUES (%s,%s,%s)'
    conn = getConnection()
    cursor = conn.cursor()
    
    #Aca al igual que con el tipo de verdura o fruta, foto es una lista de strings de fotos
    #por lo que debemos insertar cada una de ellas
    #la ruta de archivos sera la misma para todas las fotos, por lo que no es necesario
    #hacer una consulta a la base de datos ni usar un for ni nada por el estilo
    ruta = 'static/fotos'
    
    for foto in fotos:
        #Simplemente insertamos la foto
        cursor.execute(query, (ruta, foto, id_producto))
    
    conn.commit()
    cursor.close()
    conn.close()

#Aca buscaremos en la base de datos todos los productos que se han insertado
def obtenerProductos(idx=1):
    #Creamos la lista con los elementos que devolveremos y cosas necesarias
    listaResultado = []
    conn = getConnection()
    cursor = conn.cursor()
    
    #Creamos las querys necesarias
    queryProductos = "SELECT id, tipo, descripcion, comuna_id, nombre_productor, email_productor, celular_productor FROM producto ORDER BY id"
    queryProductosOpciones = "SELECT TVF.nombre FROM tipo_verdura_fruta TVF, producto_verdura_fruta PVF WHERE TVF.id=PVF.tipo_verdura_fruta_id AND PVF.producto_id=%s"
    queryProductosFotos = "SELECT ruta_archivo, nombre_archivo FROM foto WHERE producto_id=%s"
    
    #Buscamos todos los elementos
    cursor.execute(queryProductos)
    #Los guardamos en una lista para poder recorrerlos y buscar sus opciones y fotos
    productos = cursor.fetchall()
    
    #Ahora por cada elemento vamos a ver sus opciones escogidas y sus fotos
    for producto in productos:
        #Obtenemos el tipo del producto
        tipo = producto[1].title()
        
        #Primero dada el id de la comuna obtenemos la region y el nombre de la comuna
        cursor.execute("SELECT R.nombre FROM comuna C, region R WHERE R.id = C.region_id AND C.id=%s", (producto[3],))
        region = cursor.fetchone()[0]
        cursor.execute("SELECT nombre FROM comuna WHERE id=%s", (producto[3],))
        comuna = cursor.fetchone()[0]
        
        #Primero obtenemos las opciones
        cursor.execute(queryProductosOpciones, (producto[0],))
        opciones = cursor.fetchall()
        
        #Ahora obtenemos las fotos, y como son varias, por simplicidad
        #simplemente tomo la primera
        cursor.execute(queryProductosFotos, (producto[0],))
        fotos = cursor.fetchone()
        #Esto nos da el nombre de la foto y su ruta, por lo que simplemente
        #lo concatenamos para tener la ruta completa
        fotos = fotos[0] + '/' + fotos[1]
        
        #Ahora que tenemos todas las opciones y fotos asociadas a un producto
        #creamos el producto final y lo añadimos a la lista
        for opcion in opciones:
            prod = utils.Producto(tipo, opcion[0], region, comuna, fotos)
        
            #Ahora que tenemos todas las opciones y fotos, las guardamos en un solo elemento
            listaResultado.append(prod)
    
    cursor.close()
    conn.close()
    
    return listaResultado[(idx-1)*5 : idx*5]

#Ahora haremos la misma funcion pero para obtener el numero de productos
def contarProductos():
    #Creamos la lista con los elementos que devolveremos y cosas necesarias
    listaResultado = []
    conn = getConnection()
    cursor = conn.cursor()
    
    #Creamos las querys necesarias
    queryProductos = "SELECT id, tipo FROM producto ORDER BY id"
    queryProductosOpciones = "SELECT TVF.nombre FROM tipo_verdura_fruta TVF, producto_verdura_fruta PVF WHERE TVF.id=PVF.tipo_verdura_fruta_id AND PVF.producto_id=%s"
    
    #Buscamos todos los elementos
    cursor.execute(queryProductos)
    #Los guardamos en una lista para poder recorrerlos y buscar sus opciones y fotos
    productos = cursor.fetchall()
    
    #Ahora por cada elemento vamos a ver sus opciones escogidas y sus fotos
    for producto in productos:
        #Obtenemos el tipo del producto
        tipo = producto[1].title()
        
        #Primero obtenemos las opciones
        cursor.execute(queryProductosOpciones, (producto[0],))
        opciones = cursor.fetchall()

        #Ahora que tenemos todas las opciones y fotos asociadas a un producto
        #creamos el producto final y lo añadimos a la lista
        for opcion in opciones:
            prod = [tipo, opcion]
        
            #Ahora que tenemos todas las opciones y fotos, las guardamos en un solo elemento
            listaResultado.append(prod)
    
    cursor.close()
    conn.close()
    
    return len(listaResultado)

#####################################
# Funciones para insertar pedidos #
#####################################

def insertarPedido(tipo, opciones, descripcion, comuna, nombre_comprador, email_comprador, celular_comprador):
    query = "INSERT INTO pedido (tipo, descripcion, comuna_id, nombre_comprador, email_comprador, celular_comprador) VALUES (%s,%s,%s,%s,%s,%s)"
    conn = getConnection()
    cursor = conn.cursor()
    
    #Nuevamente como en producto, tenemos el nombre de la comuna, por lo que debemos
    #buscar su id
    #No tenemos la id de la comuna, solo el nombre, por lo que buscamos la id en la tabla comuna
    cursor.execute("SELECT id FROM comuna WHERE nombre = %s", (comuna,))
    comuna_id = cursor.fetchone()[0]   #Ahora si tenemos la id de la comuna
    
    #Aca ya no hay problema con ejecutar un query con parametros, ya que no se esta concatenando strings
    #y ademas todos los datos estan validados
    cursor.execute(query, (tipo, descripcion, comuna_id, nombre_comprador, email_comprador, celular_comprador))
    
    cursor.execute("SELECT LAST_INSERT_ID()")
    id_producto = cursor.fetchone()[0]
    
    conn.commit()
    cursor.close()
    conn.close()
    
    #Una vez que insertamos el producto sacamos su id y termianmos de insertar los datos de las opciones
    insertarPedidoFrutaVerdura(id_producto, opciones)

def insertarPedidoFrutaVerdura(id_pedido, tipo_verdura_fruta):
    query = "INSERT INTO pedido_verdura_fruta (tipo_verdura_fruta_id, pedido_id) VALUES (%s,%s)"
    conn = getConnection()
    cursor = conn.cursor()
    
    for tipo in tipo_verdura_fruta:
        cursor.execute("SELECT id FROM tipo_verdura_fruta WHERE nombre = %s", (tipo,))
        id_tipo = cursor.fetchone()[0]
        cursor.execute(query, (id_tipo, id_pedido))
        
    conn.commit()
    cursor.close()
    conn.close()


def obtenerPedidos(idx=1):
    #Creamos la lista con los elementos que devolveremos y cosas necesarias
    listaResultado = []
    conn = getConnection()
    cursor = conn.cursor()
    
    #Creamos las querys necesarias
    queryProductos = "SELECT * FROM pedido ORDER BY id"
    queryProductosOpciones = "SELECT TVF.nombre FROM tipo_verdura_fruta TVF, pedido_verdura_fruta PVF WHERE TVF.id=PVF.tipo_verdura_fruta_id AND PVF.pedido_id=%s"
    
    #Buscamos todos los elementos
    cursor.execute(queryProductos)
    #Los guardamos en una lista para poder recorrerlos y buscar sus opciones y fotos
    productos = cursor.fetchall()
    
    #Ahora por cada elemento vamos a ver sus opciones escogidas y sus fotos
    for producto in productos:
        #Obtenemos el tipo del producto
        tipo = producto[1].title()
        nombre_productor = producto[4].title()
        
        #Primero dada el id de la comuna obtenemos la region y el nombre de la comuna
        cursor.execute("SELECT R.nombre FROM comuna C, region R WHERE R.id = C.region_id AND C.id=%s", (producto[3],))
        region = cursor.fetchone()[0]
        cursor.execute("SELECT nombre FROM comuna WHERE id=%s", (producto[3],))
        comuna = cursor.fetchone()[0]
        
        #Primero obtenemos las opciones
        cursor.execute(queryProductosOpciones, (producto[0],))
        opciones = cursor.fetchall()
        
        #Ahora que tenemos todas las opciones y fotos asociadas a un producto
        #creamos el producto final y lo añadimos a la lista
        for opcion in opciones:
            prod = utils.Pedido(tipo, opcion[0], region, comuna, nombre_productor)
        
            #Ahora que tenemos todas las opciones y fotos, las guardamos en un solo elemento
            listaResultado.append(prod)
    
    cursor.close()
    conn.close()
    
    return listaResultado[(idx-1)*5 : idx*5]

def contarPedidos():
    #Creamos la lista con los elementos que devolveremos y cosas necesarias
    listaResultado = []
    conn = getConnection()
    cursor = conn.cursor()
    
    #Creamos las querys necesarias
    queryProductos = "SELECT id, tipo FROM pedido ORDER BY id"
    queryProductosOpciones = "SELECT TVF.nombre FROM tipo_verdura_fruta TVF, pedido_verdura_fruta PVF WHERE TVF.id=PVF.tipo_verdura_fruta_id AND PVF.pedido_id=%s"
    
    #Buscamos todos los elementos
    cursor.execute(queryProductos)
    #Los guardamos en una lista para poder recorrerlos y buscar sus opciones y fotos
    productos = cursor.fetchall()
    
    #Ahora por cada elemento vamos a ver sus opciones escogidas y sus fotos
    for producto in productos:
        #Obtenemos el tipo del producto
        tipo = producto[1].title()
        
        #Primero obtenemos las opciones
        cursor.execute(queryProductosOpciones, (producto[0],))
        opciones = cursor.fetchall()

        #Ahora que tenemos todas las opciones y fotos asociadas a un producto
        #creamos el producto final y lo añadimos a la lista
        for opcion in opciones:
            prod = [tipo, opcion]
        
            #Ahora que tenemos todas las opciones y fotos, las guardamos en un solo elemento
            listaResultado.append(prod)
    
    cursor.close()
    conn.close()
    
    return len(listaResultado)