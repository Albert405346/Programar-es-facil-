
frase = input("Introdueix una frase: \n")

vocals = "aeiouAEIOU"
comptador = 0

for i in frase:
    if (i in vocals):
        comptador += 1

print("La frase té: ", comptador, "vocals.")
