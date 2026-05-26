alumnos = {}

def mostrar_menu():
    print("\n=== SISTEMA DE GESTION DE ALUMNOS ===")
    print("1 - Añadir un alumno a la lista.")
    print("2 - Ver la lista de alumnos.")
    print("3 - Ver cantidad de cursos.")
    print("4 - Salir.")
    return input("\nSeleccione una opcion: ")

def agregar_alumno():
    nombre = input("\nIngrese el nombre del alumno: ").strip()
    if not nombre:
        print("El nombre no puede estar vacio.")
        return
    try:
        cursos = int(input("Ingrese la cantidad de cursos: "))
        if cursos < 0:
            print("La cantidad de cursos no puede ser negativa.")
            return
        alumnos[nombre] = cursos
        print(f"\nAlumno '{nombre}' agregado correctamente con {cursos} cursos.")
    except ValueError:
        print("Error: Debe ingresar un numero valido.")

def ver_lista_alumnos():
    if not alumnos:
        print("\nNo hay alumnos registrados.")
        return
    print("\n=== LISTA DE ALUMNOS ===")
    for nombre, cursos in alumnos.items():
        print(f"{nombre}: {cursos} curso(s)")

def ver_cantidad_cursos():
    if not alumnos:
        print("\nNo hay alumnos registrados.")
        return
    nombre = input("\nIngrese el nombre del alumno: ").strip()
    if nombre in alumnos:
        print(f"\n{nombre} tiene {alumnos[nombre]} curso(s).")
    else:
        print(f"\nEl alumno '{nombre}' no se encuentra en la lista.")

def main():
    print("Bienvenido al Sistema de Gestion de Alumnos")
    while True:
        opcion = mostrar_menu()
        if opcion == "1":
            agregar_alumno()
        elif opcion == "2":
            ver_lista_alumnos()
        elif opcion == "3":
            ver_cantidad_cursos()
        elif opcion == "4":
            print("\nGracias por usar el sistema. Hasta luego!")
            break
        else:
            print("\nOpcion invalida. Por favor, seleccione una opcion del 1 al 4.")

if __name__ == "__main__":
    main()