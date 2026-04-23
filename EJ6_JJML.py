# Plan de clase #3
# Joseph de Jesús Marroquin de Leon

nombre = input("¿Cómo te llamas? ")
Genero = input("¿Cuál es tu sexo (M o F)? ")
if Genero == "M":
    if nombre.lower() < "m":
        grupo = "A"
    else:
        grupo = "B"
else:
    if nombre.lower() > "n":
        grupo = "A"
    else:
        grupo = "B"
print("Tu grupo: " + grupo)