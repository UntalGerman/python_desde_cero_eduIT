def separar_pares_impares(lista):
    pares = []
    impares = []
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)
    return [pares, impares]

if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    resultado = separar_pares_impares(numeros)
    print(f"Lista original: {numeros}")
    print(f"Resultado: {resultado}")
    print(f"Pares: {resultado[0]}")
    print(f"Impares: {resultado[1]}")