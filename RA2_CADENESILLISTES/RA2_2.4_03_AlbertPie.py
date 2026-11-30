
#----------------------------------------------------------------
# Programa: Revertir una cadena de text introduïda per l'usuari.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#----------------------------------------------------------------

cadena = input("Introdueix una frase: \n")

cadena_revertida = cadena[:: -1]

print(cadena_revertida)
