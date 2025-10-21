// Ahora dependiendo de si escogimos o frutas o verduras
// debe aparecer un listado o otro y si escogemos una 
// opcion, desmarcamos las otras
const mostrarOpciones = () => {
    // Obtenemos que se escogio
    let seleccion = document.getElementById("opcion-ver");

    //obtenemos los items de fruta y verdura
    let ver_fruta = document.getElementById("opciones-frutas");
    let ver_verduras = document.getElementById("opciones-verduras");

    //Obtenemos los formularios
    let formulario_frutas = document.getElementById("todas-las-frutas");
    let formulario_verduras = document.getElementById("todas-las-verduras");

    //Obtenemos los mensajes de error
    let error_frutas = document.getElementById("opciones-frutas-error")
    let error_verduras = document.getElementById("opciones-verduras-error")
    if (seleccion.value === "fruta"){
        ver_fruta.style.display = "block"
        ver_verduras.style.display = "none"
        formulario_verduras.style.border = "none"
        error_frutas.style.display = "none"

        // Buscamos todos los checkboxes del formulario que se oculta
        let checkboxes = formulario_verduras.querySelectorAll('.option-style');

        // Iteramos sobre cada checkbox y desmarcarlo
        checkboxes.forEach((checkbox) => {
            checkbox.checked = false;
        });

    }
    else if (seleccion.value == "verdura"){
        ver_fruta.style.display = "none"
        formulario_frutas.style.border = "none"
        ver_verduras.style.display = "block"
        error_verduras.style.display = "none"

        // Buscamos todos los checkboxes del formulario que se oculta
        let checkboxes = formulario_frutas.querySelectorAll('.option-style');

        // Iteramos sobre cada checkbox y desmarcarlo
        checkboxes.forEach((checkbox) => {
            checkbox.checked = false;
        });
    }
    else{
        ver_fruta.style.display = "none"
        ver_verduras.style.display = "none"
        formulario_frutas.style.border = "none"
        formulario_verduras.style.border = "none"
        error_frutas.style.display = "none"
        error_verduras.style.display = "none"

        let checkboxes_frutas = formulario_frutas.querySelectorAll('.option-style');
        checkboxes_frutas.forEach((checkbox) => {
            checkbox.checked = false;
        });

        let checkboxes_verdura = formulario_verduras.querySelectorAll('.option-style');
        checkboxes_verdura.forEach((checkbox) => {
            checkbox.checked = false;
        });
    }
}

// Como añadir todas las frutas a mano es muy tedioso y poco escalable
// lo hacemos desde aca, y ahora incluso ya ni siquiera las hardcodeamos
// sino que las tomamos de la base de datos

let Opciones = document.getElementById("frutasyverduras");
let FrutasYVerduras = JSON.parse(Opciones.value);

// Y como esto es un diccionario con frutas y verduras simplemente
// tomamos las claves y ya tenemos todas las opciones disponibles
let Frutas = FrutasYVerduras['Frutas'];
let Verduras = FrutasYVerduras["Verduras"];

const mostrarTodasLasFrutas = () => {
    let formulario_frutas = document.getElementById("todas-las-frutas"); //tomamos el formulario de frutas

    for (let i = 0; i < Frutas.length; i++) {
        let checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.id = Frutas[i] + "check"
        checkbox.name = "fruta";
        checkbox.value = Frutas[i];
        checkbox.setAttribute("class", "option-style");

        let label = document.createElement("label");
        label.htmlFor = Frutas[i] + "check"
        label.textContent = Frutas[i];
        label.setAttribute("class", "option-style");

        formulario_frutas.appendChild(checkbox);
        formulario_frutas.appendChild(label);
        formulario_frutas.appendChild(document.createElement("br"));
    }
}

//Ahora hacemos lo mismo con las verduras
const mostrarTodasLasVerduras = () => {
    let formulario_verduras = document.getElementById("todas-las-verduras");

    for (let i = 0; i < Verduras.length; i++) {
        let checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.id = Verduras[i] + "check";
        checkbox.name = "verdura";
        checkbox.value = Verduras[i];
        checkbox.setAttribute("class", "option-style");

        let label = document.createElement("label");
        label.htmlFor = Verduras[i] + "check";
        label.textContent = Verduras[i];
        label.setAttribute("class", "option-style");

        formulario_verduras.appendChild(checkbox);
        formulario_verduras.appendChild(label);
        formulario_verduras.appendChild(document.createElement("br"));
    }
}

mostrarTodasLasFrutas();
mostrarTodasLasVerduras();


