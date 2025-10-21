from flask import Flask, request, render_template, redirect, url_for, session, jsonify
from werkzeug.utils import secure_filename
import cryptography #Necesaria para el cifrado de contraseñas
import static.utils.validadores as utils
import database.db as db
import filetype
import hashlib
import math
import json
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/fotos'

app.secret_key = "D3540ll0 W3b"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if request.form['boton'] == 'agregar_ped':
            return redirect(url_for('añadir_pedido'))
        if request.form['boton'] == 'ver_ped':
            return redirect(url_for('ver_pedidos'))
        if request.form['boton'] == 'agregar_pdt':
            return redirect(url_for('añadir_producto'))
        if request.form['boton'] == 'ver_pdt':
            return redirect(url_for('ver_productos'))
        if request.form['boton'] == 'estadisticas':
            return redirect(url_for('ver_estadisticas'))
    return render_template('index/index.html')

#Ahora hacemos lo mismo que hicimos en la tarea pasada pero con los pedidos
@app.route('/Agregar_Pedido', methods=['GET', 'POST'])
def añadir_pedido():
    regionesycomunas = db.obtenerRegionesComunas()
    opcionesfrutasverduras = db.obtenerFrutasVerduras()
    RyC = json.dumps(regionesycomunas)
    OFyV = json.dumps(opcionesfrutasverduras)
    
    if request.method == 'POST':
        if request.form['boton'] == 'volver':
            return redirect(url_for('index'))
        
        if request.form['boton'] == 'añadir':
            tipo = request.form.get("tipo de producto")
            opciones = request.form.getlist("fruta")
            opciones += request.form.getlist("verdura")
            descripcion = request.form.get("descripcion")
            region = request.form.get("region")
            comuna = request.form.get("comuna")
            nombre = request.form.get("nombre")
            email = request.form.get("mail")
            telefono = request.form.get("telefono")
            
            if utils.validarPedido(tipo, opciones, descripcion, region, comuna, nombre, email, telefono):
                db.insertarPedido(tipo, opciones, descripcion, comuna, nombre, email, telefono)
                return render_template('index/index.html', mensaje="Pedido añadido")
            else:
                return render_template('add_pedido/agregar-pedido.html', opciones=OFyV, lugares=RyC)
        
    return render_template('add_pedido/agregar-pedido.html', opciones=OFyV, lugares=RyC)


@app.route('/Agregar_Producto', methods=['GET', 'POST'])
def añadir_producto():
    regionesycomunas = db.obtenerRegionesComunas()
    opcionesfrutasverduras = db.obtenerFrutasVerduras()
    RyC = json.dumps(regionesycomunas)
    OFyV = json.dumps(opcionesfrutasverduras)
    
    if request.method == 'POST':
        if request.form.get("boton") == 'volver':
            return redirect(url_for('index'))
        
        if request.form['boton'] == 'añadir':
            tipo = request.form.get("tipo de producto")
            opciones = request.form.getlist("fruta")
            opciones += request.form.getlist("verdura")
            descripcion = request.form.get("descripcion")
            fotos = request.files.getlist("foto")
            fotos = [foto for foto in fotos if foto.filename != '']
            region = request.form.get("region")
            comuna = request.form.get("comuna")
            nombre = request.form.get("nombre")
            email = request.form.get("mail")
            telefono = request.form.get("telefono")
            
            if utils.validarProducto(tipo, opciones, descripcion, fotos, region, comuna, nombre, email, telefono):
                Fotos = []  
                for foto in fotos:
                    _filename = hashlib.sha256(secure_filename(foto.filename).encode('utf-8')).hexdigest()
                    _extension = filetype.guess(foto).extension
                    img_filename = f"{_filename}.{_extension}"
                    Fotos.append(img_filename)
                    foto.save(os.path.join(app.config['UPLOAD_FOLDER'], img_filename))
                    
                db.insertarProducto(tipo, opciones, descripcion, Fotos, comuna, nombre, email, telefono)
                return render_template('index/index.html', mensaje="Producto añadido")
            
            else:
                return render_template('add_producto/agregar-producto.html', opciones=OFyV, lugares=RyC)
            
    return render_template('add_producto/agregar-producto.html', opciones=OFyV, lugares=RyC)


@app.route('/Ver_Pedidos', methods=['GET', 'POST'])
def ver_pedidos():
    listaPedidos = []
    indice = 1
    #Tenemos el caso borde en que hay 0 elementos, por lo que 
    #debemos ver si es 0 lo ponemos en 1
    maximasPagina = max(1, math.ceil(db.contarPedidos() / 5))
    
    if request.method == 'GET':
        listaPedidos = db.obtenerPedidos(indice)
        if listaPedidos:
            return render_template('ver_pedido/ver-pedidos.html', lista=listaPedidos, nPagina=indice, maxPag=maximasPagina)
        else:
            return render_template('ver_pedido/ver-pedidos.html', nPagina=indice, maxPag=maximasPagina)
        
    if request.method == 'POST':
        if request.form.get('boton') == 'volver':
            return redirect(url_for('index'))
        
        if request.form.get('boton')  == 'ver':
            #Primero obtenemos el id del producto seleccionado
            tipo = request.form.get('tipo')
            opciones = request.form.get('producto')
            region = request.form.get('region')
            comuna = request.form.get('comuna')
            nombre = request.form.get('nombre')
            
            #Ahora metemos los datos en un objeto info
            info = utils.Info(tipo, opciones, '', region, comuna, [], nombre, '', '')
            return render_template('info_pedido/informacion-pedido.html', info=info)
        
        #Si queremos ver los 5 elementos anteriores de la lista
        if request.form.get('boton') == 'anterior':
            #Obtenemos el indice actual de la pagina
            indice = int(request.form.get('nPagina'))
            indice -= 1
            listaProductos = db.obtenerPedidos(indice)
            return render_template('ver_pedido/ver-pedidos.html', lista=listaProductos, nPagina=indice, maxPag=maximasPagina)

        #Si queremos ver los 5 elementos siguientes de la lista
        if request.form.get('boton') == 'siguiente':
            #Obtenemos el indice actual de la pagina
            indice = int(request.form.get('nPagina'))
            indice += 1
            listaProductos = db.obtenerPedidos(indice)
            return render_template('ver_pedido/ver-pedidos.html', lista=listaProductos, nPagina=indice, maxPag=maximasPagina)


