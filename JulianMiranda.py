def leer_opcion():
    """Muestra el menú y retorna la opción ingresada como entero válido."""
    opciones_validas = [1, 2, 3, 4, 5, 6]
    while True:
        try:
            opcion = input("Ingrese opción: ").strip()
            opcion_int = int(opcion)
            if opcion_int in opciones_validas:
                return opcion_int
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def asientos_origen(origen, recorridos, venta):
    total = 0
    origen_busqueda = origen.strip().lower()

    for codigo, datos in recorridos.items():
        ciudad_origen = str(datos[0]).strip().lower()
        if ciudad_origen == origen_busqueda:
            # venta[codigo] = [precio, asientos]
            if codigo in venta:
                asientos = venta[codigo][1]
                total += asientos

    print(f"El total de asientos disponibles es: {total}")


def busqueda_precio(p_min, p_max, venta, recorridos):
    resultados = []

    for codigo, info in venta.items():
        precio = info[0]
        asientos = info[1]
        if p_min <= precio <= p_max and asientos != 0:
            datos_rec = recorridos.get(codigo)
            if datos_rec is not None:
                origen = datos_rec[0]
                destino = datos_rec[1]
                resultados.append(f"{origen}-{destino}--{codigo}")

    resultados.sort()

    if resultados:
        print(f"Los recorridos encontrados son: {resultados}")
    else:
        print("No hay recorridos en ese rango de precios.")


def buscar_codigo(codigo, venta):
    
    codigo_buscar = str(codigo).strip().lower()
    for c in venta.keys():
        if str(c).strip().lower() == codigo_buscar:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, venta):
    codigo_buscar = str(codigo).strip().lower()

    for c in list(venta.keys()):
        if str(c).strip().lower() == codigo_buscar:
            venta[c][0] = nuevo_precio
            return True
    return False




def validar_no_vacio(texto):
    return texto is not None and str(texto).strip() != ""


def validar_codigo(codigo, recorridos, venta):
    if not validar_no_vacio(codigo):
        return False
  
    codigo_buscar = str(codigo).strip().lower()
    for c in recorridos.keys():
        if str(c).strip().lower() == codigo_buscar:
            return False
    for c in venta.keys():
        if str(c).strip().lower() == codigo_buscar:
            return False
    return True


def validar_distancia(distancia):
    try:
        d = int(distancia)
        return d > 0
    except ValueError:
        return False


def validar_tipo_bus(tipo_bus):
    return str(tipo_bus).strip() in ("normal", "semi-cama", "cama")


def validar_servicio(servicio):
    return str(servicio).strip() in ("dia", "noche")


def validar_wifi(wifi):
    return str(wifi).strip().lower() in ("s", "n")


def validar_precio_asientos(precio, asientos):
    try:
        p = int(precio)
        a = int(asientos)
        return p > 0 and a >= 0
    except ValueError:
        return False


def opcion_4_parcial(recorridos, venta):
    
    codigo = input("Ingrese código del recorrido: ").strip()
    origen = input("Ingrese origen: ").strip()
    destino = input("Ingrese destino: ").strip()
    distancia = input("Ingrese distancia (km): ").strip()
    tipo_bus = input("Ingrese tipo de bus (normal/semi-cama/cama): ").strip()
    servicio = input("Ingrese servicio (dia/noche): ").strip()
    wifi = input("¿Tiene WiFi? (s/n): ").strip()
    precio = input("Ingrese precio: ").strip()
    asientos = input("Ingrese asientos: ").strip()

    
    if not validar_codigo(codigo, recorridos, venta):
        print("El código es inválido o ya existe")
        return
    if not validar_no_vacio(origen) or not validar_no_vacio(destino):
        print("Origen y destino no pueden estar vacíos")
        return
    if not validar_distancia(distancia):
        print("La distancia debe ser un entero mayor que cero")
        return
    if not validar_tipo_bus(tipo_bus):
        print("El tipo de bus debe ser exactamente: normal, semi-cama o cama")
        return
    if not validar_servicio(servicio):
        print("El servicio debe ser exactamente: dia o noche")
        return
    if not validar_wifi(wifi):
        print("WiFi debe ser 's' o 'n'")
        return
    if not validar_precio_asientos(precio, asientos):
        print("Precio y/o asientos inválidos")
        return

    
    tiene_wifi = str(wifi).lower() == "s"
    precio_int = int(precio)
    asientos_int = int(asientos)
    distancia_int = int(distancia)

    
    print("Recorrido válido (opción 4 parcial): no se agregó al sistema")


def eliminar_recorrido(codigo, recorridos, venta):
 
    return False


def imprimir_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Asientos por ciudad de origen")
    print("2. Búsqueda de recorridos por rango de precio")
    print("3. Actualizar precio de recorrido")
    print("4. Agregar recorrido")
    print("5. Eliminar recorrido")
    print("6. Salir")
    print("====================================")


def main():
 
    recorridos = {
        'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'dia', True],
        'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
        'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False],
        'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
        'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
        'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True],
    }

    venta = {
        'R001': [7990, 20],
        'R002': [25990, 0],
        'R003': [1990, 35],
        'R004': [12990, 8],
        'R005': [18990, 3],
        'R006': [4990, 12],
    }

    while True:
        imprimir_menu()
        opcion = leer_opcion()

        if opcion == 1:
            origen = input("Ingrese ciudad de origen a consultar: ").strip()
            asientos_origen(origen, recorridos, venta)

        elif opcion == 2:
          
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: ").strip())
                    p_max = int(input("Ingrese precio máximo: ").strip())

                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Debe ingresar valores enteros")
                        continue

                    busqueda_precio(p_min, p_max, venta, recorridos)
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del recorrido: ").strip()
                nuevo_precio = input("Ingrese nuevo precio: ").strip()
                try:
                    nuevo_precio_int = int(nuevo_precio)
                    if nuevo_precio_int <= 0:
                        print("El nuevo precio debe ser un entero positivo")
                        continue
                except ValueError:
                    print("El nuevo precio debe ser un entero positivo")
                    continue

                
                actualizado = actualizar_precio(codigo, nuevo_precio_int, venta)
                if actualizado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == 'n':
                    break

        elif opcion == 4:
            opcion_4_parcial(recorridos, venta)

        elif opcion == 5:
            codigo = input("Ingrese código del recorrido a eliminar: ").strip()
            eliminado = eliminar_recorrido(codigo, recorridos, venta)
            if eliminado:
                print("Recorrido eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()

