
# Integração com Gemini e Ollama

import os
import json

from urllib.request import Request, urlopen

from google import genai
from google.genai import types


# ========================================
# CONSTRUÇÃO DO PROMPT
# ========================================

def construir_prompt(nome, descricao, marca):

    return f"""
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

    Exemplo de resposta:
    ["gloss labial", "maquiagem", "brilho",
     "lábios", "cosméticos"]
    """


# ========================================
# INTELIGÊNCIA ARTIFICIAL - GEMINI
# ========================================

def gerar_tags_gemini(prompt):

    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"]
    )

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

    return json.loads(resposta.text)


# ========================================
# INTELIGÊNCIA ARTIFICIAL - OLLAMA
# ========================================

def gerar_tags_ollama(prompt):

    url = os.getenv(
        "OLLAMA_URL",
        "http://localhost:11434"
    ).rstrip("/")

    modelo = os.getenv(
        "OLLAMA_MODEL",
        "phi3"
    )

    dados = {
        "model": modelo,
        "prompt": prompt,
        "stream": False,
        "format": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
        "options": {
            "temperature": 0.2,
            "num_predict": 256
        }
    }

    requisicao = Request(
        url + "/api/generate",
        data=json.dumps(dados).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urlopen(requisicao, timeout=300) as resposta:

        resultado = json.loads(
            resposta.read().decode("utf-8")
        )

    return json.loads(resultado["response"])


# ========================================
# NORMALIZAÇÃO DAS TAGS
# ========================================

def normalizar_tags(tags):

    if not isinstance(tags, list):
        raise ValueError(
            "A IA não retornou uma lista de tags."
        )

    resultado = [None] * 8

    quantidade = 0

    for tag in tags:

        if not isinstance(tag, str):
            continue

        tag = tag.strip().lower()

        if not tag:
            continue

        duplicada = False

        for i in range(quantidade):

            if resultado[i] == tag:
                duplicada = True
                break

        if not duplicada:

            resultado[quantidade] = tag

            quantidade += 1

        if quantidade == 8:
            break

       if quantidade == 0:
        raise ValueError(
            "A IA não retornou nenhuma tag válida."
        )

    return resultado[:quantidade]


# ========================================
# SELEÇÃO DA INTELIGÊNCIA ARTIFICIAL
# ========================================

def gerar_tags(nome, descricao, marca=""):

    provedor = os.getenv(
        "AI_PROVIDER",
        "gemini"
    ).strip().lower()

    prompt = construir_prompt(
        nome,
        descricao,
        marca
    )

    if provedor == "gemini":

        tags = gerar_tags_gemini(prompt)

    elif provedor == "ollama":

        tags = gerar_tags_ollama(prompt)

    else:

        raise ValueError(
            "Provedor de IA inválido."
        )

    return normalizar_tags(tags)
