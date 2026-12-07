def es_par(numero: int) -> bool:
    return numero % 2 == 0


if __name__ == "__main__":
    valor = 8
    print(f"{valor} es par: {es_par(valor)}")
