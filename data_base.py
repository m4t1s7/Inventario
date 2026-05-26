import pandas as pd

inventario = {
    #yo añadí un apostrofe al incio de cada codigo de barras para que no se conviertan a numeros y pierdan los ceros al escribir en notación cientifica
    "codigo_barras": ["'7702914596787", "'7702354946230", "'7702189055811", "'7700304002115", "'7509552845884", "'7702120014198", "'7702177009208", "'7707304621100", "'7702914114408", "'7702354946210", "'7702914114405", "'7702354946220", "'7702120039763", "'7702120039764", "'7702120039765", "'77082381", "'7702120039767", "'7702120039768", "'7702120039769", "'7702120039770", "'7702120039771", "'7702120039772", "'7702120039773", "'7702120039774", "'7702120039775", "'7702120039776", "'7702120039777", "'7702120039778", "'7702120039779", "'7702120039780", "'7702120039781"],
    "nombre": ["chocoramo","saviloe","doritos","jabon","shampoo","papel higienico","leche alqueria","huevos","aceite","arroz","frijoles","azucar","sal","cafe instantaneo","te mr.tea","coca-cola","agua manantial","cerveza águila","vino gato negro","carne","pollo","pescado","verduras","frutas","galletas","chokis","submarino","helado","yogurt","queso","jamon"],
    "categoria": ["alimentos","bebidas","snacks","higiene","higiene","higiene","alimentos basicos","alimentos basicos","alimentos basicos","alimentos basicos","alimentos basicos","alimentos basicos","alimentos basicos","bebidas","bebidas","bebidas","bebidas","bebidas", "bebidas", "carnicos","carnicos","carnicos","alimentos","alimentos","snacks","snacks","snacks","lacteos","lacteos","lacteor","carnicos"],
    "precio_prov": [2400,2800,2200,4000,18200,5300,6000,9000,4000,2000,3000,1300,2650,4000,8000,1000,1000,1300,20000,8000,7000,10000,3000,1300,600,2000,8000,9000,2000,3000,5000],
    "margen": [0.25,0.25,0.36,0.5,0.25,0.33,0.5,1.0,0.5,1.4,1.33,2.53,1.26,1.0,1.5,1.7,4.0,1.92,1.5,0.87,1.0,0.8,0.66,1.61,3.0,0.5,0.62,0.44,0.75,0.66,0.5],
    "precio_final": [3000,3500,3200,6000,22700,8000,9000,18000,6000,4800,7000,4600,6000,8000,2000,2700,5000,3800,50000,15000,14000,18000,5000,3400,2400,3000,13000,13000,3500,5000,7500],
    "stock" : [4,10,15,8,12,20,5,15,7,10,0,4,9,20,8,25,10,5,8,12,15,20,30,25,10,20,8,12,0,15,0],
    "ventas" : [6,14,20,10,15,25,8,0,12,18,10,6,12,30,3,35,6,10,15,20,0,30,2,35,20,0,15,20,25,0,20]


}

inventario_df = pd.DataFrame(inventario)

inventario_df.to_csv("inventario.csv", index=False, sep=";")