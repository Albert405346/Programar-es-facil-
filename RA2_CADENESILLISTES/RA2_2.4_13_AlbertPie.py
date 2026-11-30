
def sumar_llista(llista):
    suma = 0

    for num in llista:
        suma = suma + num

    return suma

numeros = [2, 4, 6, 8, 10]

print("La suma és:", sumar_llista(numeros))

