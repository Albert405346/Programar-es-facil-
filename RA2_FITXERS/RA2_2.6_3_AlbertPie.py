
#----------------------------------------------------------------------
# Programa: Afegir contingut dins un fitxer sense eliminar l'existent.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#----------------------------------------------------------------------

with open("sortida02.txt", "a") as arxiu:
    arxiu.write("Quarta línia\n")
    arxiu.write("Quinta línia\n")
    arxiu.write("Sexta línia\n")