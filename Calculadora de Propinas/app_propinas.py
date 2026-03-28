import tkinter as tk
from tkinter import messagebox

def calcular_propina():
    try:
        cuenta = float(entry_cuenta.get())
        porcentaje = float(entry_propina.get())
        personas = int(entry_personas.get())

        propina = cuenta * (porcentaje / 100)
        total = cuenta + propina
        por_persona = total / personas

        resultado.set(f"Cada persona paga: ${por_persona}")

    except:
        messagebox.showerror("Error", "Por favor ingresa valores válidos")

# Ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de Propinas")
ventana.geometry("350x300")
ventana.config(bg="#1e1e2f")

# Título
titulo = tk.Label(ventana, text="Calculadora de Propinas", fg="white", bg="#1e1e2f", font=("Arial", 14, "bold"))
tk.Label(ventana, text="by DevLoop Technologies", fg="gray", bg="#1e1e2f", font=("Arial", 8)).pack()
titulo.pack(pady=10)

# Inputs
tk.Label(ventana, text="Total cuenta", fg="white", bg="#1e1e2f").pack()
entry_cuenta = tk.Entry(ventana)
entry_cuenta.pack()

tk.Label(ventana, text="% Propina", fg="white", bg="#1e1e2f").pack()
entry_propina = tk.Entry(ventana)
entry_propina.pack()

tk.Label(ventana, text="Personas", fg="white", bg="#1e1e2f").pack()
entry_personas = tk.Entry(ventana)
entry_personas.pack()

# Botón
btn_calcular = tk.Button(ventana, text="Calcular", command=calcular_propina, bg="#4CAF50", fg="white")
btn_calcular.pack(pady=10)

# Resultado
resultado = tk.StringVar()
label_resultado = tk.Label(ventana, textvariable=resultado, fg="yellow", bg="#1e1e2f", font=("Arial", 12))
label_resultado.pack()

# Ejecutar app
ventana.mainloop()