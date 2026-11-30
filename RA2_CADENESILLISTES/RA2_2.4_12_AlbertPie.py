
#------------------------------------------------------------------------------------------
# Programa: Plenar un llistar d'elements buida amb cinc paraules introduides per l'usuari.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 llista d'elements buida / 5 paraules.
#------------------------------------------------------------------------------------------

paraules = []

for i in range(5):
    paraula = input("Introdueix una paraula: ")
    paraules.append(paraula)

print("Llista de paraules:", paraules)
