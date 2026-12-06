deposito = float(input("Cantidad depositada: "))
anio1 = deposito * 1.04
anio2 = anio1 * 1.04
anio3 = anio2 * 1.04
print("Tras el primer año:", round(anio1, 2))
print("Tras el segundo año:", round(anio2, 2))
print("Tras el tercer año:", round(anio3, 2))