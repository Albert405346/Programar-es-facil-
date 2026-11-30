
#-----------------------------------------------------------------------------------
# Programa: Mostrar les paraules d'una cadena de text, una per una, individualment.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#-----------------------------------------------------------------------------------

frase = input("Introdueix una frase: \n")

paraules = frase.split()

for paraula in paraules:
    print(paraula)
