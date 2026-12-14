
#---------------------------------------------------------------------------------------------------------------
# Programa: Escriure dades dins un arxius i convertir-les a nombres enters, si no són enters, mostrar un error.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#---------------------------------------------------------------------------------------------------------------

with open("nombres04.txt", "w") as arxiu:
    arxiu.write("2\n")
    arxiu.write("4\n")
    arxiu.write("6.4\n")
    arxiu.write("8\n")
    arxiu.write("10\n")

with open("nombres04.txt", "r") as arxiu:

    for linia in arxiu:
        try:
            nombre = int(linia)
            print("Nombre enter: ", nombre)

        except ValueError:
            print("Error: Aquesta línia no és un nombre enter!", linia.strip())