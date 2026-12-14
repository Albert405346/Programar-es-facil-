
# 6

#----------------------------------------------------------------------------
# Funció: Multiplicar una seqüència de nombres consecutius per ella mateixa.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#
# Especificacions d'entrada: 1 sèrie de nombres enters.
#----------------------------------------------------------------------------

def multiplica_tot(*nombres): 
    resultat = 1 # Iniciem una variable comptadora a 1.

    for nombre in nombres: # Recorrem la llista composta a 'main.py' i multipliquem cada número per ell durant cada volta.
        resultat *= nombre
    return resultat # Retornem els resultats.
