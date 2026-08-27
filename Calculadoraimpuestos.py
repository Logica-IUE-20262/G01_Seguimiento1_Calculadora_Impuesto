nombre = input("Ingrese su nombre: ")
apellidos = input("Ingrese sus apellidos: ")
edad = int(input("Ingrese su edad: "))

estrato = int(input("Ingrese su estrato socioeconómico (0 a 6): "))

while estrato < 0 or estrato > 6:
    print("Estrato no válido")
    estrato = int(input("Ingrese nuevamente su estrato: "))

print("A = Empleado del Gobierno")
print("B = Desempleado")
print("C = Empleado sector privado")
print("D = Empleado rama académica")

ocupacion = input("Ingrese su ocupación: ").upper()

while ocupacion not in ["A", "B", "C", "D"]:
    print("Ocupación no válida")
    ocupacion = input("Ingrese nuevamente su ocupación: ").upper()

dias = int(input("Ingrese los días que vivió en Medellín durante 2025: "))

while dias < 0 or dias > 365:
    print("Los días deben estar entre 0 y 365")
    dias = int(input("Ingrese nuevamente los días: "))

if estrato == 0:
    impuestos = 0

elif estrato >= 1 and estrato <= 2:
    impuestos = 500 * dias

elif estrato >= 3 and estrato <= 4:
    impuestos = 1500000 + (50000 * dias)

elif estrato == 5:
    impuestos = 250000 * dias

else:
    impuestos = 350000 * dias

if ocupacion == "A":
    descuento = 50

elif ocupacion == "B":
    descuento = 10

elif ocupacion == "C":
    descuento = 5

else:
    descuento = 7.5

impuestosF = impuestos - (impuestos * descuento / 100)

print()
print("Nombre:", nombre, apellidos)
print("Valor total sin descuento: $", impuestos)
print("Porcentaje de descuento:", descuento, "%")
print("Valor final con descuento: $", impuestosF)

respuesta = input("¿Desea pagar en dólares? (S/N): ").upper()

if respuesta == "S":

    TRM = 3703.28

    impuestosUSD = impuestosF / TRM
    impuestosUSD = impuestosUSD + 50
    comision = impuestosUSD * 0.001
    totalUSD = impuestosUSD + comision
    convertir = totalUSD * TRM

    print()
    print("Valor a pagar en dólares: $", totalUSD)
    print("Valor equivalente en pesos: $", convertir)

    if convertir < impuestosF:
        print("Conviene pagar en dólares")
    else:
        print("Conviene pagar en pesos colombianos")

else:
    print("Conviene pagar en pesos colombianos")
