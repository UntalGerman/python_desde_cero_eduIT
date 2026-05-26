def forzar_ingreso_numerico(valor):
    while True:
        try:
            numero = int(valor)
            return numero
        except ValueError:
            valor = input("Error: Ingrese un número válido: ")

if __name__ == "__main__":
    entrada = input("Ingrese un número: ")
    resultado = forzar_ingreso_numerico(entrada)
    print(f"Número ingresado correctamente: {resultado}")