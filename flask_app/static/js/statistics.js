//Aca mediante el fetch vamos a crear dos graficos, uno de 
//barras y otro de torta, que nos van a mostrar la cantidad de
//productos por categoria y la cantidad de pedidos por comuna

//Grafico de barras
Highcharts.chart('grafico1', {
    accessibility: {
        enabled: false
    },
    chart: {
        type: 'pie'
    },
    title: {
        text: 'Cantidad de productos por categoria'
    },
    series: [{
        name: 'Cantidad de productos',
        data: []
    }]
});

//Grafico de torta
Highcharts.chart('grafico2', {
    accessibility: {
        enabled: false
    },
    chart: {
        type: 'pie'
    },
    title: {
        text: 'Cantidad de pedidos por comuna'
    },
    series: [{
        name: 'Cantidad de pedidos',
        data: []
    }]
});

//Ahora mediante un fetch vamos a obtener los datos necesarios
//para llenar los graficos
fetch("/Estadisticas_Productos")
    .then(response => response.json())
    .then(data => {
        let rawData = data;
        let largo = Object.keys(rawData).length
        let parsedData = [];

        for (let i = 0; i < largo; i++) {
            parsedData.push({
                name: Object.keys(rawData)[i],
                y: Object.values(rawData)[i]
            });
        }
    
        //Ahora vamos a llenar el grafico
        //Obtenemos el grafico
        const grafico1 = Highcharts.charts.find(
            (grafico1) => grafico1 && grafico1.renderTo.id === "grafico1"
        )
        //Y lo rellenamos
        grafico1.update({
            series: [{
                data: parsedData
            }]
        });
    });

fetch("/Estadisticas_Pedidos")
    .then(response => response.json())
    .then(data => {
        let rawData = data;
        let largo = Object.keys(rawData).length
        let parsedData = [];

        for (let i = 0; i < largo; i++) {
            parsedData.push({
                name: Object.keys(rawData)[i],
                y: Object.values(rawData)[i]
            });
        }

        //Ahora vamos a llenar el grafico
        //Obtenemos el grafico
        const grafico2 = Highcharts.charts.find(
            (grafico2) => grafico2 && grafico2.renderTo.id === "grafico2"
        )
        //Y lo rellenamos
        grafico2.update({
            series: [{
                data: parsedData
            }]
        });
    });