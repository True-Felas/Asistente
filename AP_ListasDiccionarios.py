def buscar_contacto(contactos: list[dict[str, str]], nombre: str) -> list[dict[str, str]]:
    criterio = nombre.casefold()
    return [contacto for contacto in contactos if criterio in contacto["nombre"].casefold()]


def ordenar_contactos(contactos: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(contactos, key=lambda contacto: contacto["nombre"].casefold())


if __name__ == "__main__":
    agenda = [
        {"nombre": "Juan", "telefono": "600111222"},
        {"nombre": "Juan Carlos", "telefono": "600333444"},
    ]
    print("Busqueda:", buscar_contacto(agenda, "lu"))
    print("Ordenados:", ordenar_contactos(agenda))
