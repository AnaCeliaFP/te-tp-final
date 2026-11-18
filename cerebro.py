<<<<<<< HEAD
=======

>>>>>>> 771fcfc4459b0de788ca9519955ea56c57b3ff15
import pandas as pd
import random
from pathlib import Path


class Cerebro:

    def __init__(self):
        self.vidas = 3
        self.pontos = 0
        self.acertos = 0
        self.erros = 0

        # carrega perguntas do csv
        caminho = Path(__file__).parent / "perguntas.csv"
        dados = pd.read_csv(caminho, sep=";").fillna("")

        # transforma DataFrame em lista de dicionários
        self.perguntas = dados.to_dict("records")

        # embaralha as perguntas
        random.shuffle(self.perguntas)

    # verifica a resposta do jogador
    def verificar_resposta(self, escolha, resposta_certa):

        if escolha == resposta_certa:
            self.pontos += 1
            self.acertos += 1
            return True

        else:
            self.erros += 1
            self.vidas -= 1
            return False

    # salva resultado do jogador
    def salvar_resultado(self, nome):

        resultado = pd.DataFrame([{
            "nome": nome,
            "pontos": self.pontos,
            "acertos": self.acertos,
            "erros": self.erros
        }])

        caminho = Path(__file__).parent / "ranking.csv"

        if caminho.exists():
            ranking = pd.read_csv(caminho)
            ranking = pd.concat(
                [ranking, resultado], ignore_index=True
            )
        else:
            ranking = resultado

        # organiza ranking pela maior pontuação
        ranking = ranking.sort_values(
            by="pontos", ascending=False
        )

        ranking.to_csv(caminho, index=False)

    # consulta ranking dos jogadores
    def consultar_ranking(self):

        caminho = Path(__file__).parent / "ranking.csv"

        if caminho.exists():
            ranking = pd.read_csv(caminho)
            ranking = ranking.sort_values(
                by="pontos", ascending=False
            )

            return ranking.head(10)

        else:
            return pd.DataFrame(
                columns=["nome", "pontos", "acertos", "erros"]
<<<<<<< HEAD
            )
=======
            )
>>>>>>> 771fcfc4459b0de788ca9519955ea56c57b3ff15
