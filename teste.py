import tkinter as tk
from tkinter import messagebox

# Lista de perguntas, opções e a resposta correta
perguntas = [
    {
        "pergunta": "Qual é a capital do Brasil?",
        "opcoes": ["São Paulo", "Rio de Janeiro", "Brasília", "Salvador"],
        "resposta": "Brasília",
    },
    {
        "pergunta": "Quanto é 2 + 2?",
        "opcoes": ["3", "4", "5", "22"],
        "resposta": "4",
    },
    {
        "pergunta": "Qual linguagem de programação usamos aqui?",
        "opcoes": ["Java", "Python", "C++", "Ruby"],
        "resposta": "Python",
    },
]


class QuizApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Quiz Game")
    self.root.geometry("400x300")
    self.root.configure(bg = "#085416")

    self.indice_atual = 0
    self.pontuacao = 0

    # Rótulo da Pergunta
    self.label_pergunta = tk.Label(
        root, text="", font=("Arial", 14), wraplength=350, justify="center"
    )
    self.label_pergunta.pack(pady=20)

    # Botões de Opções
    self.botoes_opcoes = []
    for i in range(4):
      btn = tk.Button(
          root,
          text="",
          font=("Arial", 12),
          width=25,
          command=lambda i=i: self.verificar_resposta(i),
      )
      btn.pack(pady=5)
      self.botoes_opcoes.append(btn)

    self.carregar_pergunta()


    #def girar(self):
      #if self.animado:
        #self.angulo = (self.angulo + 10) % 360
        #img_rotacionada = self.imagem_original.rotate(-self.angulo)


  def carregar_pergunta(self):
    if self.indice_atual < len(perguntas):
      dados = perguntas[self.indice_atual]
      self.label_pergunta.config(text=dados["pergunta"], bg =  "#085416", font  = ("impact", 20), fg = "white")
      for i, opcao in enumerate(dados["opcoes"]):
        self.botoes_opcoes[i].config(text=opcao)
    else:
      messagebox.showinfo(
          "Fim de Jogo",
          f"Você terminou o quiz!\nSua pontuação: {self.pontuacao} de"
          f" {len(perguntas)}",
      )
      self.root.quit()

  def verificar_resposta(self, escolha_idx):
    dados = perguntas[self.indice_atual]
    resposta_selecionada = dados["opcoes"][escolha_idx]

    if resposta_selecionada == dados["resposta"]:
      self.pontuacao += 1

    self.indice_atual += 1
    self.carregar_pergunta()


if __name__ == "__main__":
  root = tk.Tk()
  app = QuizApp(root)
  root.mainloop()