#Matriz_de_inventario: [Codigo, Nombre, Stock Actual, Stock Minimo]
inventario = [
    ["COD01", "Lápiz", 10, 15],
    ["COD02", "Cuaderno", 25, 20],
    ["COD03", "Borrador", 5, 10],
    ["COD04", "Regla", 12, 12],
    ["COD05", "Esfero", 30, 25]
]

#Modulo_para_calcular_la_cantidad_a_pedir
def calcularpedido(stockactual, stock_minimo):
    if stockactual < stock_minimo:
        return stock_minimo - stockactual
    else:
        return 0

#Generar_lista_de_pedidos
pedidos = []
for articulo in inventario:
    codigo, nombre, stockactual, stock_minimo = articulo
    cantidadpedir = calcularpedido(stockactual, stock_minimo)
    pedidos.append([codigo, nombre, cantidadpedir])

#Imprimir_lista_de_pedidos
print("Lista de pedidos y cantidad a solicitar:")
for pedido in pedidos:
    if pedido[2] > 0:
        codigo, nombre, cantidad = pedido
        print(f"- {codigo} {nombre}: {cantidad}")