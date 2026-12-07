# BeautyTag

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?logo=supabase&logoColor=white)
![Ollama](https://img.shields.io/badge/IA-Ollama-black)
![GitHub Actions](https://github.com/julianaalmeida-ifgestudantes/BeautyTag/actions/workflows/testes.yml/badge.svg)

## Sobre o projeto

O BeautyTag é um catálogo inteligente de produtos de cosméticos e perfumaria que utiliza inteligência artificial para gerar automaticamente tags de classificação, permitindo a organização e a recuperação de produtos por meio de uma tabela hash implementada manualmente.

O projeto foi desenvolvido para a disciplina de Estrutura de Dados I, do curso de Bacharelado em Sistemas de Informação do Instituto Federal de Goiás (IFG).

## Objetivos

- Aplicar os conceitos de estruturas de dados em um sistema real.
- Implementar uma tabela hash do zero.
- Utilizar inteligência artificial para classificação automática de produtos.
- Permitir buscas eficientes por tags.
- Integrar frontend, backend, inteligência artificial e banco de dados.
- Validar a estrutura de dados por meio de testes automatizados.

## Demonstração online

- Aplicação: https://beautytag.netlify.app
- API: https://beautytag.onrender.com
- Documentação da API: https://beautytag.onrender.com/docs

A versão online utiliza Gemini para geração de tags. A versão local utiliza Ollama com o modelo Phi-3, o que de fato foi solicitado no projeto.

O ambiente gratuito de hospedagem pode apresentar demora na primeira requisição.

## Funcionalidades

- Cadastro de produtos.
- Geração automática de tags por inteligência artificial.
- Pré-visualização das tags.
- Listagem de produtos cadastrados.
- Pesquisa de produtos por tags.
- Listagem de tags disponíveis.
- Exclusão de produtos.
- Controle de acesso administrativo.
- Persistência de dados no Supabase.
- Identificação automática do ambiente local ou online.
- Testes automatizados da tabela hash.
- Interface responsiva.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento do backend |
| FastAPI | Construção da API REST |
| Uvicorn | Servidor da aplicação |
| HTML | Estrutura da interface |
| CSS | Estilização da interface |
| JavaScript | Interatividade e comunicação com a API |
| Ollama | Execução local da inteligência artificial |
| Phi-3 | Modelo de linguagem local |
| Google Gemini | Inteligência artificial na versão online |
| Supabase | Persistência dos dados |
| PostgreSQL | Banco de dados relacional |
| GitHub Actions | Automação dos testes |
| Unittest | Testes unitários |
| Render | Hospedagem do backend |
| Netlify | Hospedagem do frontend |

## Estrutura de dados

A principal estrutura de dados utilizada no BeautyTag é uma tabela hash desenvolvida manualmente em Python.

### Características da implementação

- Vetor com 101 posições por padrão.
- Função hash polinomial.
- Tratamento de colisões por encadeamento separado.
- Listas encadeadas implementadas manualmente.
- Associação de múltiplos produtos a uma mesma tag.
- Prevenção de associações duplicadas.
- Normalização das tags.
- Remoção de produtos e tags.
- Ordenação manual utilizando Insertion Sort.

### Classes implementadas

| Classe | Responsabilidade |
|---|---|
| HashTable | Gerenciar a tabela hash |
| NoTag | Representar uma tag e sua cadeia de colisões |
| NoProduto | Representar um produto associado a uma tag |

### Função hash

A função hash transforma uma tag em um índice do vetor utilizando o valor numérico de cada caractere.

```python
def _hash(self, chave):
    valor = 0

    for caractere in chave:
        valor = (
            valor * 31 + ord(caractere)
        ) % self.tamanho

    return valor
```

O operador módulo garante que o índice calculado permaneça dentro dos limites da tabela.

### Tratamento de colisões

Quando duas tags diferentes produzem o mesmo índice, elas são armazenadas em uma lista encadeada naquela posição.

Cada nó de tag possui sua própria lista encadeada de produtos associados.

Exemplo ilustrativo:

```text
Tabela Hash

[0]   -> None
[1]   -> Tag A -> Tag B -> None
           |        |
           |        +-> Produto 3
           |
           +-> Produto 1 -> Produto 2

[2]   -> None
...
[100] -> None
```

Essa abordagem permite armazenar diferentes tags na mesma posição sem sobrescrever informações.

### Operações implementadas

| Método | Finalidade |
|---|---|
| _hash() | Calcular o índice de uma tag |
| inserir() | Associar um produto a uma tag |
| buscar() | Recuperar os IDs associados a uma tag |
| remover() | Remover uma associação |
| listar_tags() | Listar as tags em ordem alfabética |

### Complexidade computacional

Considerando uma distribuição adequada das chaves e um fator de carga controlado, a localização de uma tag apresenta custo médio O(1), desconsiderando o comprimento da chave.

No pior caso, quando diversas tags ocupam a mesma posição, a busca pode apresentar complexidade O(n).

A recuperação dos produtos associados também depende da quantidade de produtos vinculados à tag.

A ordenação das tags utiliza Insertion Sort, com complexidade O(t²) no pior caso, sendo t a quantidade de tags.

A implementação possui tamanho fixo e não realiza redimensionamento automático.

## Inteligência artificial

O BeautyTag possui integração com dois provedores de inteligência artificial.

### Ollama — Ambiente local

Utiliza o modelo Phi-3 para analisar o nome, a descrição e a marca de um produto, gerando automaticamente tags relevantes.

A comunicação ocorre por meio da API local do Ollama.

### Gemini — Ambiente online

Utiliza a API do Google Gemini para disponibilizar a geração automática de tags na versão hospedada na internet.

### Processamento das tags

As tags retornadas pela inteligência artificial passam por um processo de normalização que contempla:

- Conversão para letras minúsculas.
- Remoção de espaços desnecessários.
- Eliminação de duplicidades.
- Descarte de valores inválidos.
- Limitação da quantidade de tags.

A inteligência artificial pode gerar classificações imprecisas, sendo assim é recomendada a conferência das tags produzidas.

## Arquitetura do sistema

```mermaid
flowchart TD
    A[Usuário] --> B[Frontend]
    B --> C[API FastAPI]
    C --> D{Provedor de IA}
    D --> E[Ollama - Phi-3]
    D --> F[Google Gemini]
    E --> G[Normalização das tags]
    F --> G
    G --> H[Tabela Hash]
    C --> H
    C --> I[Supabase]
```

O Supabase é responsável pela persistência dos dados, enquanto a tabela hash é responsável pela indexação das tags em memória e pela recuperação dos produtos associados.

##  Estrutura do projeto

```text
BeautyTag/
│
├── .github/
│   └── workflows/
│       └── testes.yml
│
├── backend/
│   ├── database.py
│   ├── gemini_service.py
│   ├── hash_table.py
│   ├── main.py
│   ├── requirements.txt
│   └── test_hash_table.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

## Como executar localmente

### 1. Pré-requisitos

- Python 3
- Git
- Ollama
- Navegador web
- Projeto configurado no Supabase
- Conexão com a internet para acessar o Supabase

### 2. Clonar o repositório

```powershell
git clone https://github.com/julianaalmeida-ifgestudantes/BeautyTag.git
cd BeautyTag
cd backend
```

### 3. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 4. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Instalar e configurar o Ollama

O Ollama pode ser obtido em:

https://ollama.com

Após a instalação, executar:

```powershell
ollama pull phi3
```

Verificar se o modelo está disponível:

```powershell
ollama list
```

O serviço do Ollama deve estar em execução durante a utilização do sistema.

### 6. Configurar as variáveis de ambiente

No PowerShell, executar:

```powershell
$env:AI_PROVIDER = "ollama"
$env:OLLAMA_MODEL = "phi3"
$env:OLLAMA_URL = "http://localhost:11434"
$env:FRONTEND_URL = "http://localhost:5500"
$env:SUPABASE_URL = "URL_DO_SEU_PROJETO"
```

Informar a chave do Supabase de maneira protegida:

```powershell
$env:SUPABASE_KEY = [System.Net.NetworkCredential]::new("", (Read-Host "Chave do Supabase" -AsSecureString)).Password.Trim()
```

Definir uma senha administrativa:

```powershell
$env:ADMIN_KEY = [System.Net.NetworkCredential]::new("", (Read-Host "Senha administrativa" -AsSecureString)).Password.Trim()
```

As credenciais devem pertencer a um projeto Supabase previamente configurado com as tabelas produtos, tags e produto_tags.

Nunca publicar senhas ou chaves de acesso no repositório.

### 7. Iniciar o backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Endereços disponíveis:

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs

### 8. Iniciar o frontend

Abrir outro terminal na pasta raiz do projeto e executar:

```powershell
cd frontend
python -m http.server 5500 --bind 127.0.0.1
```

Acessar no navegador:

http://localhost:5500

Manter os dois terminais em execução durante a utilização do sistema.

## Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | / | Verificar disponibilidade da API |
| GET | /produtos | Listar produtos |
| POST | /produtos | Cadastrar produto |
| POST | /gerar-tags | Gerar tags automaticamente |
| GET | /buscar?tag=valor | Pesquisar produtos por tag |
| GET | /tags | Listar tags disponíveis |
| DELETE | /produtos/{produto_id} | Excluir produto |

As operações administrativas exigem o envio da senha no cabeçalho x-admin-key.

## Testes automatizados

O projeto utiliza a biblioteca Unittest para validar o funcionamento da tabela hash.

Foram implementados 13 testes unitários:

- Inserção.
- Tratamento de colisões.
- Prevenção de duplicidades.
- Associação de múltiplos produtos.
- Normalização de tags.
- Ordenação.
- Remoção em posições com colisões.
- Remoção de produto inexistente.
- Remoção de produto.
- Remoção de tag.
- Busca de tag inexistente.
- Tratamento de tag vazia.
- Tratamento de tamanho inválido.

Para executar os testes localmente, na pasta backend:

```powershell
.\.venv\Scripts\python.exe -m unittest test_hash_table -v
```

Resultado obtido na validação automatizada:

```text
Ran 13 tests

OK
```

Os testes também são executados automaticamente pelo GitHub Actions nas atualizações configuradas do repositório.

## Segurança

O BeautyTag utiliza controle de acesso administrativo para proteger as operações de cadastro, geração de tags e exclusão de produtos.

As credenciais são configuradas por meio de variáveis de ambiente, evitando sua inclusão direta no código-fonte.

O controle por senha compartilhada foi adotado para o protótipo acadêmico. Uma versão de produção poderia utilizar autenticação individual e controle de permissões.

## Atendimento aos requisitos acadêmicos

| Requisito | Implementação |
|---|---|
| Utilização de Python | Backend desenvolvido em Python |
| Receber nome e descrição | Formulário de cadastro |
| Gerar tags automaticamente | Integração com inteligência artificial |
| Utilizar Ollama | Modelo Phi-3 no ambiente local |
| Implementar tabela hash | Estrutura desenvolvida manualmente |
| Tratar colisões | Encadeamento separado |
| Pesquisar produtos por tags | Método de busca da tabela hash |
| Evitar estruturas prontas na implementação principal | Nós e operações implementados manualmente |
| Disponibilizar código no GitHub | Repositório público |
| Documentar a execução | README.md |

## Trabalhos futuros

- Inclusão de imagens dos produtos.
- Edição de produtos cadastrados.
- Pesquisa por múltiplas tags.
- Melhoria da precisão das tags geradas.
- Redimensionamento automático da tabela hash.
- Comparação de desempenho entre diferentes modelos de IA.
- Autenticação individual de usuários.
- Implementação de filtros por categoria e marca.

## Informações acadêmicas:

**Instituição:** Instituto Federal de Goiás — IFG

**Curso:** Bacharelado em Sistemas de Informação

**Disciplina:** Estrutura de Dados I

**Tema:** Catálogo de Produtos com Tags Automáticas

**Projeto:** BeautyTag

**Ano:** 2026

**Desenvolvido por:** Juliana Almeida

---

BeautyTag — Inteligência artificial e estruturas de dados aplicadas à organização de cosméticos e perfumaria.
