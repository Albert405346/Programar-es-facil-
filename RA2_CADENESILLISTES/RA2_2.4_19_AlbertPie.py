
#------------------------------------------------------------------------------------------------------------------------------
# Programa: A partir dels nombres dins d'una cadena, els afegim a una altra, multiplicant-los per dos i obtenint el seu doble.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 llista amb contingut previ / Una llista buida.
#------------------------------------------------------------------------------------------------------------------------------

numeros = [2, 4, 6, 8, 10]

dobles = []

for num in numeros:
    dobles.append(num * 2)

print("Resultat:", dobles)