// Ahora creamos esta funcion para poder añadir mas de una foto, y solo podremos
// añadir hasta 3 fotos
const añadirMasFotos = () =>{
    let inputFotos = document.getElementById("fotos-input");
    if (inputFotos.getElementsByTagName("input").length < 3){
        let inputFotos = document.getElementById("fotos-input")

        let nuevaFoto = document.createElement("input");
        nuevaFoto.type = "file";
        nuevaFoto.accept = ".png, .jpg, .jpeg";
        nuevaFoto.name = "foto";
        nuevaFoto.className = "foto-input-cuadro";
        nuevaFoto.onclick = añadirMasFotos;
        nuevaFoto.addEventListener("change", añadirMasFotos);

        inputFotos.appendChild(document.createElement("br"));
        inputFotos.appendChild(nuevaFoto);
    }
}

// Ahora el diccionario esta de acorde a las regiones y comunas presentes
// en la base de datos, cosa que no pueda haber errores al momento de
// seleccionar una region y una comuna
let diccionario = document.getElementById("DiccRegyCom").value
const regionesYComunasChile = JSON.parse(diccionario)


//Primero cargamos todas las regiones
const cargarLasRegiones = () => {
    //Tomamos el select donde estan las regiones
    selectRegion = document.getElementById("ver-regiones");

    //Ciclamos por todos los elementos de las regionesYComunas
    for (let region in regionesYComunasChile){
        let option = document.createElement("option");
        option.value = region;
        option.textContent = region;
        option.setAttribute("class", "option-style")
        selectRegion.appendChild(option);
    }
}

//Ahora que ya cargamos todas las regiones, vamos a dada una region
//chequear sus claves y obtener sus columnas
const cambiarComunas = () => {
    // Tomamos las ids necesarias
    let regionEscogida = document.getElementById("ver-regiones").value;
    let selectComuna = document.getElementById("ver-comunas");
    selectComuna.innerHTML = "<option value=''> Escoge tu comuna </option>"

    //Vemos todas las comunas asociadas a la region, si es que tomamos una region
    if (regionEscogida != ""){
        let comunas = regionesYComunasChile[regionEscogida];
        comunas.sort()

        for (let i = 0; i < comunas.length; i++){
            let option = document.createElement("option");
            option.value = comunas[i];
            option.textContent = comunas[i];
            option.setAttribute("class", "option-style");

            selectComuna.appendChild(option);
        }
    }
}

//Cargamos las regiones
cargarLasRegiones()

/*
-------------------------------
Ahora toca la parte mas dificil, vamos a validar todos los datos
ingresados
-------------------------------
*/

const comprobarCategoria = (color) => {
    let container = document.getElementById("opcion-ver")
    let error = document.getElementById("fruta-o-verdura-error")

    if (container.value == ""){
        container.style.borderColor = "red"
        error.style.display = "block"
        return false
    }
    container.style.borderColor = color
    error.style.display = "none"
    return true
}

const comprobarSeleccion = (color) => {
    let seleccion = document.getElementById("opcion-ver").value;
    let error_frutas = document.getElementById("opciones-frutas-error")
    let error_verduras = document.getElementById("opciones-verduras-error")
    let formulario_frutas = document.getElementById("todas-las-frutas");
    let formulario_verduras = document.getElementById("todas-las-verduras");

    let objetosEscogidos = [];
    let display;

    if (seleccion == "fruta"){
        display = document.getElementById("todas-las-frutas");
        let checkboxes_frutas = formulario_frutas.querySelectorAll('.option-style');
        checkboxes_frutas.forEach((checkbox) => {
            if (checkbox.checked){
                objetosEscogidos.push(checkbox.value)
            }
        });
    }
    else if (seleccion == "verdura"){
        display = document.getElementById("todas-las-verduras");
        let checkboxes_verdura = formulario_verduras.querySelectorAll('.option-style');
        checkboxes_verdura.forEach((checkbox) => {
            if (checkbox.checked){
                objetosEscogidos.push(checkbox.value)
            }
        });
    }
    else
        return false

    if (objetosEscogidos.length == 0){
        display.style.border = "1px solid red"
        error_frutas.innerText = "Debes escoger al menos una fruta"
        error_verduras.innerText = "Debes escoger al menos una verdura"
        error_frutas.style.display = "block"
        error_verduras.style.display = "block"
        return false
    }
    else if ( objetosEscogidos.length > 5){
        display.style.border = "1px solid red"
        error_frutas.innerText = "No puedes escoger mas de 5 frutas"
        error_verduras.innerText = "No puedes escoger mas de 5 verduras"
        error_frutas.style.display = "block"
        error_verduras.style.display = "block"
        return false
    }
    display.style.borderColor = color
    error_frutas.style.display = "none"
    error_verduras.style.display = "none"
    return true
}