@app.route('/Ver_Productos', methods=['GET', 'POST'])
def ver_productos():
    # Aca tambien tenemos un get, pues tenemos que obtener de la base
    # de datos los productos que se mostraran en la pagina
    listaProductos = []
    indice = 1
    maximasPagina = max(1, math.ceil(db.contarProductos() / 5))
    
    if request.method == 'GET':
        #lo primero sera pedirle a la base de datos los productos
        listaProductos = db.obtenerProductos(indice)
        
        # #Ahora que tenemos la lista vamos a ver si hay elementos
        if listaProductos:
            #Si hay elementos simplemente se mandan a la pagina, la funcion obtenerProductos
            #ya nos devuelve una lista de objetos Producto correcamente asignados
            return render_template('ver_producto/ver-productos.html', lista=listaProductos, nPagina=indice, maxPag=maximasPagina)
            
        #Si no hay productos todavia en la base de datos entonces no le mandamos nada
        else:
            return render_template('ver_producto/ver-productos.html', nPagina=indice, maxPag=maximasPagina)
    
    if request.method == 'POST':
        #si se presiona el boton de volver, se redirige a la pagina principal
        if request.form.get('boton')  == 'volver':
            return redirect(url_for('index'))
        
        #Si se presiona cualquier fila entonces se manda a la pagina de informacion del producto
        #con los datos del producto seleccionado
        if request.form.get('boton')  == 'ver':
            #Primero obtenemos el id del producto seleccionado
            tipo = request.form.get('tipo')
            opciones = request.form.get('producto')
            region = request.form.get('region')
            comuna = request.form.get('comuna')
            foto = request.form.get('fotos')
            
            #Ahora metemos los datos en un objeto info
            info = utils.Info(tipo, opciones, '', region, comuna, [foto], '', '', '')
            return render_template('info_producto/informacion-producto.html', info=info)

        #Si queremos ver los 5 elementos anteriores de la lista
        if request.form.get('boton') == 'anterior':
            #Obtenemos el indice actual de la pagina
            indice = int(request.form.get('nPagina'))
            #Le podemos restar uno sin problemas por que con jinja pusimos la restriccion de que 
            #el boton no se puede presionar si estamos en la primera pagina
            indice -= 1
            listaProductos = db.obtenerProductos(indice)
            return render_template('ver_producto/ver-productos.html', lista=listaProductos, nPagina=indice, maxPag=maximasPagina)

        #Si queremos ver los 5 elementos siguientes de la lista
        if request.form.get('boton') == 'siguiente':
            #Obtenemos el indice actual de la pagina
            indice = int(request.form.get('nPagina'))
            #Aca nuevamente, con jinja chequeamos que no se pueda presionar el boton si estamos en la ultima pagina
            #por lo que no hay problema en sumarle uno
            indice += 1
            listaProductos = db.obtenerProductos(indice)
            return render_template('ver_producto/ver-productos.html', lista=listaProductos, nPagina=indice, maxPag=maximasPagina)

@app.route('/Informacion_del_pedido', methods=['GET', 'POST'])
def info_pedido():
    if request.method == 'POST':
        if request.form.get('boton') == 'salir':
            return redirect(url_for('index'))
        if request.form.get('boton') == 'volver':
            return redirect(url_for('ver_pedidos'))
    return render_template('info_pedido/informacion-pedido.html')


@app.route('/Informacion_del_producto', methods=['GET', 'POST'])
def info_producto():
    if request.method == 'POST':
        if request.form.get('boton') == 'salir':
            return redirect(url_for('index'))
        if request.form.get('boton') == 'volver':
            return redirect(url_for('ver_productos'))
    return render_template('info_producto/informacion-producto.html')

#Creamos la ruta para ver las estadisticas
@app.route('/Estadisticas', methods=['GET', 'POST'])
def ver_estadisticas():
    if request.method == 'POST':
        if request.form.get('boton') == 'volver':
            return redirect(url_for('index'))
    return render_template('statistics/statistics.html')


#Y vamos a crear otras rutas para poder hacer los fetch de las estadisticas
#notar que estas rutas nunca seran accedidas por el usuario, solo por el fetch
#por lo que no necesitamos hacer templates ni css ni nada por el estilo
@app.route('/Estadisticas_Pedidos', methods=['GET'])
def obtener_estadisticas_pedidos():
    datos_pedidos = db.obtenerEstadisticasPedidos()
    return jsonify(datos_pedidos)

@app.route('/Estadisticas_Productos', methods=['GET'])
def obtener_estadisticas_productos():
    datos_productos = db.obtenerEstadisticasProductos()
    return jsonify(datos_productos)

if __name__ == '__main__':
    app.run(debug=True)