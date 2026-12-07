from collections.abc import Iterable
from math import isfinite


def validar_numero(numero: float, nombre: str = "El valor") -> float:
    if not isfinite(numero) or numero < 0:
        raise ValueError(f"{nombre} debe ser un numero finito no negativo.")
    return numero


def validar_entero(numero: int, mensaje: str, minimo: int | None = 0) -> int:
    if type(numero) is not int or (minimo is not None and numero < minimo):
        raise ValueError(mensaje)
    return numero


def calcular_compra(
    *precios: float, descuento: float = 0.0, iva: float = 21.0
) -> tuple[float, float, float]:
    if not precios:
        raise ValueError("Introduce al menos un precio.")
    subtotal = sum(validar_numero(precio, "Cada precio") for precio in precios)
    if not isfinite(descuento) or not 0 <= descuento <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    if not isfinite(iva) or iva < 0:
        raise ValueError("El IVA debe ser un porcentaje no negativo.")
    importe_descuento = subtotal * descuento / 100
    base_imponible = subtotal - importe_descuento
    total = base_imponible * (1 + iva / 100)
    return tuple(round(valor, 2) for valor in (subtotal, importe_descuento, total))


def resumir_presupuesto(
    presupuesto: float, gastos: Iterable[float]
) -> tuple[float, float, float]:
    validar_numero(presupuesto, "El presupuesto")
    total_gastos = sum(validar_numero(gasto, "Cada gasto") for gasto in gastos)
    porcentaje = total_gastos / presupuesto * 100 if presupuesto else 0.0
    return (
        round(total_gastos, 2),
        round(presupuesto - total_gastos, 2),
        round(porcentaje, 2),
    )


def repartir_cuenta(total: float, personas: int) -> tuple[float, float]:
    validar_numero(total, "El total")
    validar_entero(personas, "El numero de personas debe ser un entero positivo.", 1)
    cuota = round(total / personas, 2)
    ajuste = round(total - cuota * personas, 2)
    return cuota, ajuste


def celsius_a_fahrenheit(celsius: float) -> float:
    if not isfinite(celsius):
        raise ValueError("La temperatura debe ser finita.")
    return round(celsius * 9 / 5 + 32, 2)


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    if not isfinite(fahrenheit):
        raise ValueError("La temperatura debe ser finita.")
    return round((fahrenheit - 32) * 5 / 9, 2)


def minutos_a_horas(minutos: int) -> tuple[int, int]:
    validar_entero(minutos, "Los minutos deben ser un entero no negativo.")
    return divmod(minutos, 60)


def convertir_distancia(valor: float, unidad_origen: str, unidad_destino: str) -> float:
    factores = {"km": 1000.0, "m": 1.0, "mi": 1609.344}
    origen = unidad_origen.casefold()
    destino = unidad_destino.casefold()
    if origen not in factores or destino not in factores:
        raise ValueError("Unidades validas: km, m y mi.")
    validar_numero(valor, "La distancia")
    return round(valor * factores[origen] / factores[destino], 4)


def buscar_contactos(
    contactos: list[dict[str, str]], consulta: str
) -> list[dict[str, str]]:
    texto = consulta.casefold().strip()
    return [
        contacto
        for contacto in contactos
        if texto in contacto["nombre"].casefold()
        or texto in contacto["telefono"].casefold()
    ]


def ordenar_contactos(
    contactos: list[dict[str, str]], criterio: str = "nombre"
) -> list[dict[str, str]]:
    if criterio not in {"nombre", "telefono"}:
        raise ValueError("El criterio debe ser 'nombre' o 'telefono'.")
    return sorted(contactos, key=lambda contacto: contacto[criterio].casefold())


def buscar_productos(
    productos: dict[str, dict[str, float | int]], consulta: str
) -> list[tuple[str, dict[str, float | int]]]:
    texto = consulta.casefold().strip()
    return [
        (nombre, datos)
        for nombre, datos in productos.items()
        if texto in nombre.casefold()
    ]


def registrar_producto(
    productos: dict[str, dict[str, float | int]], nombre: str, precio: float, stock: int
) -> None:
    clave = nombre.strip()
    if not clave:
        raise ValueError("El nombre del producto no puede estar vacio.")
    validar_numero(precio, "El precio")
    validar_entero(stock, "El stock debe ser un entero no negativo.")
    if clave.casefold() in {existente.casefold() for existente in productos}:
        raise ValueError("Ya existe un producto con ese nombre.")
    productos[clave] = {"precio": round(precio, 2), "stock": stock}


def actualizar_stock(
    productos: dict[str, dict[str, float | int]], nombre: str, cambio: int
) -> int:
    producto = next(
        (datos for existente, datos in productos.items()
         if existente.casefold() == nombre.casefold()),
        None,
    )
    if producto is None:
        raise ValueError("No se encontro el producto.")
    validar_entero(cambio, "El cambio de stock debe ser un entero.", None)
    nuevo_stock = int(producto["stock"]) + cambio
    if nuevo_stock < 0:
        raise ValueError("El stock no puede quedar por debajo de cero.")
    producto["stock"] = nuevo_stock
    return nuevo_stock


def calcular_estadisticas(valores: Iterable[float]) -> tuple[float, float, float]:
    numeros = list(valores)
    if not numeros:
        raise ValueError("La lista no puede estar vacia.")
    if any(not isfinite(valor) for valor in numeros):
        raise ValueError("Todos los valores deben ser numeros finitos.")
    return min(numeros), max(numeros), round(sum(numeros) / len(numeros), 2)


def filtrar_mayores_que(valores: Iterable[float], minimo: float) -> list[float]:
    if not isfinite(minimo):
        raise ValueError("El limite debe ser finito.")
    return [valor for valor in valores if valor > minimo]


def factorial_recursivo(numero: int) -> int:
    validar_entero(numero, "El factorial requiere un entero no negativo.")
    if numero <= 1:
        return 1
    return numero * factorial_recursivo(numero - 1)


def fibonacci_recursivo(posicion: int) -> int:
    validar_entero(posicion, "La posicion debe ser un entero no negativo.")
    if posicion > 35:
        raise ValueError("Para esta version recursiva, el indice maximo es 35.")
    if posicion <= 1:
        return posicion
    return fibonacci_recursivo(posicion - 1) + fibonacci_recursivo(posicion - 2)


def mcd_recursivo(a: int, b: int) -> int:
    validar_entero(a, "Los valores deben ser enteros no negativos.")
    validar_entero(b, "Los valores deben ser enteros no negativos.")
    if b == 0:
        return a
    return mcd_recursivo(b, a % b)


if __name__ == "__main__":
    print("Compra de ejemplo:", calcular_compra(12.5, 7.5, descuento=10))
    print("Presupuesto de ejemplo:", resumir_presupuesto(100, [25, 12.5]))
    print("Factorial de 5:", factorial_recursivo(5))
