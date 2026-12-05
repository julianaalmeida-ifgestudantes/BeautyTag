import os
from supabase import create_client


def conectar():
    url = os.environ["SUPABASE_URL"]
    chave = os.environ["SUPABASE_KEY"]

    return create_client(url, chave)


def cadastrar_produto(nome, descricao, marca, tags):
    supabase = conectar()

    resposta = supabase.table("produtos").insert({
        "nome": nome,
        "descricao": descricao,
        "marca": marca
    }).execute()

    produto = resposta.data[0]
    produto_id = produto["id"]

    for tag in tags:
        tag = tag.strip().lower()

        if not tag:
            continue

        resposta_tag = supabase.table("tags").upsert(
            {"nome": tag},
            on_conflict="nome"
        ).execute()

        tag_id = resposta_tag.data[0]["id"]

        supabase.table("produto_tags").upsert({
            "produto_id": produto_id,
            "tag_id": tag_id
        }).execute()

    produto["tags"] = tags

    return produto


def listar_produtos():
    supabase = conectar()

    resposta = supabase.table("produtos").select(
        "*, produto_tags(tags(nome))"
    ).execute()

    produtos = resposta.data

    for produto in produtos:
        produto["tags"] = [
            item["tags"]["nome"]
            for item in produto.pop("produto_tags", [])
        ]

    return produtos


def excluir_produto(produto_id):
    supabase = conectar()

    resposta = supabase.table("produtos").delete().eq(
        "id", produto_id
    ).execute()

    return resposta.data
