cesta = input("Productos separados por comas: ")
productos = cesta.split(",")
for producto in productos:
    print(producto.strip())