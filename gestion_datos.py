import pandas as pd
import numpy as np

def cargar_inventario():
    archivo = "inventario.csv"
    
    return pd.read_csv(archivo, sep=";")

def guardar_inventario(df, nombre):
    archivo = f"{nombre}.csv"
    
    df.to_csv(archivo, index=False, sep=";")

def validar_datos_inventario(df):
    
    precios_extraños = df['precio_prov'].apply(lambda x: True if x < 100 else False)    
    margenes_excesivos = df['margen'].apply(lambda x: True if x >= 1.0 else False)
    stock_crítico = df['stock'].apply(lambda x: True if x <= 3 else False)

    lista_eprecios = df.loc[precios_extraños, 'codigo_barras'].tolist()
    lista_emargenes = df.loc[margenes_excesivos, 'codigo_barras'].tolist()
    lista_estock = df.loc[stock_crítico, 'codigo_barras'].tolist()
    
    if lista_eprecios or lista_emargenes or lista_estock:
        return lista_eprecios, lista_emargenes, lista_estock
    else:
        return [], [], []
    
def clasificar_productos(df):
    df["ganancias"] = (df["precio_final"] - df["precio_prov"]) * df["ventas"]

    promedio_ganancias = np.mean(df["ganancias"])

    condiciones = [
        (df['ganancias'] >= promedio_ganancias) & (df['ventas'] >= 15),
        (df['ganancias'] >= promedio_ganancias) & (df['stock'] <= 3),
        (df['ganancias'] < promedio_ganancias) & (df['ventas'] > 5),
        (df['ventas'] == 0) & (df['stock'] > 0),
        (df['ganancias'] == 0) & (df['ventas'] == 0)
    ]

    estados = ['estrella', 'oportunidad', 'a impulsar', 'a descartar', 'fracaso']
    df['estado'] = np.select(condiciones, estados, default='Sin clasificar')

    return df

def visualizar_filtrando(df):
    
    opcion = input("\n1. Filtrar productos por Categoría\n2. Productos con Precio Mayor a...\n3. Productos con Precio Menor a...\n4. Filtrar por Estado (Estrella, Fracaso, etc.)\n5. Mayor a menor rentabilidad\n6. Menor a mayor rentabilidad\nSelecciona el tipo de filtro: ").strip()
    
    if opcion == "1":
        cat = input("\nEscribe la categoría (ej: alimentos, bebidas): ").strip().lower()
        resultado = df[df['categoria'].str.lower() == cat]
    
    elif opcion == "2":
        precio = float(input("\nMostrar productos con precio mayor a: $"))
        resultado = df[df['precio_final'] > precio]

    elif opcion == "3":
        precio = float(input("\nMostrar productos con precio menor a: $"))
        resultado = df[df['precio_final'] < precio]
        
    elif opcion == "4":
        est = input("\nEscribe el estado (estrella, oportunidad, a impulsar, a descartar, fracaso): ").strip().lower()
        resultado = df[df['estado'] == est]

    elif opcion == "5":
        resultado = df.sort_values('ganancias', ascending=False)

    elif opcion == "6":
        resultado = df.sort_values('ganancias', ascending=True)

    else:
        print("Opción inválida.")
        return

    if resultado.empty:
        print("\nNo se encontraron productos que cumplan con ese filtro.")
    else:
        print(f"\n Se encontraron {len(resultado)} productos:")
        print(resultado[['nombre', 'categoria', 'precio_final', 'stock', 'estado']])

def buscar_por_codigo(df, codigo):

    busqueda = f"'{codigo}"

    resultado = df[df['codigo_barras'] == busqueda]
    
    if resultado.empty:
        print("Código no registrado en el sistema, deseas registrar? (s/n): ") #opción de registrar aún no implementada jaja perdón profe
    else:
        print("\n====================PRODUCTO DETECTADO====================")
        
        for idx, fila in resultado.iterrows():
            print(df.loc[idx])
        print("\n-----------------------------------------")

def estadisticas(df):

    promedio_ganancia = np.mean(df['ganancias'])
    promedio_ventas = np.mean(df['ventas'])
    desviacion_ganancia = np.std(df['ganancias'])

    max_ventas = np.max(df['ventas'])
    min_ventas = np.min(df['ventas'])

    prod_mas_vendido = df.loc[df['ventas'] == max_ventas, 'nombre'].values[0]
    prod_menos_vendido = df.loc[df['ventas'] == min_ventas, 'nombre'].values[0]

    metricas_categoria = df.groupby('categoria')[['ventas', 'ganancias']].mean()

    productos_deficientes = df[df['estado'].isin(['A descartar', 'Fracaso'])]

    print(f"\n================== ESTADISTICAS GENERALES ==================\n\nPromedio de Ganancias General: ${promedio_ganancia:,.2f} COP\nPromedio de Unidades Vendidas:  \n{promedio_ventas:.1f} unidades\nVolatilidad del negocio (std):  ${desviacion_ganancia:,.2f} COP\n\n=============== ESTADISTICAS SUPERLATIVAS ===============\n\nEl producto más vendido es: {prod_mas_vendido.capitalize()} con {max_ventas} unidades vendidas\nEl producto menos vendido es: {prod_menos_vendido.capitalize()} con {min_ventas} unidades vendidas\n\n=============== ESTADISTICAS POR CATEGORÍA ===============\n\nPromedio de ventas y ganancias por categoria:\n{metricas_categoria}")
    
    if productos_deficientes.empty:
        print("\nLos productos en tu inventario han vendido de forma decente o superior")
    else:
        print(f"\nTienes productos que deberías considerar descartar:\n\n{productos_deficientes[['nombre', 'stock', 'estado']]}")

def calculadora_cambio (precio,pago):
    denominacion_de_billetes_monedas=[100000,50000,20000,10000,5000,2000,1000,500,200,100,50]
    cambio_total=pago-precio
    if cambio_total < 0:
        return None,"pago insuficiente"
    elif cambio_total== 0:
        return 0, "pago completo"
    resultado= {}
    restante= cambio_total
    for valor in denominacion_de_billetes_monedas:
        if restante >= valor:
            cantidad= restante // valor
            restante= restante % valor
            resultado[valor]= cantidad
        if restante==0:
            break
    return cambio_total,resultado