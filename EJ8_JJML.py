# Plan de clase #3
# Joseph de Jesús Marroquin de Leon

evaluacion = float(input("Cunto Punteo sacaste en la evaluacion: "))

if evaluacion == 0.0:
    print("Inaceptable")
elif evaluacion >0.0 and evaluacion <= 0.4:
    print("Aceptable")
elif evaluacion >=0.6:
    print("Meritorio")
else:
    print("Error...")