
paraula = input("Introdueix una paraula: \n")

paraula = paraula.lower()

if paraula == paraula[:: -1]:
    print("És un palíndrom: ", paraula)
else:
    print("No és un palíndrom: ", paraula)
