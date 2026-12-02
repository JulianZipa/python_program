#Nombre del estudiante: Julian Andres Zipa Rodriguez
#Grupo: 213022_471
#Programa: Ingeniería de Sistemas
#Codigo Fuente: Autoría Propia

#---------------------------------- Matriz de Articulos ----------------------------------

inventario = [
    ["A01", "Play Station 5", 12, 50],
    ["A02", "Xbox Series X", 7, 50],
    ["A03", "Xbox Series S", 20, 30],
    ["A04", "Nintendo Switch", 45, 30],
    ["A05", "Steam Deck", 30, 20],
]

#---------------------------------- Modulos ----------------------------------

def pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_requerida = stock_minimo - stock_actual
        return cantidad_requerida
    else:
        return 0
    
#---------------------------------- Ciclo de Codigo ----------------------------------

for articulo in inventario:
    cantidad_requerida = pedido(articulo[2], articulo[3])
    if cantidad_requerida > 0:
        print(f"Se necesitan pedir {cantidad_requerida} unidades de {articulo[1]}")
    else:
        print(f"No se necesitan pedir unidades de {articulo[1]}")