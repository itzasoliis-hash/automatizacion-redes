cantidad = float(input("Cantidad a invertir: "))
interes = float(input("Interés anual (%): "))
anios = int(input("Número de años: "))
capital = cantidad * (1 + interes / 100) ** anios
print("Capital obtenido:", round(capital, 2))