# Tabela Hash com Encadeamento Separado
# Implementação manual da estrutura de dados


class NoProduto:
    def __init__(self, produto_id):
        self.produto_id = produto_id
        self.proximo = None


class NoTag:
    def __init__(self, tag):
        self.tag = tag
        self.produtos = None
        self.proximo = None


class HashTable:

    def __init__(self, tamanho=101):

        if tamanho <= 0:
            raise ValueError("Tamanho inválido.")

        self.tamanho = tamanho

        # Vetor de posições da tabela hash
        self.tabela = [None] * tamanho

    # ========================================
    # FUNÇÃO HASH
    # ========================================

    def _hash(self, chave):

        valor = 0

        for caractere in chave:

            valor = (
                valor * 31 + ord(caractere)
            ) % self.tamanho

        return valor

    # ========================================
    # INSERÇÃO
    # ========================================

    def inserir(self, tag, produto_id):

        tag = tag.strip().lower()

        if not tag:
            return

        indice = self._hash(tag)

        atual = self.tabela[indice]

        # Procurar a tag na cadeia de colisões
        while atual is not None:

            if atual.tag == tag:
                break

            atual = atual.proximo

        # Criar um novo nó caso a tag não exista
        if atual is None:

            atual = NoTag(tag)

            atual.proximo = self.tabela[indice]

            self.tabela[indice] = atual

        # Verificar se o produto já está associado
        produto = atual.produtos

        while produto is not None:

            if produto.produto_id == produto_id:
                return

            produto = produto.proximo

        # Inserir o produto manualmente
        novo_produto = NoProduto(produto_id)

        novo_produto.proximo = atual.produtos

        atual.produtos = novo_produto

    # ========================================
    # BUSCA
    # ========================================

    def buscar(self, tag):

        tag = tag.strip().lower()

        indice = self._hash(tag)

        atual = self.tabela[indice]

        while atual is not None:

            if atual.tag == tag:

                # Contar os produtos associados
                quantidade = 0

                produto = atual.produtos

                while produto is not None:

                    quantidade += 1

                    produto = produto.proximo

                # Criar vetor de retorno
                resultado = [None] * quantidade

                produto = atual.produtos

                posicao = 0

                while produto is not None:

                    resultado[posicao] = produto.produto_id

                    posicao += 1

                    produto = produto.proximo

                return resultado

            atual = atual.proximo

        return []

    # ========================================
    # REMOÇÃO
    # ========================================

    def remover(self, tag, produto_id):

        tag = tag.strip().lower()

        indice = self._hash(tag)

        atual = self.tabela[indice]

        anterior = None

        while atual is not None:

            if atual.tag == tag:

                produto = atual.produtos

                produto_anterior = None

                while produto is not None:

                    if produto.produto_id == produto_id:

                        # Remover o primeiro produto
                        if produto_anterior is None:

                            atual.produtos = produto.proximo

                        # Remover produto intermediário
                        else:

                            produto_anterior.proximo = (
                                produto.proximo
                            )

                        # Remover a tag se ficar vazia
                        if atual.produtos is None:

                            if anterior is None:

                                self.tabela[indice] = (
                                    atual.proximo
                                )

                            else:

                                anterior.proximo = (
                                    atual.proximo
                                )

                        return

                    produto_anterior = produto

                    produto = produto.proximo

                return

            anterior = atual

            atual = atual.proximo

    # ========================================
    # LISTAGEM DE TAGS
    # ========================================

    def listar_tags(self):

        quantidade = 0

        # Contar todas as tags
        for posicao in self.tabela:

            atual = posicao

            while atual is not None:

                quantidade += 1

                atual = atual.proximo

        tags = [None] * quantidade

        indice = 0

        # Preencher o vetor manualmente
        for posicao in self.tabela:

            atual = posicao

            while atual is not None:

                tags[indice] = atual.tag

                indice += 1

                atual = atual.proximo

        # Ordenação manual por Insertion Sort
        for i in range(1, quantidade):

            chave = tags[i]

            j = i - 1

            while j >= 0 and tags[j] > chave:

                tags[j + 1] = tags[j]

                j -= 1

            tags[j + 1] = chave

        return tags
