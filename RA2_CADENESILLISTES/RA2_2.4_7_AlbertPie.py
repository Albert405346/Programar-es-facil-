
cadena = input("Introdueix una frase: \n")
lletra = input("Introdueix una lletra: \n")

cadena = cadena.lower()

comptador = cadena.count(lletra.lower())

print("La lletra apareix", comptador, "vegades.")
