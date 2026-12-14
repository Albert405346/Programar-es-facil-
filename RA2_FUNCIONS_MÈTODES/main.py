
#------------------------------------------------------------------
# = = = = = FITXER main.py PER A LA CRIDA A LES FUNCOINS = = = = =
#
# Autor: Albert Pie Santamaria
#
# Curs: 1rº asix
#
# Data: 14 / 12 / 2026
#------------------------------------------------------------------

# EX. 1: SALUDA

from saluda import saluda # Importem les funcions d'aquesta manera o amb, només, import.

saluda() # Les cridem amb el nom seguit d'un parèntesis buit, per a no especificar contingut.
saluda()
saluda() 

# EX. 2: SUMA
 
from suma import suma

print("\nLes sumes són: ")

suma(2, 3) # O amb contingut (paràmetres).
suma(-5, 7)
suma(10, 20)

# EX. 3: AREA

from area import area_rectangle

print("\nL'àrea dels rectangles és: ")

area_rectangle(3, 4)
area_rectangle(8, 2)
area_rectangle(5, 10)

# EX. 4: ES_PARELL

from parell import es_parell

llista = [1, 2, 3, 4, 5, 6]

print("\nEl resultat de la llista és: ")

for i in llista:
    if (es_parell(i)):
        print("El número", i, "és parell:", True)
    else:
        print("El número", i, "és senar:", False)

# EX. 5: SALUDA2

from saluda2 import saluda_nom

print("\nNom predeterminat i noms substituts: ")

saluda_nom("Joan")
saluda_nom()
saluda_nom("Laia")

# EX. 6: MULTIPLICAR

from multiplicar import multiplica_tot

print("\nMultiplicació final:")

print(multiplica_tot(2, 3, 4, 5))

# EX. 7: MÁXIM

from maxim import nombre_maxim

print("\nEl màxim és:")

nombre_maxim(3, 7, 5)
nombre_maxim(10, 2, 8)
nombre_maxim(1, 1, 1,)

# EX. 8: FACTORIAL

from factorial import factorial

print("\nNombres factorials:")

print(factorial(0))
print(factorial(3))
print(factorial(5))   

# EX. 9: PERSONA

from persona import estat_persona

print("\nEstat de les persones:")

print(estat_persona(12))
print(estat_persona(25))
print(estat_persona(70))

# EX. 10: FILTRAR

from filtrar import filtra_parells

numeros = [1, 2, 3, 4, 5, 6, 7, 8]
numeros2 = [10, 15, 20, 25, 30]

resultat = filtra_parells(numeros)
resultat2 = filtra_parells(numeros2)

print("\nEls números parells són:")

print(resultat)
print(resultat2)

# EX. 2: CONVERSIONS (MODULS)

import conversions

temperatures_celsius = [0, 20, 25, 37, 100]

print("\nConversió de Celsius a Fahrenheit:")
for c in temperatures_celsius:
    f = conversions.celsius_a_fahrenheit(c)
    print(f"{c} °C = {f:.2f} °F")

temperatures_fahrenheit = [32, 68, 77, 98.6, 212]

print("\nConversió de Fahrenheit a Celsius:")
for f in temperatures_fahrenheit:
    c = conversions.fahrenheit_a_celsius(f)
    print(f"{f} °F = {c:.2f} °C")

# EX. 3: GEOMETRIA (MODULS)

from geometria import area_quadrat, area_cercle, area_rectangle

print("\nÀrees dels quadrats:")
print(area_quadrat(4))
print(area_quadrat(5))
print(area_quadrat(6))

print("\nÀrees dels cercles:")
print(area_cercle(8))
print(area_cercle(5))
print(area_cercle(2))

print("\nÀrees dels rectangles:")
print(area_rectangle(7, 7))
print(area_rectangle(2, 8))
print(area_rectangle(3, 9))

# EX. 4: RANDOM (MODULS)

from aleatori import tirar_dau

print("\nLlençades del dau:")

tirar_dau(8)

# EX. 4: TEXT/TX (MODULS)

import textos as tx

frase1 = ("hola, hem dic Albert!")
frase2 = ("HOLA, HEM DIC ALBERT!")
frase3 = ("hola, hem dic Albert!")

print(tx.majuscules(frase1))
print(tx.minuscules(frase2))
print(tx.capitalitzar(frase3))