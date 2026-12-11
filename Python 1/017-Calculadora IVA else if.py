"""
	
	Programa de calculadora de muchos impuestos
	v1.0 por Lucas Quiles
"""

############### INTRODUCE DATOS #################

base = input("Introduce la base de la factura: ")

base = int(base)

print("Escoge tu IVA: ")
print("1. General 21%")
print("2. Reducido 10%")
print("3. SuperReducido 4%")
print("4. Extento 0%")
opcion = input("Escoge una opcion: ")

############## REALIZAR CALCULOS ################

iva = 0
if opcion == "1":
	iva = base*0.21
elif opcion == "2":
	iva = base*0.1
elif opcion == "3":
	iva = base*0.04
elif opcion == "4":
	iva = base*0

total = base + iva


############ SACANDO RESULTADOS ###############

print("Calculador de facturas:")
print("Tu base es de",base,"€")
print("Tu iva es de",iva,"€")
print("El total es de:",total,"€")
