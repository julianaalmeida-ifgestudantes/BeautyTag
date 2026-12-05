class HashTable:
    def __init__(self, tamanho=101):
        self.tamanho = tamanho
        self.tabela = [[] for _ in range(tamanho)]

    def _hash(self, chave):
        valor = 0

        for caractere in chave:
            valor = (valor * 31 + ord(caractere)) % self.tamanho

        return valor

    def inserir(self, tag, produto_id):
        tag = tag.strip().lower()
        indice = self._hash(tag)

        for item in self.tabela[indice]:
            if item[0] == tag:
                if produto_id not in item[1]:
                    item[1].append(produto_id)
                return

        self.tabela[indice].append([tag, [produto_id]])

    def buscar(self, tag):
        tag = tag.strip().lower()
        indice = self._hash(tag)

        for item in self.tabela[indice]:
            if item[0] == tag:
                return item[1].copy()

        return []

    def remover(self, tag, produto_id):
        tag = tag.strip().lower()
        indice = self._hash(tag)

        for item in self.tabela[indice]:
            if item[0] == tag:
                if produto_id in item[1]:
                    item[1].remove(produto_id)

                if not item[1]:
                    self.tabela[indice].remove(item)

                return

    def listar_tags(self):
        tags = []

        for bucket in self.tabela:
            for item in bucket:
                tags.append(item[0])

        return sorted(tags)
