# Plan de clase #3
# Joseph de Jesús Marroquin de Leon

edad = int(input("Introduce tu edad: "))

if edad < 4:
    precio = 0
elif edad <= 18:
    precio = 5
else:
    precio = 10

print("El precio de la entrada es", precio, "€.")