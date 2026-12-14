
#---------------------------------------------------------
# Programa: Escriure contingut dins un arxiu i llegir-lo.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#---------------------------------------------------------

with open("missatge01.txt", "w") as arxiu: # Obrim un fitxer amb with (també, es tanca automàticament), i:

# Llegir - "r" / Escriure - "w" - Escriure sense eliminar el contingut existent - "a",
# Lectura i escriptura - "r+", (sense borrar el contingut previ),
# Lestura i escriptura - "w+", (borrant el contingut previ).

    arxiu.write("Hola!\n") # '.write' - escriure.
    arxiu.write("Aquest és el meu primer fitxer!")

with open("missatge01.txt", "r") as arxiu:
    contingut = arxiu.read() # '.read' - llegir.
    print(contingut)
