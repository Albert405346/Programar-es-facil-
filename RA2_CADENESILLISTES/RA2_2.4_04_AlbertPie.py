
#------------------------------------------------------------------------------------------------------------------
# Programa: Verficiar si la paraula introduida és un palíndrom; s'escriu igual de dreta a esquerra i a la inversa.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#------------------------------------------------------------------------------------------------------------------

paraula = input("Introdueix una paraula: \n")

paraula = paraula.lower()

if paraula == paraula[:: -1]:
    print("És un palíndrom: ", paraula)
else:
    print("No és un palíndrom: ", paraula)
