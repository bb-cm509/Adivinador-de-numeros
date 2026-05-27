import random
import tkinter as tk
from tkinter import messagebox


class JuegoAdivinaNumero:
    def __init__(self):
        self.numero_secreto = random.randint(1, 100)
        self.intentos = 0
        self.max_intentos = 7

        # Crear ventana
        self.ventana = tk.Tk()
        self.ventana.title("Adivina el Número")
        self.ventana.geometry("350x250")

        # Texto
        self.titulo = tk.Label(
            self.ventana,
            text="Adivina el número entre 1 y 100",
            font=("Arial", 12)
        )
        self.titulo.pack(pady=10)

        # Caja de texto
        self.entrada = tk.Entry(self.ventana, font=("Arial", 14))
        self.entrada.pack(pady=10)

        # Botón
        self.boton = tk.Button(
            self.ventana,
            text="Comprobar",
            command=self.verificar_numero
        )
        self.boton.pack(pady=10)

        # Resultado
        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.pack(pady=10)

        self.ventana.mainloop()

    def verificar_numero(self):
        numero = int(self.entrada.get())
        self.intentos += 1

        if numero == self.numero_secreto:
            messagebox.showinfo("Ganaste", "¡Adivinaste el número!")
            self.ventana.destroy()

        elif self.intentos >= self.max_intentos:
            messagebox.showerror(
                "Perdiste",
                f"Se acabaron los intentos.\nEl número era {self.numero_secreto}"
            )
            self.ventana.destroy()

        elif numero < self.numero_secreto:
            self.resultado.config(
                text=f"El número es mayor.\nIntentos: {self.intentos}/7"
            )

        else:
            self.resultado.config(
                text=f"El número es menor.\nIntentos: {self.intentos}/7"
            )


# Ejecutar juego
JuegoAdivinaNumero()