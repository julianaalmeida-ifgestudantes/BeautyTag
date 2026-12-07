import os
import json
from google import genai
from google.genai import types


def gerar_tags(nome, descricao, marca=""):
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"]
    )

    prompt = f"""
    Você é um especialista em classificação
    de cosméticos e perfumaria.

    Analise os seguintes dados do produto:

    Nome: {nome}
    Descrição: {descricao}
    Marca: {marca}

    Gere de 5 a 8 tags relevantes para
    classificação e pesquisa do produto.

    Regras:
    - Utilize português do Brasil.
    - Utilize letras minúsculas.
    - Não repita tags.
    - Utilize palavras ou expressões curtas.
    - Não invente características do produto.
    - Considere categoria, finalidade,
      composição e público-alvo quando informados.
    - Retorne somente uma lista JSON de strings.
    """

    resposta = client.models.generate_content(
    model=os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
        ),
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=list[str]
        )
    )

    tags = json.loads(resposta.text)

    tags_normalizadas = []

    for tag in tags:
        tag = tag.strip().lower()

        if tag and tag not in tags_normalizadas:
            tags_normalizadas.append(tag)

    return tags_normalizadas[:8]