const comprobarFotos = (color) => {
    let inputFotos = document.getElementById("fotos-input");
    let error = document.getElementById("fotos-input-error");
    let cuadro = document.getElementsByClassName("foto-input-cuadro");  
    let numero = 0;

    let numeroFotos = inputFotos.getElementsByTagName("input")
    for (let i=0; i<numeroFotos.length; i++){
        if (numeroFotos[i].value != "")
            numero += 1;
    }

    if (numero == 0){
        for (let i=0; i < cuadro.length; i++)
            cuadro[i].style.color = "red"
        error.innerText = "Debes subir al menos una foto";
        error.style.display = "block";
        return false;
    }
    else if (numero > 3){
        for (let i=0; i < cuadro.length; i++)
            cuadro[i].style.color = "red"
        error.innerText = "No puedes subir mas de 3 fotos";
        error.style.display = "block";
        return false;
    }
    for (let i=0; i < cuadro.length; i++)
        cuadro[i].style.color = color;
    error.style.display = "none";
    return true;
};

const comprobarRegion = (color) => {
    let container = document.getElementById("ver-regiones");
    let error = document.getElementById("region-input-error");

    if (container.value == ""){
        container.style.borderColor = "red";
        error.style.display = "block";
        return false;
    }
    container.style.borderColor = color;
    error.style.display = "none";
    return true;
};

const comprobarComuna = (color) => {
    let container = document.getElementById("ver-comunas");
    let error = document.getElementById("comuna-input-error");

    if (container.value == ""){
        container.style.borderColor = "red";
        error.style.display = "block";
        return false;
    }
    container.style.borderColor = color;
    error.style.display = "none";
    return true;
};

const comprobarNombre = (color) => {
    let container = document.getElementById("nombre-input");
    let nombre = container.querySelectorAll(".input-style")[0];
    let error = document.getElementById("nombre-input-error");

    if (nombre.value.length < 3) {
        nombre.style.borderColor = "red";
        error.innerText = "El nombre debe tener al menos 3 letras (" + nombre.value.length + ")";
        error.style.display = "block";
        return false;
    }
    else if (nombre.value.length > 80) {
        nombre.style.borderColor = "red";
        error.innerText = "El nombre debe tener a lo mas 80 letras (" + nombre.value.length + ")";
        error.style.display = "block";
        return false;
    }
    nombre.style.borderColor = color;
    error.style.display = "none";
    return true;
}

const comprobarEmail = (color) => {
    let container = document.getElementById("email-input");
    let email = container.querySelectorAll(".input-style")[0];
    let error = document.getElementById("email-input-error");

    let regexCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    let resultado = regexCorreo.test(email.value);

    if (!resultado){
        email.style.borderColor = "red";
        error.innerText = "El formato del correo no es valido";    
        error.style.display = "block";
        return false
    }
    email.style.borderColor = color;
    error.style.display = "none";
    return true
}

const comprobarNumero = (color) => {
    let container = document.getElementById("telefono-input");
    let numero = container.querySelectorAll(".input-style")[0];
    let error = document.getElementById("telefono-input-error");

    let regexNumeroTipo1 = /^\d{1} \d{4} \d{4}$/;
    let regexNumeroTipo2 = /^\d{9}$/;
    let resultado1 = regexNumeroTipo1.test(numero.value);
    let resultado2 = regexNumeroTipo2.test(numero.value);

    if (resultado1 || resultado2){
        numero.style.borderColor = color;
        error.style.display = "none";
        return true
    }
    numero.style.borderColor = "red";
    error.innerText = "El formato del numero no es valido";
    error.style.display = "block";
    return false
}

const comprobarYSubir = () => {
    const c = "rgb(0, 255, 162)"
    let check1 = comprobarCategoria(c);
    let check2 = comprobarSeleccion(c);
    let check3 = comprobarFotos(c);
    let check4 = comprobarRegion(c);
    let check5 = comprobarComuna(c);
    let check6 = comprobarNombre(c);
    let check7 = comprobarEmail(c);
    let check8 = comprobarNumero(c);

    if (check1 && check2 && check3 && check4 && check5 && check6 && check7 && check8){
        document.getElementById("agregar-producto-form").style.display = "none"
        document.getElementById("confirmation-msg").style.display = "block"
    }
}

const terminarForm = () => {
    var accionInput = document.createElement("input");
    accionInput.setAttribute("type", "hidden");
    accionInput.setAttribute("name", "boton");
    accionInput.setAttribute("value", "añadir");
    document.getElementById("agregar-producto-form").appendChild(accionInput);
    document.getElementById("agregar-producto-form").submit()
}

const NoTerminarForm = () => {
    document.getElementById("confirmation-msg").style.display = "none"
    document.getElementById("agregar-producto-form").style.display = "block"
}

const submit_btn = document.getElementById("boton-submit");
const terminar_btn = document.getElementById("confirmar");
const no_terminar_btn = document.getElementById("no-confirmar")

submit_btn.addEventListener("click", comprobarYSubir);
terminar_btn.addEventListener("click", terminarForm);
no_terminar_btn.addEventListener("click", NoTerminarForm);