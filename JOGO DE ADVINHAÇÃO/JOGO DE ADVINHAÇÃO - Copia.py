import tkinter as tk
from tkinter import messagebox
import random

class JogoAdivinhacao:
    def __init__(self, master):
        self.master = master
        self.master.title("Jogo de Adivinhação")
        self.numero_secreto = random.randint(1, 100)
        self.tentativas = 0

        self.label_instrucao = tk.Label(master, text="Tente adivinhar o número entre 1 e 100")
        self.label_instrucao.pack(pady=10)

        self.entrada = tk.Entry(master)
        self.entrada.pack(pady=5)

        self.botao_chutar = tk.Button(master, text="Chutar", command=self.checar_chute)
        self.botao_chutar.pack(pady=5)

        self.label_resultado = tk.Label(master, text="")
        self.label_resultado.pack(pady=10)

    def checar_chute(self):
        chute = self.entrada.get()
        try:
            chute = int(chute)
            if chute < 1 or chute > 100:
                messagebox.showwarning("Aviso", "Digite um número entre 1 e 100.")
                return

            self.tentativas += 1

            if chute < self.numero_secreto:
                self.label_resultado.config(text="Tente um número maior!")
            elif chute > self.numero_secreto:
                self.label_resultado.config(text="Tente um número menor!")
            else:
                messagebox.showinfo("Parabéns!", f"Você acertou em {self.tentativas} tentativas!")
                self.reiniciar_jogo()
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido.")

    def reiniciar_jogo(self):
        self.numero_secreto = random.randint(1, 100)
        self.tentativas = 0
        self.label_resultado.config(text="")
        self.entrada.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    jogo = JogoAdivinhacao(root)
    root.mainloop()
