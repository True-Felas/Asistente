def factorial(numero: int) -> int:
    if numero < 0:
        raise ValueError("El factorial solo esta definido para enteros no negativos.")
    if numero <= 1:
        return 1
    return numero * factorial(numero - 1)


def fibonacci(posicion: int) -> int:
    if posicion < 0:
        raise ValueError("La posicion debe ser un entero no negativo.")
    if posicion <= 1:
        return posicion
    return fibonacci(posicion - 1) + fibonacci(posicion - 2)


def mcd_recursivo(a: int, b: int) -> int:
    if a < 0 or b < 0:
        raise ValueError("Los valores deben ser enteros no negativos.")
    if b == 0:
        return a
    return mcd_recursivo(b, a % b)


if __name__ == "__main__":
    print("5! =", factorial(5))
    print("F(8) =", fibonacci(8))
    print("MCD(48, 18) =", mcd_recursivo(48, 18))
