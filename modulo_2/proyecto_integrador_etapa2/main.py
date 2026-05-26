alumnos = []

usuario = input("Ingrese nombre de usuario: ")
contrasena = input("Ingrese la contraseña: ")

if usuario == "admin" and contrasena == "uni123":
    opcion = ""
    while opcion != "3":
        print("\nIngrese el número de la operación que desea ejecutar:")
        print("1 - Añadir un alumno a la lista.")
        print("2 - Ver la lista de alumnos.")
        print("3 - Salir.")
        opcion = input()
        
        if opcion == "1":
            nombre = input("Ingrese el nombre del alumno: ")
            cursos = int(input("Ingrese la cantidad de cursos: "))
            alumnos.append([nombre, cursos])
            print("¡El alumno fue añadido a la lista!")
        
        elif opcion == "2":
            print("\nLista de alumnos:")
            for alumno in alumnos:
                print(f"{alumno[0]} - {alumno[1]} cursos")
        
        elif opcion == "3":
            print("¡Gracias por utilizar el programa!")
        
        else:
            print("La opción ingresada no es correcta, vuelva a intentarlo.")
else:
    print("Usuario y/o contraseña incorrecta")