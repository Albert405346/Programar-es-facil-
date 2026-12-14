
#-----------------------------------------------------------
# Programa: Llegir el contingut d'un arxiu línia per línia.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#-----------------------------------------------------------

with open("missatge01.txt", "r") as arxiu:
    linea1 = arxiu.readline() # '.readline' - llegir el contingut línia a línia.
    linea2 = arxiu.readline()
    print(linea1)
    print(linea2)