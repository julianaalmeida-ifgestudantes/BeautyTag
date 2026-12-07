
# BEAUTYTAG
# Estrutura de Dados I
# API e gerenciamento da tabela hash

import os

from contextlib import asynccontextmanager
from threading import RLock
from secrets import compare_digest

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from hash_table import HashTable
from gemini_service import gerar_tags

from database import (
    cadastrar_produto,
    listar_produtos,
    excluir_produto
)


# ========================================
# ESTRUTURAS EM MEMÓRIA
# ========================================

# Tabela hash implementada manualmente
tabela_hash = HashTable()

# Segunda tabela hash para localizar produtos pelo ID
indice_produtos = HashTable()

# Controle de acesso simultâneo às estruturas
bloqueio = RLock()


# ========================================
# CARREGAMENTO DOS DADOS
# ========================================

def carregar_indices():

    global tabela_hash
    global indice_produtos

    with bloqueio:

        produtos = listar_produtos()

        nova_tabela = HashTable()
        novo_indice = HashTable()

        for produto in produtos:

            produto_id = produto["id"]

            # Indexar o produto completo pelo ID
            novo_indice.inserir(
                str(produto_id),
                produto
            )

            # Indexar as tags do produto
            for tag in produto["tags"]:

                nova_tabela.inserir(
                    tag,
                    produto_id
                )

        tabela_hash = nova_tabela
        indice_produtos = novo_indice


# ========================================
# INICIALIZAÇÃO DA API
# ========================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    carregar_indices()

    yield


app = FastAPI(
    title="BeautyTag API",
    description="Catálogo inteligente de cosméticos e perfumaria",
    version="1.1.0",
    lifespan=lifespan
)


# ========================================
# CONFIGURAÇÃO DO CORS
# ========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origem.strip()
        for origem in os.getenv(
            "FRONTEND_URL",
            "http://localhost:5500"
        ).split(",")
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ========================================
# SEGURANÇA ADMINISTRATIVA
# ========================================

def verificar_acesso(
    x_admin_key: str = Header(default="")
):

    chave = os.getenv("ADMIN_KEY")

    if not chave or not compare_digest(
        x_admin_key.encode("utf-8"),
        chave.encode("utf-8")
    ):

        raise HTTPException(
            status_code=401,
            detail="Acesso não autorizado"
        )


# ========================================
# MODELO DE PRODUTO
# ========================================

class Produto(BaseModel):

    nome: str = Field(
        min_length=1,
        max_length=200
    )

    descricao: str = Field(
        min_length=1,
        max_length=2000
    )

    marca: str = Field(
        default="",
        max_length=100
    )


# ========================================
# ROTA INICIAL
# ========================================

@app.get("/")
def inicio():

    return {
        "sistema": "BeautyTag",
        "status": "online",
        "versao": "1.1.0"
    }


# ========================================
# LISTAR PRODUTOS
# ========================================

@app.get("/produtos")
def obter_produtos():

    with bloqueio:

        return listar_produtos()


# ========================================
# GERAR TAGS COM INTELIGÊNCIA ARTIFICIAL
# ========================================

@app.post(
    "/gerar-tags",
    dependencies=[Depends(verificar_acesso)]
)
def gerar_tags_produto(produto: Produto):

    return {
        "tags": gerar_tags(
            produto.nome,
            produto.descricao,
            produto.marca
        )
    }


# ========================================
# CADASTRAR PRODUTO
# ========================================

@app.post(
    "/produtos",
    status_code=201,
    dependencies=[Depends(verificar_acesso)]
)
def adicionar_produto(produto: Produto):

    tags = gerar_tags(
        produto.nome,
        produto.descricao,
        produto.marca
    )

    with bloqueio:

        # Salvar no banco de dados
        resultado = cadastrar_produto(
            produto.nome,
            produto.descricao,
            produto.marca,
            tags
        )

        # Atualizar os índices em memória
        carregar_indices()

        return resultado


# ========================================
# PESQUISA UTILIZANDO TABELA HASH
# ========================================

@app.get("/buscar")
def buscar_produtos(tag: str):

    with bloqueio:

        # Localizar os IDs pela tabela hash
        ids = tabela_hash.buscar(tag)

        # Criar vetor de resultados
        resultados = [None] * len(ids)

        posicao = 0

        # Recuperar cada produto pelo índice de IDs
        for produto_id in ids:

            encontrados = indice_produtos.buscar(
                str(produto_id)
            )

            if encontrados:

                resultados[posicao] = encontrados[0]

                posicao += 1

        return resultados[:posicao]


# ========================================
# LISTAR TAGS
# ========================================

@app.get("/tags")
def obter_tags():

    with bloqueio:

        return tabela_hash.listar_tags()


# ========================================
# EXCLUIR PRODUTO
# ========================================

@app.delete(
    "/produtos/{produto_id}",
    dependencies=[Depends(verificar_acesso)]
)
def remover_produto(produto_id: int):

    with bloqueio:

        resultado = excluir_produto(produto_id)

        if not resultado:

            raise HTTPException(
                status_code=404,
                detail="Produto não encontrado"
            )

        # Atualizar os índices após a exclusão
        carregar_indices()

        return {
            "mensagem": "Produto excluído com sucesso"
        }
