import tkinter as tk
from integracao import Jogo

def main():
    janela = tk.Tk()
    jogo = Jogo(janela)
    janela.mainloop()

if __name__ == "__main__":
    main()