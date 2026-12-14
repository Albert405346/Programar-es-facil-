
#-----------------------------------------------------------------------------------------------
# Programa: Escriure contingut dins un fitxer, sino té permisos d'escriptura, mostrar un error.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#-----------------------------------------------------------------------------------------------

try:
    with open("resultats03.txt", "w") as fitxer:
        fitxer.write("Aquests són els resultats de l'exercici.")

    print("El fitxer s'ha escrit correctament.")

except PermissionError: # 'PermissionError' - excepció integrada que mostra un error si no ha permisos per a realitzar allò que els requereix.
    print("Error: No tens permisos per escriure en aquest fitxer.")
