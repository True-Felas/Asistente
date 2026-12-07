def ordenar_por_precio(productos: list[dict[str, object]]) -> list[dict[str, object]]:
    return sorted(productos, key=lambda producto: float(producto["precio"]))


def filtrar_mayores_que(valores: list[float], minimo: float) -> list[float]:
    return list(filter(lambda valor: valor > minimo, valores))


if __name__ == "__main__":
    productos = [
        {"nombre": "Cuaderno", "precio": 2.5},
        {"nombre": "Mochila", "precio": 18.0},
    ]
    print("Orden por precio:", ordenar_por_precio(productos))
    print("Mayores que 10:", filtrar_mayores_que([3, 10, 12, 25], 10))
