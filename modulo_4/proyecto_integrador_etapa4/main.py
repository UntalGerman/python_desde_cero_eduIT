import tkinter as tk
from tkinter import messagebox

alumnos = {}

def ver_lista_alumnos():
    try:
        if not alumnos:
            print("No hay alumnos registrados.")
            messagebox.showinfo("Lista de alumnos", "No hay alumnos registrados.")
        else:
            print("\n=== Lista de Alumnos ===")
            for nombre, cursos in alumnos.items():
                print(f"{nombre}: {cursos} cursos")
            mensaje = "\n".join([f"{nombre}: {cursos} cursos" for nombre, cursos in alumnos.items()])
            messagebox.showinfo("Lista de alumnos", mensaje)
    except Exception as e:
        print(f"Error al mostrar la lista: {e}")
        messagebox.showerror("Error", "Ocurrió un error al mostrar la lista")

def agregar_alumno():
    try:
        nombre = entry_nombre.get().strip()
        cursos_texto = entry_cursos.get().strip()
        if not nombre:
            messagebox.showwarning("Advertencia", "Ingrese un nombre válido")
            return
        if not cursos_texto:
            messagebox.showwarning("Advertencia", "Ingrese la cantidad de cursos")
            return
        try:
            cursos = int(cursos_texto)
            if cursos < 0:
                messagebox.showwarning("Advertencia", "La cantidad de cursos debe ser mayor o igual a 0")
                return
        except ValueError:
            messagebox.showwarning("Advertencia", "Ingrese un número válido de cursos")
            return
        alumnos[nombre] = cursos
        print(f"Alumno {nombre} agregado con {cursos} cursos")
        messagebox.showinfo("Éxito", f"Alumno {nombre} agregado correctamente")
        entry_nombre.delete(0, tk.END)
        entry_cursos.delete(0, tk.END)
    except Exception as e:
        print(f"Error al agregar alumno: {e}")
        messagebox.showerror("Error", "Ocurrió un error al agregar el alumno")

def ver_cantidad_cursos():
    try:
        nombre = entry_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Advertencia", "Ingrese un nombre para consultar")
            return
        if nombre in alumnos:
            cursos = alumnos[nombre]
            print(f"{nombre} tiene {cursos} cursos")
            messagebox.showinfo("Cantidad de cursos", f"{nombre} tiene {cursos} cursos")
        else:
            print(f"El alumno {nombre} no está registrado")
            messagebox.showinfo("No encontrado", f"El alumno {nombre} no está registrado")
    except Exception as e:
        print(f"Error al consultar cursos: {e}")
        messagebox.showerror("Error", "Ocurrió un error al consultar los cursos")

def salir_aplicacion():
    ventana.destroy()

ventana = tk.Tk()
ventana.title("Proyecto integrador")
ventana.geometry("400x300")
ventana.resizable(False, False)

btn_ver_lista = tk.Button(ventana, text="Ver lista de alumnos", command=ver_lista_alumnos, width=25)
btn_ver_lista.pack(pady=10)

label_nombre = tk.Label(ventana, text="Nombre alumno:")
label_nombre.pack(pady=5)

entry_nombre = tk.Entry(ventana, width=30)
entry_nombre.pack()

label_cursos = tk.Label(ventana, text="Cursos:")
label_cursos.pack(pady=5)

entry_cursos = tk.Entry(ventana, width=30)
entry_cursos.pack()

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

btn_agregar = tk.Button(frame_botones, text="Agregar a la lista", command=agregar_alumno, width=18)
btn_agregar.grid(row=0, column=0, padx=5)

btn_ver_cursos = tk.Button(frame_botones, text="Ver cantidad de cursos", command=ver_cantidad_cursos, width=18)
btn_ver_cursos.grid(row=0, column=1, padx=5)

btn_salir = tk.Button(ventana, text="Salir", command=salir_aplicacion, width=25)
btn_salir.pack(pady=10)

ventana.mainloop()