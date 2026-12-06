# GUILLERMO OLARTE 
# 
# Se dispone de una matriz que contiene información de inventario, con el siguiente formato:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido.

# Se requiere desarrollar una herramienta que determine qué artículos necesitan ser reabastecidos.
# Implementar una función que determine la cantidad exacta a pedir para cada artículo.

codigo_articulo = {
    1: "Teclado Mecánico",
    2: "Mouse Inalámbrico",
    3: "Monitor 24 pulgadas",
    4: "Cable HDMI 2m",
    5: "Memoria USB 64GB",
}
STOCK_MINIMO = 20


def calcular_cantidad_a_pedir(
    codigo: int,
    stock_actual: int,
    stock_minimo: int,
) -> int:
    """Verificar cuantas unidades se solicita en cada articulo."""
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError(f"El stock no puede ser negativo para {codigo}.")
    return max(stock_minimo - stock_actual, 0)


def leer_stock() -> int:
    while True:
        try:
            stock = int(input("Stock actual: "))
        except ValueError:
            print("Ingrese un numero entero.")
            continue

        if stock < 0:
            print("El stock no puede ser negativo.")
            continue
        return stock


def main() -> None:
    inventario = []
    codigos_ingresados = set()

    while len(inventario) < len(codigo_articulo):
        try:
            codigo = int(input("Ingrese el codigo del articulo (1-5): "))
        except ValueError:
            print("Ingrese un codigo numerico.")
            continue

        if codigo not in codigo_articulo:
            print("Codigo no reconocido. Intente nuevamente.")
            continue
        if codigo in codigos_ingresados:
            print("Ese codigo ya fue ingresado.")
            continue

        stock_actual = leer_stock()
        nombre = codigo_articulo[codigo]
        inventario.append([codigo, nombre, stock_actual, STOCK_MINIMO])
        codigos_ingresados.add(codigo)

    print("\nArticulo | Cantidad a solicitar")
    for codigo, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(
            codigo,
            stock_actual,
            stock_minimo,
        )
        print(f"{nombre} | {cantidad}")


if __name__ == "__main__":
    main()




