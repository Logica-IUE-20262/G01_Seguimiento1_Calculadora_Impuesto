n1 = float(input("Ingrese la nota 1: "))
n2 = float(input("Ingrese la nota 2: "))
n3 = float(input("Ingrese la nota 3: "))
n4 = float(input("Ingrese la nota 4: "))
n5 = float(input("Ingrese la nota 5: "))
n6 = float(input("Ingrese la nota 6: "))
n7 = float(input("Ingrese la nota 7: "))

nota_final = (n1 * 0.10) + (n2 * 0.15) + (n3 * 0.20) + (n4 * 0.15) + (n5 * 0.15) + (n6 * 0.05) + (n7 * 0.20)

print("La nota final es:", nota_final)

if nota_final>= 3:
    print("usted gano la materia")
else:
    print ("usted perdio la materia")    
