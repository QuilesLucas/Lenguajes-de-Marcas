"""
	Programa que te ofende
	Version1.0
	Hecho por Lucas
"""
####### INTRODUCIMOS DATOS ###############
edad = input("Introduce tu edad: ")
edad = int(edad)
####### FASE DE CALCULOS #################
if edad < 10:
	print("Eres un niño")
elif edad >= 10 and edad < 20:
	print("Eres un adolescente")
elif edad  >= 20 and edad < 40:
	print("Espabila que se te comen la tostada")
elif edad >= 40 and edad < 60:
	print("Disfruta de tu trabajo y jubilate ya")
else:
	print("Ya no eres nada joven")