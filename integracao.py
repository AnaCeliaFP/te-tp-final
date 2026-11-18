import tkinter as tk
from PIL import Image, ImageTk

from interface import criar_interface
from cerebro import Cerebro


class Jogo:
    def __init__(self, janela):
        self.janela = janela
        self.cerebro = Cerebro()
        self.indice_atual = 0

        self.telas = criar_interface(
            janela,
            self.iniciar,
            self.responder,
            self.salvar_e_ver_ranking,
            self.voltar_inicio,
            self.sair_jogo
        )

    def esconder_todas_telas(self):
        self.telas["frame_inicio"].pack_forget()
        self.telas["frame_quiz"].pack_forget()
        self.telas["frame_fim"].pack_forget()
        self.telas["frame_ranking"].pack_forget()

    def iniciar(self):
        self.cerebro = Cerebro()
        self.indice_atual = 0

        self.esconder_todas_telas()
        self.telas["frame_quiz"].pack(fill="both", expand=True)
        self.carregar_pergunta()

    def voltar_inicio(self):
        self.esconder_todas_telas()
        self.telas["frame_inicio"].pack(fill="both", expand=True)

    def sair_jogo(self):
        self.janela.destroy()

    def carregar_pergunta(self):
        self.telas["lbl_cat_feedback"].place_forget()

        if self.cerebro.vidas <= 0:
            self.finalizar("Você perdeu todas as vidas!", venceu=False)
            return

        if self.indice_atual >= len(self.cerebro.perguntas):
            self.finalizar("Parabéns! Você terminou o jogo!", venceu=True)
            return

        dados = self.cerebro.perguntas[self.indice_atual]
        self.telas["pergunta"].config(text=dados["pergunta"])

        self.atualizar_status()
        opcoes = [
            dados["opcao1"],
            dados["opcao2"],
            dados["opcao3"],
            dados["opcao4"]
        ]

        for i, opcao in enumerate(opcoes):
            self.telas["botoes"][i].config(
                text=f"{chr(65+i)}) {opcao}",
                state="normal",
                bg="#B599D4"
            )

    def responder(self, escolha_idx):
        for btn in self.telas["botoes"]:
            btn.config(state="disabled")

        dados = self.cerebro.perguntas[self.indice_atual]
        opcoes = [
            dados["opcao1"],
            dados["opcao2"],
            dados["opcao3"],
            dados["opcao4"]
        ]

        resposta_selecionada = opcoes[escolha_idx]
        acertou = self.cerebro.verificar_resposta(
            resposta_selecionada,
            dados["resposta"]
        )

        if acertou:
            self.telas["botoes"][escolha_idx].config(bg="#77DD77")
            img_base = self.janela.img_cat_acerto_orig
        else:
            self.telas["botoes"][escolha_idx].config(bg="#FF6961")
            img_base = self.janela.img_cat_erro_orig

        self.atualizar_status()
        self.mostrar_feedback_animado(img_base)

    def mostrar_feedback_animado(self, img_original):
        lbl = self.telas["lbl_cat_feedback"]
        lbl.lift()

        tamanhos = [60, 120, 180, 240, 270, 250]

        def animar_passo(passo=0):
            if passo < len(tamanhos):
                tam = tamanhos[passo]
                img_redim = img_original.resize((tam, tam), Image.Resampling.LANCZOS)
                self.janela.img_feedback_atual = ImageTk.PhotoImage(img_redim)

                lbl.config(image=self.janela.img_feedback_atual)
                lbl.place(relx=0.5, rely=0.52, anchor="center")

                self.janela.after(30, lambda: animar_passo(passo + 1))
            else:
                self.janela.after(1000, self.avancar_pergunta)

        animar_passo()

    def avancar_pergunta(self):
        self.indice_atual += 1
        self.carregar_pergunta()

    def atualizar_status(self):
        vidas = "♥ " * self.cerebro.vidas
        pontos = self.cerebro.pontos

        self.telas["vidas"].config(text=f"Vidas: {vidas}")
        self.telas["pontos"].config(text=f"Pontos: {pontos}")

    def finalizar(self, mensagem, venceu):
        self.esconder_todas_telas()
        self.telas["frame_fim"].pack(fill="both", expand=True)

        img_base = self.janela.img_cat_acerto_orig if venceu else self.janela.img_cat_erro_orig
        img_fim = img_base.resize((170, 170), Image.Resampling.LANCZOS)
        self.janela.img_cat_fim = ImageTk.PhotoImage(img_fim)

        self.telas["lbl_fim_cat"].config(image=self.janela.img_cat_fim)
        self.telas["lbl_fim_titulo"].config(text=mensagem)
        self.telas["lbl_fim_resumo"].config(
            text=f"Pontuação: {self.cerebro.pontos}  |  Acertos: {self.cerebro.acertos}  |  Erros: {self.cerebro.erros}"
        )

        self.telas["entry_nome"].delete(0, tk.END)
        self.telas["entry_nome"].focus()

    def salvar_e_ver_ranking(self):
        nome = self.telas["entry_nome"].get().strip()
        if nome:
            self.cerebro.salvar_resultado(nome)

        self.atualizar_ranking()

        self.esconder_todas_telas()
        self.telas["frame_ranking"].pack(fill="both", expand=True)

    def atualizar_ranking(self):
        df = self.cerebro.consultar_ranking()

        if df.empty:
            texto = "Nenhuma partida registrada ainda."
        else:
            linhas = []
            for pos, (_, row) in enumerate(df.iterrows(), start=1):
                linhas.append(
                    f"{pos}º  {row['nome']} — {int(row['pontos'])} pts "
                    f"(Acertos: {int(row['acertos'])} | Erros: {int(row['erros'])})"
                )
            texto = "\n".join(linhas)

        self.telas["lbl_ranking_lista"].config(text=texto)