
# 9

#---------------------------------------------------------------
# Funció: Retornar l'estat de la persona segons el rang d'edat.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#
# Especificacions d'entrada: 1 número enter i positiu.
#---------------------------------------------------------------

def estat_persona(edat): # Aquesta funció determina l'estat de la persona mitjançant condicionals.
    if (edat < 18):
        return edat, "Ets menor d'edat."
    if (edat > 18 and edat < 65):
        return edat, "Ets adult."
    if (edat > 65):
        return edat, "Estás jubilat."
