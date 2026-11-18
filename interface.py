import tkinter as tk
from PIL import Image, ImageTk

# Paleta de cores
COR_DESTAQUE = "#B599D4"
COR_TEXTO_BRANCO = "#FFFFFF"
COR_TEXTO_ESCURO = "#543474"
COR_FUNDO_CARD = "#F3E8FF"


def criar_interface(janela, iniciar_jogo, responder, salvar_e_ver_ranking, voltar_inicio, sair_jogo):

    # Janela principal
    janela.title("Quem sabe, sabe!")
    janela.geometry("700x600")
    janela.configure(bg=COR_DESTAQUE)

    janela.img_original = Image.open(r"assets\Backfround\PNG\2_Background.png")
    janela.imagem_fundo = ImageTk.PhotoImage(janela.img_original.resize((700, 600)))

    #Tela inicial
    canvas_inicio = tk.Canvas(janela, highlightthickness=0)
    canvas_inicio.pack(fill="both", expand=True)

    id_fundo_inicio = canvas_inicio.create_image(0, 0, image=janela.imagem_fundo, anchor="nw")

    def criar_texto_brilhante(canvas, x, y, texto, fonte, cor_principal, cor_borda, cor_brilho, tag):
        for dx, dy in [(-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, -3), (-3, 3), (3, 3)]:
            canvas.create_text(
                x + dx, y + dy,
                text=texto,
                font=fonte,
                fill=cor_brilho,
                justify="center",
                tags=tag
            )

        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
            canvas.create_text(
                x + dx, y + dy,
                text=texto,
                font=fonte,
                fill=cor_borda,
                justify="center",
                tags=tag
            )

        canvas.create_text(
            x, y,
            text=texto,
            font=fonte,
            fill=cor_principal,
            justify="center",
            tags=tag
        )

    # Título
    criar_texto_brilhante(
        canvas=canvas_inicio,
        x=300,
        y=180,
        texto="QUIZ\nQuem sabe, sabe!",
        fonte=("Comic Sans MS", 36, "bold"),
        cor_principal=COR_TEXTO_ESCURO,
        cor_borda="#FFFFFF",
        cor_brilho="#F3D9FF",
        tag="titulo_brilhante"
    )

    btn_iniciar = tk.Button(
        canvas_inicio,
        text="INICIAR",
        font=("Comic Sans MS", 16, "bold"),
        bg=COR_DESTAQUE,
        fg=COR_TEXTO_BRANCO,
        width=15,
        pady=10,
        relief="flat",
        cursor="hand2",
        activebackground=COR_TEXTO_ESCURO,
        activeforeground="white",
        command=iniciar_jogo
    )
    id_botao = canvas_inicio.create_window(300, 320, window=btn_iniciar)

    cat_inicial = Image.open(r"assets\Cat\PNG\Pointing.png").resize((250, 250), Image.Resampling.LANCZOS)
    janela.imagem_icone = ImageTk.PhotoImage(cat_inicial)
    id_icone = canvas_inicio.create_image(120, 450, image=janela.imagem_icone, anchor="center")

    #Tela do quiz
    frame_quiz = tk.Canvas(janela, highlightthickness=0)
    id_fundo_quiz = frame_quiz.create_image(0, 0, image=janela.imagem_fundo, anchor="nw")

    frame_status = tk.Frame(frame_quiz, bg=COR_DESTAQUE)
    id_status = frame_quiz.create_window(350, 25, window=frame_status, width=660)

    lbl_vidas = tk.Label(
        frame_status,
        text="Vidas: ♥ ♥ ♥",
        font=("Comic Sans MS", 14, "bold"),
        bg=COR_DESTAQUE,
        fg="#BD2556"
    )
    lbl_vidas.pack(side="left", padx=20)

    lbl_pontos = tk.Label(
        frame_status,
        text="Pontos: 0",
        font=("Comic Sans MS", 14, "bold"),
        bg=COR_DESTAQUE,
        fg=COR_TEXTO_ESCURO
    )
    lbl_pontos.pack(side="right", padx=20)

    lbl_pergunta = tk.Label(
        frame_quiz,
        text="",
        font=("Comic Sans MS", 16, "bold"),
        bg=COR_DESTAQUE,
        fg=COR_TEXTO_BRANCO,
        wraplength=450,
        width=40,
        height=5,
        relief="flat"
    )
    id_pergunta = frame_quiz.create_window(350, 140, window=lbl_pergunta)

    estilo_botao = {
        "font": ("Comic Sans MS", 12, "bold"),
        "bg": COR_DESTAQUE,
        "fg": COR_TEXTO_BRANCO,
        "width": 35,
        "pady": 10,
        "relief": "flat",
        "cursor": "hand2",
        "activebackground": COR_TEXTO_ESCURO,
        "activeforeground": "white"
    }

    botoes = []
    ids_botoes = []
    for i in range(4):
        botao = tk.Button(
            frame_quiz,
            text="",
            command=lambda indice=i: responder(indice),
            **estilo_botao
        )
        id_btn = frame_quiz.create_window(350, 280 + (i * 65), window=botao)
        botoes.append(botao)
        ids_botoes.append(id_btn)

    cat_quiz = Image.open(r"assets\Cat\PNG\Thinking.png").resize((220, 220), Image.Resampling.LANCZOS)
    janela.imagem_cat_quiz = ImageTk.PhotoImage(cat_quiz)
    id_cat_quiz = frame_quiz.create_image(600, 800, image=janela.imagem_cat_quiz, anchor="se")

    janela.img_cat_acerto_orig = Image.open(r"assets\Cat\PNG\Celebrate.png")
    janela.img_cat_erro_orig = Image.open(r"assets\Cat\PNG\Sad.png")

    lbl_cat_feedback = tk.Label(
        frame_quiz,
        bg=COR_DESTAQUE,
        bd=4,
        relief="ridge"
    )

    #Tela de fim de jogo
    frame_fim = tk.Canvas(janela, highlightthickness=0)
    id_fundo_fim = frame_fim.create_image(0, 0, image=janela.imagem_fundo, anchor="nw")

    card_fim = tk.Frame(frame_fim, bg=COR_FUNDO_CARD, bd=4, relief="ridge", padx=30, pady=20)
    id_card_fim = frame_fim.create_window(350, 300, window=card_fim)

    lbl_fim_titulo = tk.Label(
        card_fim,
        text="Fim de Jogo!",
        font=("Comic Sans MS", 20, "bold"),
        bg=COR_FUNDO_CARD,
        fg=COR_TEXTO_ESCURO
    )
    lbl_fim_titulo.pack(pady=(0, 10))

    lbl_fim_cat = tk.Label(card_fim, bg=COR_FUNDO_CARD)
    lbl_fim_cat.pack(pady=5)

    lbl_fim_resumo = tk.Label(
        card_fim,
        text="",
        font=("Comic Sans MS", 13, "bold"),
        bg=COR_FUNDO_CARD,
        fg=COR_TEXTO_ESCURO
    )
    lbl_fim_resumo.pack(pady=8)

    lbl_pedir_nome = tk.Label(
        card_fim,
        text="Digite seu nome para entrar no ranking:",
        font=("Comic Sans MS", 11),
        bg=COR_FUNDO_CARD,
        fg=COR_TEXTO_ESCURO
    )
    lbl_pedir_nome.pack(pady=(5, 4))

    entry_nome = tk.Entry(
        card_fim,
        font=("Comic Sans MS", 13),
        width=24,
        justify="center",
        bd=2,
        relief="solid"
    )
    entry_nome.pack(pady=5)

    btn_salvar_nome = tk.Button(
        card_fim,
        text="Salvar",
        font=("Comic Sans MS", 13, "bold"),
        bg=COR_DESTAQUE,
        fg=COR_TEXTO_BRANCO,
        width=18,
        pady=8,
        relief="flat",
        cursor="hand2",
        activebackground=COR_TEXTO_ESCURO,
        activeforeground="white",
        command=salvar_e_ver_ranking
    )
    btn_salvar_nome.pack(pady=(10, 5))

    #Tela de ranking
    frame_ranking = tk.Canvas(janela, highlightthickness=0)
    id_fundo_ranking = frame_ranking.create_image(0, 0, image=janela.imagem_fundo, anchor="nw")

    card_ranking = tk.Frame(frame_ranking, bg=COR_FUNDO_CARD, bd=4, relief="ridge", padx=30, pady=20)
    id_card_ranking = frame_ranking.create_window(350, 300, window=card_ranking)

    lbl_ranking_titulo = tk.Label(
        card_ranking,
        text="🏆 RANKING GERAL",
        font=("Comic Sans MS", 22, "bold"),
        bg=COR_FUNDO_CARD,
        fg=COR_TEXTO_ESCURO
    )
    lbl_ranking_titulo.pack(pady=(0, 12))

    lbl_ranking_lista = tk.Label(
        card_ranking,
        text="",
        font=("Comic Sans MS", 12),
        bg=COR_FUNDO_CARD,
        fg=COR_TEXTO_ESCURO,
        justify="left"
    )
    lbl_ranking_lista.pack(pady=10)

    frame_botoes_ranking = tk.Frame(card_ranking, bg=COR_FUNDO_CARD)
    frame_botoes_ranking.pack(pady=(15, 5))

    btn_voltar_inicio = tk.Button(
        frame_botoes_ranking,
        text="Tela Inicial",
        font=("Comic Sans MS", 12, "bold"),
        bg=COR_DESTAQUE,
        fg=COR_TEXTO_BRANCO,
        width=15,
        pady=8,
        relief="flat",
        cursor="hand2",
        activebackground=COR_TEXTO_ESCURO,
        activeforeground="white",
        command=voltar_inicio
    )
    btn_voltar_inicio.pack(side="left", padx=8)

    btn_sair = tk.Button(
        frame_botoes_ranking,
        text="Sair",
        font=("Comic Sans MS", 12, "bold"),
        bg="#BD2556",
        fg=COR_TEXTO_BRANCO,
        width=12,
        pady=8,
        relief="flat",
        cursor="hand2",
        activebackground="#8A1A3E",
        activeforeground="white",
        command=sair_jogo
    )
    btn_sair.pack(side="left", padx=8)

    tamanho_atual = [0, 0]

    def redimensionar_tela(event):
        if event.widget == janela and (event.width != tamanho_atual[0] or event.height != tamanho_atual[1]):
            tamanho_atual[0] = event.width
            tamanho_atual[1] = event.height

            img_redimensionada = janela.img_original.resize((event.width, event.height), Image.Resampling.LANCZOS)
            janela.imagem_fundo = ImageTk.PhotoImage(img_redimensionada)

            canvas_inicio.itemconfig(id_fundo_inicio, image=janela.imagem_fundo)
            frame_quiz.itemconfig(id_fundo_quiz, image=janela.imagem_fundo)
            frame_fim.itemconfig(id_fundo_fim, image=janela.imagem_fundo)
            frame_ranking.itemconfig(id_fundo_ranking, image=janela.imagem_fundo)

            centro_x = event.width // 2

            # Tela inicial (original)
            novo_y = int(event.height * 0.32)
            coords_atuais = canvas_inicio.coords("titulo_brilhante")
            if coords_atuais:
                dx = centro_x - coords_atuais[0]
                dy = novo_y - coords_atuais[1]
                canvas_inicio.move("titulo_brilhante", dx, dy)

            canvas_inicio.coords(id_botao, centro_x, int(event.height * 0.58))
            canvas_inicio.coords(id_icone, int(event.width * 0.25), int(event.height * 0.65))

            # Tela do quiz
            frame_quiz.coords(id_status, centro_x, 25)
            frame_quiz.itemconfig(id_status, width=event.width - 40)
            frame_quiz.coords(id_pergunta, centro_x, int(event.height * 0.23))

            for i, id_btn in enumerate(ids_botoes):
                frame_quiz.coords(id_btn, centro_x, int(event.height * 0.46) + (i * 65))

            frame_quiz.coords(id_cat_quiz, event.width, event.height)

            # Tela de fim de jogo e tela de ranking
            frame_fim.coords(id_card_fim, centro_x, event.height // 2)
            frame_ranking.coords(id_card_ranking, centro_x, event.height // 2)

    janela.bind("<Configure>", redimensionar_tela)

    return {
        "frame_inicio": canvas_inicio,
        "frame_quiz": frame_quiz,
        "frame_fim": frame_fim,
        "frame_ranking": frame_ranking,
        "pergunta": lbl_pergunta,
        "vidas": lbl_vidas,
        "pontos": lbl_pontos,
        "botoes": botoes,
        "lbl_cat_feedback": lbl_cat_feedback,
        "lbl_fim_titulo": lbl_fim_titulo,
        "lbl_fim_cat": lbl_fim_cat,
        "lbl_fim_resumo": lbl_fim_resumo,
        "entry_nome": entry_nome,
        "lbl_ranking_lista": lbl_ranking_lista
    }