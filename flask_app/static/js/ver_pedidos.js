const verInfo = (row) => {
    //Obtenemos la fila y los valores de la fila
    let fila = row.getElementsByTagName("td");

    //Obtenemos cada elemento de la fila
    let tipo = fila[0].innerText;
    let producto = fila[1].innerText;
    let region = fila[2].innerText;
    let comuna = fila[3].innerText;
    let nombre = fila[4].innerText;

    let datos = {
        tipo: tipo,
        producto: producto,
        region: region,
        comuna: comuna,
        nombre: nombre,
        boton: "ver"
    };

    let form = document.createElement("form");
    form.method = "post";
    form.action = document.getElementById("ver_url").value;
    form.style.display = "none";

    for (let key in datos) {
        let input = document.createElement("input");
        input.type = "hidden";
        input.setAttribute("name", key);
        input.setAttribute("value", datos[key]);
        form.appendChild(input);
    }

    //Agregamos el formulario al body y lo enviamos
    document.body.appendChild(form);
    form.submit();
}