
// BEAUTYTAG - INTEGRAÇÃO COM A API

// Identificação automática do ambiente
const AMBIENTE_LOCAL =
    window.location.hostname === "localhost" ||
    window.location.hostname === "127.0.0.1";

const API_URL = AMBIENTE_LOCAL
    ? "http://127.0.0.1:8000"
    : "https://beautytag.onrender.com";

const $ = (id) => document.getElementById(id);

const listaProdutos = $("lista-produtos");
const contadorProdutos = $("contador-produtos");
const mensagemCatalogo = $("mensagem-catalogo");
const mensagemAdmin = $("mensagem-admin");
const painelAdmin = $("painel-admin");
const previewTags = $("preview-tags");

let produtosAtuais = [];

// ========================================
// COMUNICAÇÃO COM O BACKEND
// ========================================

async function requisicao(endpoint, opcoes = {}) {
    const resposta = await fetch(
        `${API_URL}${endpoint}`,
        opcoes
    );

    if (resposta.status === 401) {
        throw new Error("Senha administrativa incorreta.");
    }

    if (!resposta.ok) {
        throw new Error(
            `Não foi possível concluir a operação (${resposta.status}).`
        );
    }

    if (resposta.status === 204) {
        return null;
    }

    const texto = await resposta.text();

    return texto ? JSON.parse(texto) : null;
}

// ========================================
// MENSAGENS DO SISTEMA
// ========================================

function mostrarMensagem(elemento, mensagem, tipo = "") {
    elemento.textContent = mensagem;
    elemento.className = tipo;
}

// ========================================
// EXIBIÇÃO DOS PRODUTOS
// ========================================

function criarElemento(tag, classe, texto) {
    const elemento = document.createElement(tag);

    if (classe) {
        elemento.className = classe;
    }

    if (texto !== undefined) {
        elemento.textContent = texto;
    }

    return elemento;
}

function exibirProdutos(produtos) {
    produtosAtuais = produtos;

    listaProdutos.replaceChildren();

    contadorProdutos.textContent =
        `${produtos.length} produto(s) encontrado(s)`;

    if (produtos.length === 0) {
        mostrarMensagem(
            mensagemCatalogo,
            "Nenhum produto encontrado."
        );
        return;
    }

    mostrarMensagem(mensagemCatalogo, "");

    produtos.forEach((produto) => {

        const card = criarElemento(
            "article",
            "card-produto"
        );

        const icone = criarElemento(
            "div",
            "icone-produto",
            "🧴"
        );

        const marca = criarElemento(
            "span",
            "marca-produto",
            produto.marca
        );

        const nome = criarElemento(
            "h3",
            "",
            produto.nome
        );

        const descricao = criarElemento(
            "p",
            "descricao-produto",
            produto.descricao
        );

        const tags = criarElemento(
            "div",
            "tags-produto"
        );

        (produto.tags || []).forEach((tag) => {

            const botao = criarElemento(
                "button",
                "tag",
                tag
            );

            botao.type = "button";

            botao.addEventListener("click", () => {
                $("campo-busca").value = tag;
                buscarProdutos(tag);
            });

            tags.appendChild(botao);
        });

        card.append(
            icone,
            marca,
            nome,
            descricao,
            tags
        );

        // Exclusão disponível no modo administrativo

        if (!painelAdmin.hidden) {

            const excluir = criarElemento(
                "button",
                "btn-excluir",
                "Excluir produto"
            );

            excluir.type = "button";

            excluir.addEventListener("click", () => {
                excluirProduto(produto.id);
            });

            card.appendChild(excluir);
        }

        listaProdutos.appendChild(card);
    });
}

// ========================================
// CARREGAR CATÁLOGO
// ========================================

async function carregarProdutos() {

    mostrarMensagem(
        mensagemCatalogo,
        "Carregando produtos. Aguarde...",
        "carregando"
    );

    try {

        const produtos = await requisicao("/produtos");

        exibirProdutos(produtos);

    } catch (erro) {

        mostrarMensagem(
            mensagemCatalogo,
            erro.message,
            "erro"
        );
    }
}

// ========================================
// PESQUISA PELA TABELA HASH
// ========================================

async function buscarProdutos(tag) {

    tag = tag.trim();

    if (!tag) {
        return carregarProdutos();
    }

    mostrarMensagem(
        mensagemCatalogo,
        "Pesquisando produtos...",
        "carregando"
    );

    try {

        const produtos = await requisicao(
            `/buscar?tag=${encodeURIComponent(tag)}`
        );

        exibirProdutos(produtos);

    } catch (erro) {

        mostrarMensagem(
            mensagemCatalogo,
            erro.message,
            "erro"
        );
    }
}

$("form-busca").addEventListener("submit", (evento) => {

    evento.preventDefault();

    buscarProdutos($("campo-busca").value);
});

$("btn-limpar").addEventListener("click", () => {

    $("campo-busca").value = "";

    carregarProdutos();
});

// ========================================
// CARREGAR TAGS
// ========================================

