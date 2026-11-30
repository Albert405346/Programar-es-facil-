
#---------------------------------------------------------------------------------------
# Programa: Comprovem, a partir d'una llista de nombres, els duplicats i els descartem.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 llista amb contingut previ.
#---------------------------------------------------------------------------------------

numeros = [1, 2, 3, 2, 4, 1, 5, 3]

sense_duplicats = []

for num in numeros:
    if num not in sense_duplicats:
        sense_duplicats.append(num)

print("Llista sense duplicats:", sense_duplicats)
