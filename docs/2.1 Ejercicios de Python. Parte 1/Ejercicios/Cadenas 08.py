precio = input("Precio en euros (con dos decimales, ej. 3.49): ")
euros, centimos = precio.split(".")
print(euros, "euros y", centimos, "céntimos")