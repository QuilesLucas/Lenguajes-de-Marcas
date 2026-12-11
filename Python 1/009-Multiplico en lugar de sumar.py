"""
	Calculadora de IVA python
	Version 1.0
	de Lucas Quiles
"""

# le pedimos informacion de entrada al usuario
base = input("Introduce la base de la factura: ")
print("La base que has introducido es: ",base)
#Antes que nada convierto la base en un entero
base = int(base)
#Ahora le calculo el IVA
IVA = base * 0.21
# Y ahora calculo el total
total = base + IVA
# Y lo saco por pantalla
print("Mira: ")
print("Tu base era de",base,"€")
print("El IVA es de",IVA,"€")
peint("El total de la factura es de",total,"€")