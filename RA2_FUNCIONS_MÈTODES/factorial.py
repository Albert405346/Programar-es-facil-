
# 8

#-------------------------------
# Funció:
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#
# Especificacions d'entrada: 
#------------------------------

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)