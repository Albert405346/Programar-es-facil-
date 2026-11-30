
#--------------------------------------------------------------------------------
# Programa: Comptar cuantes vegades apareix un lletra, 
# d'una frase feta per l'usuari i una lletra a buscar intruduida per ell, també.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 1 cadena de text.
#--------------------------------------------------------------------------------

cadena = input("Introdueix una frase: \n")
lletra = input("Introdueix una lletra: \n")

cadena = cadena.lower()

comptador = cadena.count(lletra.lower())

print("La lletra apareix", comptador, "vegades.")
