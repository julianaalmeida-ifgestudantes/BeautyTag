import os

from fastapi import FastAPI, HTTPException, Depends, Header
from secrets import compare_digest
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from hash_table import HashTable
from gemini_service import gerar_tags
from database import (
    cadastrar_produto,
    listar_produtos,
    excluir_produto
)

app = FastAPI(
    title="BeautyTag API",
    description="Catálogo inteligente de cosméticos e perfumaria",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv(
        "FRONTEND_URL", "http://localhost:5500"
    ).split(","),
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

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
class Produto(BaseModel):
    nome: str = Field(min_length=1, max_length=200)
    descricao: str = Field(min_length=1, max_length=2000)
    marca: str = Field(default="", max_length=100)


def construir_indice(produtos):
    tabela_hash = HashTable()

    for produto in produtos:
        for tag in produto["tags"]:
            tabela_hash.inserir(tag, produto["id"])

    return tabela_hash


@app.get("/")
def inicio():
    return {
        "sistema": "BeautyTag",
        "status": "online",
        "versao": "1.0.0"
    }


@app.get("/produtos")
def obter_produtos():
    return listar_produtos()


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

    return cadastrar_produto(
        produto.nome,
        produto.descricao,
        produto.marca,
        tags
    )


@app.get("/buscar")
def buscar_produtos(tag: str):
    produtos = listar_produtos()
    tabela_hash = construir_indice(produtos)

    ids = tabela_hash.buscar(tag)

    return [
        produto for produto in produtos
        if produto["id"] in ids
    ]


@app.get("/tags")
def obter_tags():
    produtos = listar_produtos()
    tabela_hash = construir_indice(produtos)

    return tabela_hash.listar_tags()


@app.delete(
    "/produtos/{produto_id}",
    dependencies=[Depends(verificar_acesso)]
)
def remover_produto(produto_id: int):
    resultado = excluir_produto(produto_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return {
        "mensagem": "Produto excluído com sucesso"
    }
