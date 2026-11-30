
#-------------------------------------------------------------------------------
# Programa: Localitzar les vocals dins d'úna cadena de text i comptar el total.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#-------------------------------------------------------------------------------

frase = input("Introdueix una frase: \n")

vocals = "aeiouAEIOU"
comptador = 0

for i in frase:
    if (i in vocals):
        comptador += 1

print("La frase té: ", comptador, "vocals.")
