
#---------------------------------------------------------------------------------------
# Programa: Lleginr un fitxer,en mode lectura i excriptura, afegint una línea al final.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#---------------------------------------------------------------------------------------

with open("missatge01.txt", "r+") as fitxer:
    contingut = fitxer.read()
    print(contingut)
    fitxer.seek(0, 2) # '.seek' - anar a l'última línia d'un arxiu.
    fitxer.write("\nAquesta és una nova línia.")