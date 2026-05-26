import tkinter as tk
from tkinter import Entry, Button, Label
import random

def arrojar_dado():
    caja.delete(0, tk.END)
    numero = random.randint(1, 6)
    caja.insert(0, numero)

ventana = tk.Tk()
ventana.title("Dado 2.0")
ventana.geometry("300x200")
ventana.resizable(False, False)

boton = Button(ventana, text="Arrojar el dado", command=arrojar_dado, width=20, height=2)
boton.pack(pady=30)

label = Label(ventana, text="Valor:", font=("Arial", 12))
label.pack(pady=5)

caja = Entry(ventana, width=25, font=("Arial", 12), justify="center")
caja.pack(pady=5)

ventana.mainloop()