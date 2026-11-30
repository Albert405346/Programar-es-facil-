
#-----------------------------------------------------------------------
# Programa: Inversió dels elements presents dins una llista de nombres.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 llista d'elements buida.
#-----------------------------------------------------------------------

def invertir_llista(llista):
    nova_llista = []

    for i in range(len(llista) - 1, -1, -1):
        nova_llista.append(llista[i])

    return nova_llista

numeros = [1, 2, 3, 4, 5]

print("Llista invertida:", invertir_llista(numeros))

