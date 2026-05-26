def area_rectangulo(base, altura):
    area = base * altura
    return area

if __name__ == "__main__":
    base = float(input("Ingrese la base del rectángulo: "))
    altura = float(input("Ingrese la altura del rectángulo: "))
    resultado = area_rectangulo(base, altura)
    print(f"El área del rectángulo es: {resultado}")