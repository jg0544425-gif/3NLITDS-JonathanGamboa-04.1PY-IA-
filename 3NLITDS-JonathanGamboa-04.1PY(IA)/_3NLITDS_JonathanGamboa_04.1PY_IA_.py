# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

# --- Funciones ---
def limpiar_campos():
    for e in (tbNombre, tbApellidos, tbEdad, tbEstatura, tbTelefono):
        e.delete(0, tk.END)
    var_genero.set(0)
    tbNombre.focus_set()

def guardar_valores():
    # Obtener valores
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad_txt = tbEdad.get().strip()
    estatura_txt = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()
    gen_val = var_genero.get()
    genero = "Hombre" if gen_val == 1 else ("Mujer" if gen_val == 2 else "")

    # Validaciones basicas
    if not all([nombres, apellidos, edad_txt, estatura_txt, telefono, genero]):
        messagebox.showwarning("Atencion", "Complete todos los campos.")
        return

    # Edad entera valida
    try:
        edad = int(edad_txt)
        if not (0 < edad < 120):
            raise ValueError
    except Exception:
        messagebox.showwarning("Atencion", "La edad debe ser un numero entero valido.")
        tbEdad.focus_set()
        return

    # Estatura decimal valida (ej. 1.70)
    try:
        estatura = float(estatura_txt.replace(",", "."))
        if not (0.5 <= estatura <= 2.5):
            raise ValueError
    except Exception:
        messagebox.showwarning("Atencion", "La estatura debe ser un numero (ej. 1.70).")
        tbEstatura.focus_set()
        return

    # Telefono solo numeros y minimo 7 digitos
    if not telefono.isdigit() or len(telefono) < 7:
        messagebox.showwarning("Atencion", "El telefono debe contener solo numeros (min 7).")
        tbTelefono.focus_set()
        return

    # Cadena a guardar
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    # Guardado con manejo de errores
    try:
        with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
            archivo.write(datos + "\n\n")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")
        return

    messagebox.showinfo("Informacion", "Datos guardados con exito.\n\n" + datos)
    limpiar_campos()

# --- Ventana ---
ventana = tk.Tk()
ventana.title("Formulario")
ventana.geometry("460x420")
ventana.resizable(False, False)
ventana.configure(bg="#f0f4f7")

# Variable para RadioButton (ligada al master)
var_genero = tk.IntVar(master=ventana, value=0)

# Unico uso de pack en root: contenedor principal
container = tk.Frame(ventana, bg="#f0f4f7")
container.pack(fill="both", expand=True, padx=16, pady=16)

# "Card" blanca para el formulario; dentro usamos grid
card = tk.Frame(container, bg="white", bd=0, highlightthickness=1, highlightbackground="#d6d9dd")
card.pack(fill="both", expand=True, padx=4, pady=4)

title = tk.Label(card, text="Formulario de registro", bg="white", font=("Arial", 14, "bold"))
title.grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(16, 8))

label_opts = {"bg": "white", "font": ("Arial", 10, "bold")}
entry_opts = {"width": 28, "font": ("Arial", 10)}

tk.Label(card, text="Nombre:", **label_opts).grid(row=1, column=0, sticky="e", padx=(16, 8), pady=6)
tbNombre = tk.Entry(card, **entry_opts)
tbNombre.grid(row=1, column=1, sticky="w", padx=(0, 16), pady=6)

tk.Label(card, text="Apellidos:", **label_opts).grid(row=2, column=0, sticky="e", padx=(16, 8), pady=6)
tbApellidos = tk.Entry(card, **entry_opts)
tbApellidos.grid(row=2, column=1, sticky="w", padx=(0, 16), pady=6)

tk.Label(card, text="Telefono:", **label_opts).grid(row=3, column=0, sticky="e", padx=(16, 8), pady=6)
tbTelefono = tk.Entry(card, **entry_opts)
tbTelefono.grid(row=3, column=1, sticky="w", padx=(0, 16), pady=6)

tk.Label(card, text="Edad:", **label_opts).grid(row=4, column=0, sticky="e", padx=(16, 8), pady=6)
tbEdad = tk.Entry(card, **entry_opts)
tbEdad.grid(row=4, column=1, sticky="w", padx=(0, 16), pady=6)

tk.Label(card, text="Estatura (m):", **label_opts).grid(row=5, column=0, sticky="e", padx=(16, 8), pady=6)
tbEstatura = tk.Entry(card, **entry_opts)
tbEstatura.grid(row=5, column=1, sticky="w", padx=(0, 16), pady=6)

tk.Label(card, text="Genero:", **label_opts).grid(row=6, column=0, sticky="e", padx=(16, 8), pady=(6, 2))
rb_frame = tk.Frame(card, bg="white")
rb_frame.grid(row=6, column=1, sticky="w", padx=(0, 16), pady=(6, 2))
rbHombre = tk.Radiobutton(rb_frame, text="Hombre", variable=var_genero, value=1, bg="white", font=("Arial", 10))
rbHombre.pack(side="left", padx=(0, 10))
rbMujer = tk.Radiobutton(rb_frame, text="Mujer", variable=var_genero, value=2, bg="white", font=("Arial", 10))
rbMujer.pack(side="left")

# Botones
btns = tk.Frame(card, bg="white")
btns.grid(row=7, column=0, columnspan=2, pady=14)

btnGuardar = tk.Button(btns, text="Guardar", command=guardar_valores, width=12)
btnGuardar.pack(side="left", padx=8)
btnBorrar = tk.Button(btns, text="Borrar", command=limpiar_campos, width=12)
btnBorrar.pack(side="left", padx=8)
btnSalir = tk.Button(btns, text="Salir", command=ventana.destroy, width=12)
btnSalir.pack(side="left", padx=8)

# Atajos de teclado
ventana.bind("<Return>", lambda e: guardar_valores())
ventana.bind("<Escape>", lambda e: limpiar_campos())

# Inicio
tbNombre.focus_set()
ventana.mainloop()
