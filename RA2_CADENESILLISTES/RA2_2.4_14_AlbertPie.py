
#-----------------------------------------------------------------------------------------
# Programa: Demanem 10 números a l'usuari, i d'un en un, determinem si és parell o senar.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 2 llistes buides / 10 números enters.
#-----------------------------------------------------------------------------------------

parells = []
senars = []

for i in range(10):
    num = int(input("Introdueix un número: "))

    if num % 2 == 0:
        parells.append(num)
    else:
        senars.append(num)

print("Nombres parells:", parells)
print("Nombres senars:", senars)