async function carregarTags() {

    try {

        const resultado = await requisicao("/tags");

        const tags = Array.isArray(resultado)
            ? resultado
            : resultado.tags || [];

        const container = $("tags-populares");

        container.replaceChildren();

        tags.slice(0, 12).forEach((tag) => {

            const botao = criarElemento(
                "button",
                "tag-popular",
                tag
            );

            botao.type = "button";

            botao.addEventListener("click", () => {

                $("campo-busca").value = tag;

                buscarProdutos(tag);
            });

            container.appendChild(botao);
        });

    } catch (erro) {

        console.error("Erro ao carregar tags.");
    }
}

// ========================================
// PAINEL ADMINISTRATIVO
// ========================================

$("btn-admin").addEventListener("click", () => {

    painelAdmin.hidden = false;

    exibirProdutos(produtosAtuais);

    painelAdmin.scrollIntoView({
        behavior: "smooth"
    });
});

$("btn-fechar-admin").addEventListener("click", () => {

    painelAdmin.hidden = true;

    $("admin-key").value = "";

    previewTags.replaceChildren();

    mostrarMensagem(mensagemAdmin, "");

    exibirProdutos(produtosAtuais);
});

function obterSenha() {

    const senha = $("admin-key").value;

    if (!senha) {
        throw new Error(
            "Informe a senha administrativa."
        );
    }

    return senha;
}

function obterDadosProduto() {

    const produto = {
        nome: $("nome").value.trim(),
        marca: $("marca").value.trim(),
        descricao: $("descricao").value.trim()
    };

    if (
        !produto.nome ||
        !produto.marca ||
        !produto.descricao
    ) {
        throw new Error(
            "Preencha todos os campos do produto."
        );
    }

    return produto;
}

function bloquearBotoes(bloquear) {

    $("btn-gerar-tags").disabled = bloquear;

    $("btn-cadastrar").disabled = bloquear;
}

// ========================================
// GERAR TAGS COM INTELIGÊNCIA ARTIFICIAL
// ========================================

$("btn-gerar-tags").addEventListener("click", async () => {

    try {

        const senha = obterSenha();

        const produto = obterDadosProduto();

        bloquearBotoes(true);

        previewTags.replaceChildren();

        mostrarMensagem(
            mensagemAdmin,
            "Gerando tags com inteligência artificial...",
            "carregando"
        );

        const resultado = await requisicao(
            "/gerar-tags",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "x-admin-key": senha
                },
                body: JSON.stringify(produto)
            }
        );

        resultado.tags.forEach((tag) => {

            previewTags.appendChild(
                criarElemento("span", "tag", tag)
            );
        });

        mostrarMensagem(
            mensagemAdmin,
            "Prévia das tags gerada com sucesso!",
            "sucesso"
        );

    } catch (erro) {

        mostrarMensagem(
            mensagemAdmin,
            erro.message,
            "erro"
        );

    } finally {

        bloquearBotoes(false);
    }
});

// ========================================
// CADASTRAR PRODUTO
// ========================================

$("form-produto").addEventListener("submit", async (evento) => {

    evento.preventDefault();

    try {

        const senha = obterSenha();

        const produto = obterDadosProduto();

        bloquearBotoes(true);

        mostrarMensagem(
            mensagemAdmin,
            "Gerando tags e cadastrando produto...",
            "carregando"
        );

        await requisicao("/produtos", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "x-admin-key": senha
            },
            body: JSON.stringify(produto)
        });

        $("nome").value = "";
        $("marca").value = "";
        $("descricao").value = "";
        $("campo-busca").value = "";

        previewTags.replaceChildren();

        mostrarMensagem(
            mensagemAdmin,
            "Produto cadastrado com sucesso!",
            "sucesso"
        );

        await carregarProdutos();

        await carregarTags();

    } catch (erro) {

        mostrarMensagem(
            mensagemAdmin,
            erro.message,
            "erro"
        );

    } finally {

        bloquearBotoes(false);
    }
});

// ========================================
// EXCLUIR PRODUTO
// ========================================

async function excluirProduto(id) {

    try {

        const senha = obterSenha();

        const confirmar = window.confirm(
            "Deseja realmente excluir este produto?"
        );

        if (!confirmar) {
            return;
        }

        await requisicao(
            `/produtos/${encodeURIComponent(id)}`,
            {
                method: "DELETE",
                headers: {
                    "x-admin-key": senha
                }
            }
        );

        $("campo-busca").value = "";

        mostrarMensagem(
            mensagemAdmin,
            "Produto excluído com sucesso!",
            "sucesso"
        );

        await carregarProdutos();

        await carregarTags();

    } catch (erro) {

        mostrarMensagem(
            mensagemAdmin,
            erro.message,
            "erro"
        );

        painelAdmin.scrollIntoView({
            behavior: "smooth"
        });
    }
}

// ========================================
// INICIALIZAÇÃO DO SISTEMA
// ========================================

carregarProdutos();
carregarTags();
