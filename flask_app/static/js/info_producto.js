/*
document.getElementById("texto0").innerText = Datos[0]
document.getElementById("texto1").innerText = Datos[1]
document.getElementById("texto2").innerText = Datos[2]
document.getElementById("texto3").innerText = Datos[3]
document.getElementById("image").src = Datos[4];
*/

const ampliarImagen = () => {
    let imagen = document.getElementById("image")
    if (imagen.width == 1280)
        imagen.width = 640
    else 
        imagen.width = 1280

    if (imagen.height == 1024)
        imagen.height = 480
    else
        imagen.height = 1024
}