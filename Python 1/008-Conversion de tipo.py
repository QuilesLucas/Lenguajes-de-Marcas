"""
	Calculadora de IVA python
	Version 1.0
	de Lucas Quiles
"""

# le pedimos informacion de entrada al usuario
base = input("Introduce la base de la factura: ")
print("La base que has introducido es: ",base)
#Antes que nda convierto la base en un entero
base = int(base)
#Ahora le sumo 100
base = base + 100
# Y lo saco por pantalla
print("Ahora la base vale: ",base)