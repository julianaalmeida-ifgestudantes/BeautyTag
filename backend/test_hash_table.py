# Testes unitários da tabela hash

import unittest

from hash_table import HashTable


class TestHashTable(unittest.TestCase):

    def setUp(self):
        self.tabela = HashTable()

    # Teste 1 - Inserção
    def test_insercao(self):
        self.tabela.inserir("gloss", 1)

        self.assertEqual(
            self.tabela.buscar("gloss"), [1]
        )

    # Teste 2 - Vários produtos na mesma tag
    def test_multiplos_produtos(self):
        self.tabela.inserir("maquiagem", 1)
        self.tabela.inserir("maquiagem", 2)

        self.assertCountEqual(
            self.tabela.buscar("maquiagem"),
            [1, 2]
        )

    # Teste 3 - Prevenção de duplicidades
    def test_duplicidade(self):
        self.tabela.inserir("gloss", 1)
        self.tabela.inserir("gloss", 1)

        self.assertEqual(
            self.tabela.buscar("gloss"), [1]
        )

    # Teste 4 - Colisão entre tags diferentes
    def test_colisao(self):
        tabela = HashTable(tamanho=1)

        tabela.inserir("gloss", 1)
        tabela.inserir("perfume", 2)
        tabela.inserir("hidratante", 3)

        self.assertEqual(tabela.buscar("gloss"), [1])
        self.assertEqual(tabela.buscar("perfume"), [2])
        self.assertEqual(tabela.buscar("hidratante"), [3])

    # Teste 5 - Busca por tag inexistente
    def test_tag_inexistente(self):
        self.assertEqual(
            self.tabela.buscar("inexistente"), []
        )

    # Teste 6 - Normalização das tags
    def test_normalizacao(self):
        self.tabela.inserir("  GLOSS  ", 1)

        self.assertEqual(
            self.tabela.buscar("Gloss"), [1]
        )

    # Teste 7 - Remoção de produto
    def test_remocao_produto(self):
        self.tabela.inserir("gloss", 1)
        self.tabela.inserir("gloss", 2)

        self.tabela.remover("gloss", 1)

        self.assertEqual(
            self.tabela.buscar("gloss"), [2]
        )

    # Teste 8 - Remoção de tag vazia
    def test_remocao_tag(self):
        self.tabela.inserir("gloss", 1)
        self.tabela.remover("gloss", 1)

        self.assertEqual(self.tabela.buscar("gloss"), [])
        self.assertEqual(self.tabela.listar_tags(), [])

    # Teste 9 - Remoção em cadeia de colisões
    def test_remocao_colisao(self):
        tabela = HashTable(tamanho=1)

        tabela.inserir("gloss", 1)
        tabela.inserir("perfume", 2)
        tabela.inserir("hidratante", 3)

        tabela.remover("perfume", 2)

        self.assertEqual(tabela.buscar("perfume"), [])
        self.assertEqual(tabela.buscar("gloss"), [1])
        self.assertEqual(tabela.buscar("hidratante"), [3])

    # Teste 10 - Ordenação das tags
    def test_ordenacao(self):
        self.tabela.inserir("perfume", 1)
        self.tabela.inserir("gloss", 2)
        self.tabela.inserir("batom", 3)

        self.assertEqual(
            self.tabela.listar_tags(),
            ["batom", "gloss", "perfume"]
        )

    # Teste 11 - Tag vazia
    def test_tag_vazia(self):
        self.tabela.inserir("   ", 1)

        self.assertEqual(self.tabela.listar_tags(), [])

    # Teste 12 - Tamanho inválido
    def test_tamanho_invalido(self):
        with self.assertRaises(ValueError):
            HashTable(tamanho=0)

    # Teste 13 - Remoção inexistente
    def test_remocao_inexistente(self):
        self.tabela.inserir("gloss", 1)

        self.tabela.remover("gloss", 99)
        self.tabela.remover("perfume", 1)

        self.assertEqual(
            self.tabela.buscar("gloss"), [1]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
