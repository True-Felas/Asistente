def calcular_area_rectangulo(base: float, altura: float) -> float:
    if base < 0 or altura < 0:
        raise ValueError("La base y la altura no pueden ser negativas.")
    return base * altura


def calcular_precio_final(
    precio: float, descuento: float = 0.0, iva: float = 21.0
) -> float:
    if precio < 0 or not 0 <= descuento <= 100 or iva < 0:
        raise ValueError("Revisa el precio, el descuento y el IVA.")
    return round(precio * (1 - descuento / 100) * (1 + iva / 100), 2)


if __name__ == "__main__":
    print(f"Area: {calcular_area_rectangulo(5, 3)}")
    print(f"Precio final: {calcular_precio_final(100, descuento=10):.2f} €")
