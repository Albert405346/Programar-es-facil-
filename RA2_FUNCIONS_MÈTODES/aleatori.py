
# MODULS

import random

def tirar_dau(n):
    suma = 0

    for i in range(n):
        resultat = random.randint(1, 6)
        print("Resultat:", resultat)
        suma += resultat

    mitjana = suma / n
    print("La mitjana és:", mitjana)
