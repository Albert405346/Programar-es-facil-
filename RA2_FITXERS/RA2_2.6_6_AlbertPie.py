
#------------------------------------------------------------------------------------
# Programa: Si el fitxer existeix es llegeix el contingut, sino, es mostra un error.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#------------------------------------------------------------------------------------

import os

if os.path.exists("dades.txt"): # 'os.path.exists' - comprova si la ruta o el nom de l'arxiu existeix.
    with open("dades.txt", "r") as fitxer:
        contingut = fitxer.read()
        print(contingut)
else:
    print("Error: El fitxer dades.txt no existeix.")