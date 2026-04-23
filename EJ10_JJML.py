# Plan de clase #3
# Joseph de Jesús Marroquin de Leon

print("Bienvenido a la pizzeria.\nTipos de pizza\n1- Vegetariana\n2- No vegetariana\n")
tipo = input("Introduce el número segun el tipo de pizza que quieres:")

if tipo == "1":
    print("Ingredientes:\n 1- Pimiento\n2- Tofu\n")
    ingrediente = input("Introduce el numero de el ingrediente: ")
    print("Pizza vegetariana con: ")
    if ingrediente == "1":
        print("pimiento")
    else: 
        print("tofu")
else:
    print("Ingredientes, no vegetarianas:\n 1- Peperoni\n 2- Jamón\n 3- Salmón\n")
    ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza no vegetarina con: ")
    if ingrediente == "1":
        print("peperoni")
    elif ingrediente == "2":
        print("jamón")
    else:
        print("salmón")
