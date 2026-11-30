
numeros = [1, 2, 3, 2, 4, 1, 5, 3]

sense_duplicats = []

for num in numeros:
    if num not in sense_duplicats:
        sense_duplicats.append(num)

print("Llista sense duplicats:", sense_duplicats)
