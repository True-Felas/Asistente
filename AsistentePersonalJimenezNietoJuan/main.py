from collections.abc import Callable
from math import isfinite
from funciones import (
    actualizar_stock,
    buscar_contactos,
    buscar_productos,
    calcular_compra,
    calcular_estadisticas,
    celsius_a_fahrenheit,
    convertir_distancia,
    factorial_recursivo,
    fahrenheit_a_celsius,
    filtrar_mayores_que,
    fibonacci_recursivo,
    minutos_a_horas,
    mcd_recursivo,
    ordenar_contactos,
    registrar_producto,
    repartir_cuenta,
    resumir_presupuesto,
)


def leer_opcion(mensaje: str, opciones: set[str]) -> str:
    while True:
        opcion = input(mensaje).strip()
        if opcion in opciones:
            return opcion
        print("Opcion no valida. Intentalo de nuevo.")


def leer_float(mensaje: str, minimo: float | None = None) -> float:
    while True:
        try:
            valor = float(input(mensaje).replace(",", ".").strip())
            if not isfinite(valor):
                raise ValueError
            if minimo is not None and valor < minimo:
                print(f"Introduce un valor igual o superior a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada no valida. Introduce un numero.")


def leer_entero(mensaje: str, minimo: int | None = None) -> int:
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo is not None and valor < minimo:
                print(f"Introduce un entero igual o superior a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada no valida. Introduce un numero entero.")


def ejecutar_accion(accion: Callable[[], None]) -> None:
    try:
        accion()
    except ValueError as error:
        print(f"No se pudo completar la operacion: {error}")


def menu_compras() -> None:
    precios = []
    cantidad = leer_entero("Cuantos productos quieres introducir? ", 1)
    for indice in range(cantidad):
        precios.append(leer_float(f"Precio del producto {indice + 1}: ", 0))
    descuento = leer_float("Descuento porcentual (0 si no hay): ", 0)
    iva = leer_float("IVA porcentual (por ejemplo, 21): ", 0)
    subtotal, ahorro, total = calcular_compra(
        *precios, descuento=descuento, iva=iva
    )
    print(f"Subtotal: {subtotal:.2f} € | Descuento: {ahorro:.2f} € | Total: {total:.2f} €")


def menu_economia() -> None:
    print("1. Resumir presupuesto y gastos")
    print("2. Repartir una cuenta")
    opcion = leer_opcion("Elige una opcion: ", {"1", "2"})
    if opcion == "1":
        presupuesto = leer_float("Presupuesto disponible: ", 0)
        cantidad = leer_entero("Cuantos gastos quieres anotar? ", 0)
        gastos = []
        for indice in range(cantidad):
            gastos.append(leer_float(f"Importe del gasto {indice + 1}: ", 0))
        total, saldo, porcentaje = resumir_presupuesto(presupuesto, gastos)
        print(f"Gastos: {total:.2f} € | Saldo: {saldo:.2f} € | Usado: {porcentaje:.2f}%")
    else:
        total = leer_float("Importe total de la cuenta: ", 0)
        personas = leer_entero("Numero de personas: ", 1)
        parte, ajuste = repartir_cuenta(total, personas)
        print(f"Cada persona paga {parte:.2f} €.")
        if ajuste > 0:
            print(f"Quedan {ajuste:.2f} € por ajustar debido al redondeo.")
        elif ajuste < 0:
            print(f"El redondeo supera el total en {abs(ajuste):.2f} €.")


def menu_conversiones() -> None:
    print("1. Temperatura Celsius/Fahrenheit")
    print("2. Tiempo en minutos a horas y minutos")
    print("3. Distancia entre km, m y mi")
    opcion = leer_opcion("Elige una opcion: ", {"1", "2", "3"})
    if opcion == "1":
        print("1. Celsius a Fahrenheit | 2. Fahrenheit a Celsius")
        direccion = leer_opcion("Elige conversion: ", {"1", "2"})
        temperatura = leer_float("Temperatura: ")
        if direccion == "1":
            print(f"Resultado: {celsius_a_fahrenheit(temperatura):.2f} °F")
        else:
            print(f"Resultado: {fahrenheit_a_celsius(temperatura):.2f} °C")
    elif opcion == "2":
        horas, minutos = minutos_a_horas(leer_entero("Duracion en minutos: ", 0))
        print(f"{horas} h y {minutos} min.")
    else:
        distancia = leer_float("Distancia: ", 0)
        origen = input("Unidad de origen (km/m/mi): ").strip()
        destino = input("Unidad de destino (km/m/mi): ").strip()
        print(f"Resultado: {convertir_distancia(distancia, origen, destino)} {destino}")


