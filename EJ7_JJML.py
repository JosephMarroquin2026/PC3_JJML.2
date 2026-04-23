# Plan de clase #3
# Joseph de Jesús Marroquin de Leon

renta = float(input("Cuanto pagas de renta: "))

if renta <= 10000:
    print("Te corresponde un imposito del '5%'")
elif renta >10001 and renta <=20000:
    print("Te corresponde un imposito del '15%'")
elif renta >20001 and renta <=35000:
    print("Te corresponde un imposito del '20%'")
elif renta >35001 and renta <=60000:
    print("Te corresponde un imposito del '30%'")
elif renta >60000:
    print("Te corresponde un imposito del '45%'")
else:
    print("Error...")