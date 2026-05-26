from gestion_datos import cargar_inventario, clasificar_productos, validar_datos_inventario, visualizar_filtrando, buscar_por_codigo, estadisticas, guardar_inventario, calculadora_cambio
import time

print("================ SISTEMA DE INVENTARIO ================\n\nBienvenido a tu inventario, presiona enter para continuar")
input()
inventario = cargar_inventario()
errores_precio, errores_margenes, errores_stock = validar_datos_inventario(inventario)
inventario = clasificar_productos(inventario)
errores = False
if errores_precio or errores_margenes or errores_stock:
    errores=True
    solucionar = input("================== ALERTA DE ERRORES ==================\n\nTienes deficiencias en tu inventario, deseas revisarlos?(s/n): ")
    if solucionar.lower() == "s":
        if errores_precio:
            print("\nProductos con precios sospechosamente bajos, creemos que te equivocaste al ingresar precios:")
            for codigo in errores_precio:
                print(f"- Código de barras: {codigo}")
                time.sleep(2)
            print("deseas cambiar éstos precios? (s/n): ")
        if errores_margenes:
            print("\nEn tu inventario hay productos con márgenes irreales y abusivos, recomendamos cambiarlos:")
            for codigo in errores_margenes:
                print(f"- Código de barras: {codigo}")
                time.sleep(2)
            print("deseas cambiar éstos márgenes? (s/n): ")
        if errores_stock:
            print("\nProductos con stock crítico (3 o menos unidades), recomendamos reabastecer:")
            for codigo in errores_stock:
                print(f"- Código de barras: {codigo}")
                time.sleep(2)
            print("deseas cambiar éste stock? (s/n): ")
    elif solucionar.lower() == "n":
        time.sleep(1)
        print("De acuerdo, continuando sin revisar los errores...")
        time.sleep(3)
else:
    print("Tu inventario se ha cargado correctamente, avanzando al menú")
    time.sleep(3)

