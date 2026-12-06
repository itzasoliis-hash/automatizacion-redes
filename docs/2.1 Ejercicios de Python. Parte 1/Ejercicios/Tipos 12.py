barras = int(input("Barras vendidas que no son del día: "))
precio = 3.49
descuento = precio * 0.60
total = barras * (precio - descuento)
print("Precio habitual de una barra: $", precio)
print("Descuento por no ser fresca: $", round(descuento, 2))
print("Costo final total: $", round(total, 2))