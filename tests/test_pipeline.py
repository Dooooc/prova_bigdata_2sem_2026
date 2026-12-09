
import unittest
import pandas as pd

from src.silver.tratamento import tratar_dados
from src.gold.metricas import gerar_metricas


class TestPipeline(unittest.TestCase):

    def setUp(self):
        self.eventos = pd.DataFrame([
            {
                "event_id": "e1",
                "user_id": 1,
                "product_id": 10,
                "event_type": "purchase",
                "price": 100.0,
                "ts": "2026-12-05"
            },
            {
                "event_id": "e2",
                "user_id": 2,
                "product_id": 10,
                "event_type": "view",
                "price": 100.0,
                "ts": "2026-12-05"
            }
        ])

        self.produtos = pd.DataFrame([
            {
                "product_id": 10,
                "category": "eletronicos",
                "brand": "acme",
                "price": 100.0,
                "title": "Produto teste"
            }
        ])

        self.avaliacoes = pd.DataFrame([
            {
                "review_id": "r1",
                "product_id": 10,
                "rating": 5,
                "text": "Muito bom"
            }
        ])

    def test_silver_preserva_dados_validos(self):
        eventos, produtos, avaliacoes = tratar_dados(
            self.eventos,
            self.produtos,
            self.avaliacoes
        )

        self.assertEqual(len(eventos), 2)
        self.assertEqual(len(produtos), 1)
        self.assertEqual(len(avaliacoes), 1)

    def test_silver_remove_evento_duplicado(self):
        eventos_duplicados = pd.concat(
            [self.eventos, self.eventos.iloc[[0]]],
            ignore_index=True
        )

        eventos, produtos, avaliacoes = tratar_dados(
            eventos_duplicados,
            self.produtos,
            self.avaliacoes
        )

        self.assertEqual(len(eventos), 2)

    def test_silver_remove_preco_negativo(self):
        produto_invalido = self.produtos.copy()
        produto_invalido.loc[0, "price"] = -10

        eventos, produtos, avaliacoes = tratar_dados(
            self.eventos,
            produto_invalido,
            self.avaliacoes
        )

        self.assertEqual(len(produtos), 0)
        self.assertEqual(len(eventos), 0)

    def test_silver_remove_avaliacao_nota_invalida(self):
        avaliacao_invalida = self.avaliacoes.copy()
        avaliacao_invalida.loc[0, "rating"] = 8

        eventos, produtos, avaliacoes = tratar_dados(
            self.eventos,
            self.produtos,
            avaliacao_invalida
        )

        self.assertEqual(len(avaliacoes), 0)

    def test_gold_calcula_faturamento(self):
        quantidade, faturamento, ranking = gerar_metricas(
            self.eventos,
            self.produtos
        )

        self.assertEqual(quantidade, 1)
        self.assertAlmostEqual(faturamento, 100.0)
        self.assertEqual(len(ranking), 1)


if __name__ == "__main__":
    unittest.main()
