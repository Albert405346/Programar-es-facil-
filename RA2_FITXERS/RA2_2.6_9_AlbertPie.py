
#---------------------------------------------------------------------------------------------------------------------------
# Programa: Intentar llegir un arxiu i si no existeix, crear-lo automàticament. A la segona execució, mostrar el contingut.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#---------------------------------------------------------------------------------------------------------------------------

try:
    with open("dades05.txt", "r") as arxiu:
        contingut = arxiu.read()
        print(contingut)

except FileNotFoundError: # 'FileNotFound' - excepció integrada que mostra un error si l'arxiu o ruta d'aquest no existeix.
    with open("dades05.txt", "w") as arxiu:
        arxiu.write("Fitxer creat automàticament!")

    print("El fitxer no existia, s'ha creat automàticament.")