INICIO
Escribir "Ingrese su nombre y apellidos"
Leer nombre y apellidos

Print "Ingrese su edad"
Leer edad

Estrato = >=0 y <=6
Escribir "Ingrese su estrato socioeconomico"
Leer Estrato

Escribir "Ingrese su ocupación:"
Leer ocupacion

Empleado del Gobierno = A
Desempleado = B
Empleado sector privado = C 
Empleado rama academica = D

Escribir "Ingrese los días que vivió en Medellín durante 2025:"
Leer dias


Impuestos = Impuestos
Dia = dias

Si Estrato = 0 Entonces 
Impuestos = $0

Si Estrato >= 1 y <=2 Entonces
Impuestos = $500 x dias

Si Estrato >=3 y <=4 Entonces
Impuestos = $1500.000 + 50.000 x dias

Si Estrato = 5 Entonces
Impuestos = $250.000 x dias

Si Estrato = 6 Entonces
Impuestos = $350.000 x dias

ImpuestosF= Total

Si Ocupación = A entonces
ImpuestosF = Impuestos - 50%

Si Ocupación = B entonces
ImpuestosF = Impuestos - 10%

Si Ocupación = C entonces 
ImpuestosF = Impuestos - 5%

Si Ocupación = D entonces 
ImpuestosF = Impuestos - 7.5%

Descuento
A = (-50%)
B = (-10%)
C = (-5%)
D = (-7.5%)

Escribir ("El resultado de los impuestos para (Nombre y apellido) es de:")
Escribir ("Valor total sin descuento es:(Impuestos)")
Escribir ("Porcentaje de descuento aplicado: (Descuento):")
Escribir ("El valor final con el descuento aplicado es igual a: (ImpuestosF)")
 