while True:
    
    if errores == True: #acá le asigné un sentido a la validación de datos, profe. si hay errores, lo tendremos siempre hay
        opción = input("\n==================== TU INVENTARIO ====================\n\n1. Visualizar inventario completo\n2. filtrar productos\n3. Buscar un producto por código de barras\n4. Visualizar reporte estadístico\n5. Visualizar y solucionar errores pendientes\n6. Facturar compra\n7. Guardar inventario\n8. Salir\n\nSelecciona una opción: ")
        if opción == "1":

            print("\n==================== INVENTARIO COMPLETO ====================")
            print(f"\n{inventario}")
            input("\nPresiona enter para volver al menú")
        
        elif opción == "2":

            while True:    
                print("\n==================== QUÉ TIPO DE FILTRO DESEAS APLICAR? ====================")
                visualizar_filtrando(inventario)
                respuesta=input("Presiona 'V' para cambiar el filtro\nEscribe 'salir' para volver al menú")
                if respuesta.lower() == "salir":
                    break


        elif opción == "3":

            codigo = input("\n==================== MÓDULO DE BÚSQUEDA RÁPIDA ====================\n\nIngresa el código de barras del producto que deseas buscar: ")
            buscar_por_codigo(inventario, codigo)
            input("\nPresiona enter para volver al menú")

        elif opción == "4":

            print("\n==================== REPORTE ESTADÍSTICO ====================")
            estadisticas(inventario)
            input("\nPresiona enter para volver al menú")
        
        elif opción == "5":
            print("\n==================== ERRORES PENDIENTES ====================")
            if errores_precio:
                print("\nProductos con precios sospechosamente bajos, creemos que te equivocaste al ingresar precios:")
                for codigo in errores_precio:
                    print(f"- Código de barras: {codigo}")
                    time.sleep(2)
                print("deseas cambiar éstos precios? (s/n): ")
            if errores_margenes:
                print("\nEn tu inventario hay productos con márgenes irreales y abusivos, recomendamos cambiarlos:")
                for codigo in errores_margenes:
                    print(f"- Código de barras: {codigo}")
                    time.sleep(2)
                print("deseas cambiar éstos márgenes? (s/n): ")
            if errores_stock:
                print("\nProductos con stock crítico (3 o menos unidades), recomendamos reabastecer:")
                for codigo in errores_stock:
                    print(f"- Código de barras: {codigo}")
                    time.sleep(2)
                print("deseas cambiar éste stock? (s/n): ")
            input("\nPresiona enter para volver al menú")
        elif opción == "6":
            print("\n==================== FACTURAR COMPRA ====================")
            print("\nAlista tu scanner, ingresa el código de barras de cada producto que deseas facturar")
            precios = []
            while True:
                producto=input("\n\ningresa el codigo de barras o ingresa pagar para finalizar la factura: ").strip()
                
                if producto.lower() == "pagar":
                    break
                
                filtro_producto = inventario.loc[inventario['codigo_barras'] == f"'{producto}"]
        
                if not filtro_producto.empty:
                    precio_numerico = float(filtro_producto['precio_final'].iloc[0])
                    precios.append(precio_numerico)
                    print("producto añadido a tu carrito")
                else:
                    print("[ERROR] Código de barras no encontrado en el inventario.")

            precio = sum(precios)

            while True:
                pago = float(input(f"\nEl total a pagar es: ${precio} COP\nIngresa el monto con el que vas a pagar: $"))
                if precio > pago:
                    print(f"\n[ERROR] El monto ingresado es insuficiente para cubrir el total a pagar, por favor ingresa un monto igual o superior a ${precio:,.2f} COP")
                else:
                    cambio, resultado = calculadora_cambio(precio, pago)
                    if cambio == 0:
                        print("\n¡Pago exacto recibido, no hay cambio a entregar!")
                    else:
                        print(f"\nCambio total a entregar: ${cambio:,.0f} COP\nDesglose de cambio:")
                        for valor, cantidad in resultado.items():
                            tipo = "billetes" if valor >= 2000 else "monedas"
                            print(f"{cantidad} {tipo} de ${valor:,} COP")

                    input("\nPago exitoso. Presiona enter para volver al menú")
                    break
                
        elif opción == "8":
            print("\nGracias por usar el sistema de inventario, ¡hasta luego!")
            break

    else:
        opción = input("\n==================== TU INVENTARIO ====================\n\n1. Visualizar inventario completo\n2. filtrar productos\n3. Buscar un producto por código de barras\n4. Visualizar reporte estadístico\n5. Guardar inventario\n6. Salir\n\nSelecciona una opción: ")

        if opción == "1":

            print("\n==================== INVENTARIO COMPLETO ====================")
            print(f"\n{inventario}")
            input("\nPresiona enter para volver al menú")
        
        elif opción == "2":

            print("\n==================== QUÉ TIPO DE FILTRO DESEAS APLICAR? ====================")
            visualizar_filtrando(inventario)
            input("\nPresiona enter para volver al menú")

        elif opción == "3":

            codigo = input("\n==================== MÓDULO DE BÚSQUEDA RÁPIDA ====================\n\nIngresa el código de barras del producto que deseas buscar: ")
            buscar_por_codigo(inventario, codigo)
            input("\nPresiona enter para volver al menú")

        elif opción == "4":

            print("\n==================== REPORTE ESTADÍSTICO ====================")
            estadisticas(inventario)
            input("\nPresiona enter para volver al menú")
        
        elif opción == "5":
            nombre = input("\n==================== GUARDAR INVENTARIO ====================\n\nEscribe el nombre con el que deseas guardar tu inventario: ")
            guardar_inventario(inventario, nombre)
            print(f"\nInventario guardado exitosamente como {nombre}.csv")
            input("\nPresiona enter para volver al menú")
        elif opción == "6":
            print("\nGracias por usar el sistema de inventario, ¡hasta luego!")
            break