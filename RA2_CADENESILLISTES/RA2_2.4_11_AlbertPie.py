
#------------------------------------------------------------------------
# Programa: Trobar, a partir d'una llista de números, el més gran/petit.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 llista de nombres enters.
#------------------------------------------------------------------------

nombres = [22, 55, 125, 12485, 25155, 2]

major = nombres[0]
menor = nombres[0]

for nombre in nombres:
    if nombre > major:
        major = nombre
    else:
        menor = nombre

print("El nombre major és: ", major, "i el menor és: ", menor)
