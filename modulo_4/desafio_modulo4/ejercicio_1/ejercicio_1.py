def multiplicar_lista(lista, valor):
    nueva_lista = []
    for elemento in lista:
        nueva_lista.append(elemento * valor)
    return nueva_lista

if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5]
    multiplicador = 3
    resultado = multiplicar_lista(numeros, multiplicador)
    print(f"Lista original: {numeros}")
    print(f"Multiplicador: {multiplicador}")
    print(f"Resultado: {resultado}")