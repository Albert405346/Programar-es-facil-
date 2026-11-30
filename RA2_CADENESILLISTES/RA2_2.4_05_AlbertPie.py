
#------------------------------------------------------------------------------------------------------------
# Programa: Reemplaçar, a partir d'una cadena de text intruida per l'usuari, tots els caràcters "a" per "@".
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#------------------------------------------------------------------------------------------------------------

frase = input("Introdueix una frase: \n")

frase = frase.lower()

nova_frase = frase.replace("a", "@")

print(nova_frase)
