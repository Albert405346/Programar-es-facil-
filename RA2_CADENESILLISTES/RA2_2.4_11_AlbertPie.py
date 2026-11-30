
nombres = [22, 55, 125, 12485, 25155, 2]

major = nombres[0]
menor = nombres[0]

for nombre in nombres:
    if nombre > major:
        major = nombre
    else:
        menor = nombre

print("El nombre major és: ", major, "i el menor és: ", menor)