def menu_agenda(contactos: list[dict[str, str]]) -> None:
    print("1. Buscar contacto | 2. Mostrar ordenados")
    opcion = leer_opcion("Elige una opcion: ", {"1", "2"})
    if opcion == "1":
        resultados = buscar_contactos(contactos, input("Nombre o telefono: "))
    else:
        resultados = ordenar_contactos(contactos)
    if resultados:
        for contacto in resultados:
            print(f"{contacto['nombre']} - {contacto['telefono']}")
    else:
        print("No se encontraron contactos.")


def menu_productos(productos: dict[str, dict[str, float | int]]) -> None:
    print("1. Buscar producto | 2. Registrar producto | 3. Ajustar existencias")
    opcion = leer_opcion("Elige una opcion: ", {"1", "2", "3"})
    if opcion == "1":
        resultados = buscar_productos(productos, input("Nombre del producto: "))
        if not resultados:
            print("No se encontraron productos.")
        for nombre, datos in resultados:
            print(f"{nombre}: {datos['precio']:.2f} €; stock {datos['stock']}")
    elif opcion == "2":
        nombre = input("Nombre: ")
        precio = leer_float("Precio: ", 0)
        stock = leer_entero("Existencias iniciales: ", 0)
        registrar_producto(productos, nombre, precio, stock)
        print("Producto registrado.")
    else:
        nombre = input("Producto: ")
        cambio = leer_entero("Cambio de stock (usa un numero negativo para restar): ")
        nuevo_stock = actualizar_stock(productos, nombre, cambio)
        print(f"Existencias actualizadas: {nuevo_stock}.")


def menu_matematicas() -> None:
    print("1. Factorial | 2. Fibonacci | 3. Maximo comun divisor")
    opcion = leer_opcion("Elige una opcion: ", {"1", "2", "3"})
    if opcion == "1":
        print("Resultado:", factorial_recursivo(leer_entero("Numero: ", 0)))
    elif opcion == "2":
        print("Resultado:", fibonacci_recursivo(leer_entero("Indice (maximo 35): ", 0)))
    else:
        a = leer_entero("Primer entero: ", 0)
        b = leer_entero("Segundo entero: ", 0)
        print("MCD:", mcd_recursivo(a, b))


def menu_analisis() -> None:
    texto = input("Introduce numeros separados por espacios o comas: ")
    try:
        valores = [float(parte) for parte in texto.replace(",", " ").split()]
    except ValueError:
        print("La lista contiene un valor que no es numerico.")
        return
    if not valores:
        print("Introduce al menos un numero.")
        return
    minimo = leer_float("Mostrar solo valores mayores que: ")
    filtrados = filtrar_mayores_que(valores, minimo)
    try:
        menor, mayor, media = calcular_estadisticas(valores)
    except ValueError as error:
        print(f"No se pudo analizar la lista: {error}")
        return
    print(f"Minimo: {menor} | Maximo: {mayor} | Media: {media}")
    print("Valores filtrados:", filtrados)


def main() -> None:
    contactos = [
        {"nombre": "Ana Garcia", "telefono": "600123456"},
        {"nombre": "Luis Perez", "telefono": "611234567"},
    ]
    productos: dict[str, dict[str, float | int]] = {
        "Cuaderno": {"precio": 2.5, "stock": 20},
        "Boligrafo": {"precio": 1.2, "stock": 50},
    }
    opciones = {
        "1": ("Gestion de compras", menu_compras),
        "2": ("Gestion economica", menu_economia),
        "3": ("Conversores", menu_conversiones),
        "4": ("Agenda de contactos", lambda: menu_agenda(contactos)),
        "5": ("Gestion de productos", lambda: menu_productos(productos)),
        "6": ("Utilidades matematicas", menu_matematicas),
        "7": ("Analisis de informacion", menu_analisis),
    }
    while True:
        print("\n=== Mi Asistente Personal ===")
        for numero, (titulo, _) in opciones.items():
            print(f"{numero}. {titulo}")
        print("0. Salir")
        seleccion = leer_opcion("Selecciona una opcion: ", set(opciones) | {"0"})
        if seleccion == "0":
            print("Hasta pronto.")
            return
        print(f"\n--- {opciones[seleccion][0]} ---")
        ejecutar_accion(opciones[seleccion][1])


if __name__ == "__main__":
    main()
