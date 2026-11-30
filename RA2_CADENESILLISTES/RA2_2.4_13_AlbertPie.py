
#----------------------------------------------------------------
# Programa: Sumar tots els nombres d'una llista d'elements.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 funció que calculi la suma total.
#----------------------------------------------------------------

def sumar_llista(llista):
    suma = 0

    for num in llista:
        suma = suma + num

    return suma

numeros = [2, 4, 6, 8, 10]

print("La suma és:", sumar_llista(numeros))
