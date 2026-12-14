
# 10

#-----------------------------------------------------------------------
# Funció: Filtrar els nombres parells a partir d'una llista de números.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#
# Especificacions d'entrada: 1 llista de nombres enters i positius.
#-----------------------------------------------------------------------

def filtra_parells(llista):
    return [nombre for nombre in llista if nombre % 2 == 0] # Amb aquest format de bucle for, determinem els parells. 