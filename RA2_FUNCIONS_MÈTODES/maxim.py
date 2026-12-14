
# 7

#-------------------------------------------------------------------
# Funció: Retornar el nombre més gran a partir d'un quants donats.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#
# Especificacions d'entrada: 1 sèrie de números.
#------------------------------------------------------------------

major = 0

def nombre_maxim(a, b, c): # Implementem una funció que calcula, mitjançant condicionals, el nombre més gran.
    if (a > b and a > c):
        major = a
        print("El nombre més gran és: ", a)
    if (b > a and b > c):
        major = b
        print("El nombre més gran és: ", b)
    if (c > a and c > b):
        major = c
        print("El nombre més gran és: ", c)
