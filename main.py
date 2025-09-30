# main.py
import tkinter as tk
from tkinter import ttk, messagebox
from shunting import infija_a_postfija, infija_a_prefija
from convert_postfija import postfija_a_infija
from convert_prefija import prefija_a_infija

def convertir():
    exp = entrada.get()
    tipo = seleccion.get()

    try:
        if tipo == "Infija → Postfija":
            resultado = infija_a_postfija(exp)
        elif tipo == "Infija → Prefija":
            resultado = infija_a_prefija(exp)
        elif tipo == "Postfija → Infija":
            resultado = postfija_a_infija(exp)
        elif tipo == "Prefija → Infija":
            resultado = prefija_a_infija(exp)
        else:
            resultado = "Conversión no válida"

        salida.set(resultado)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ======================
# Interfaz gráfica (GUI)
# ======================
root = tk.Tk()
root.title("Conversor de Notación Aritmética")
root.geometry("550x400")
root.configure(bg="#f4f6f9")

# Estilos de ttk
style = ttk.Style()
style.configure("TButton", font=("Arial", 12), padding=6)
style.configure("TLabel", font=("Arial", 12), background="#f4f6f9")
style.configure("TEntry", padding=5)

# Título
titulo = tk.Label(
    root,
    text="Conversor de Expresiones Aritméticas",
    font=("Arial", 18, "bold"),
    bg="#f4f6f9",
    fg="#2c3e50"
)
titulo.pack(pady=20)

# Campo de entrada
entrada = ttk.Entry(root, width=50, font=("Consolas", 12))
entrada.pack(pady=10)
entrada.insert(0, "Escribe aquí tu expresión...")

# Menú de selección
opciones = ["Infija → Postfija", "Infija → Prefija", "Postfija → Infija", "Prefija → Infija"]
seleccion = tk.StringVar(value=opciones[0])

menu = ttk.Combobox(root, textvariable=seleccion, values=opciones, state="readonly", font=("Arial", 12))
menu.pack(pady=10)

# Botón convertir
btn = ttk.Button(root, text="Convertir", command=convertir)
btn.pack(pady=15)

# Resultado
salida = tk.StringVar()
frame_resultado = tk.Frame(root, bg="white", bd=2, relief="groove")
frame_resultado.pack(pady=15, fill="both", expand=True, padx=30)

label_resultado = tk.Label(
    frame_resultado,
    textvariable=salida,
    font=("Consolas", 14),
    bg="white",
    fg="#2980b9",
    wraplength=500,
    justify="center"
)
label_resultado.pack(padx=10, pady=10)

root.mainloop()
