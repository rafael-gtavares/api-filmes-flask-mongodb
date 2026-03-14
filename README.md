# 🎬 API de Catálogo de Filmes

Esta é uma API RESTful para gerenciamento de filmes, permitindo criar, listar, editar e excluir registros. O projeto foi desenvolvido para consolidar conhecimentos em desenvolvimento de APIs com Python, integração com bancos de dados NoSQL e boas práticas de arquitetura.

## 🚀 Tecnologias Utilizadas

* **Python 3**
* **Flask** (Framework Web)
* **MongoDB** (Banco de dados NoSQL)
* **PyMongo** (Driver de conexão)
* **Python-dotenv** (Gestão de variáveis de ambiente)

## 🛠️ Funcionalidades (CRUD)

* **Listar todos os filmes:** `GET /api/filmes`
* **Buscar filme por ID:** `GET /api/filmes/<id>`
* **Adicionar novo filme:** `POST /api/filmes` (Suporta envio individual ou em lote)
* **Editar filme:** `PUT /api/filmes/<id>`
* **Excluir filme:** `DELETE /api/filmes/<id>`

## 📋 Pré-requisitos

Antes de começar, você vai precisar ter instalado em sua máquina:
[Python](https://www.python.org/), [Pip](https://pip.pypa.io/en/stable/) e um cluster [MongoDB](https://www.mongodb.com/cloud/atlas) (ou local).

## 🛠️ Instalação e Execução (Passo a Passo)

Para rodar este projeto localmente, siga as instruções abaixo:

### 1. Clonar o Projeto
Primeiro, baixe o repositório para sua máquina local usando o comando:
git clone https://github.com/rafael-gtavares/api-filmes-flask-mongodb.git

Depois, entre na pasta do projeto:
cd api-filmes-flask-mongodb

### 2. Configurar o Ambiente Virtual
É importante usar um ambiente virtual para manter as dependências organizadas.

No Windows, execute:
python -m venv venv

Para ativar o ambiente:
.\venv\Scripts\activate

### 3. Instalar Dependências
Com o ambiente virtual ativo, instale todas as bibliotecas necessárias que estão listadas no arquivo requirements.txt:
pip install -r requirements.txt

### 4. Configurar Variáveis de Ambiente
Crie um arquivo chamado **.env** na raiz do seu projeto. Dentro dele, adicione a sua chave de conexão do MongoDB seguindo este modelo:
MONGO_URI=sua_string_de_conexao_aqui

### 5. Iniciar a API
Agora basta executar o arquivo principal:
python app.py

A API estará rodando e pronta para receber requisições em http://localhost:5000.

---

## 📺 Demonstração em Vídeo

Confira o funcionamento detalhado desta API (testes de rotas e integração) na minha publicação no LinkedIn:

🔗 [Clique aqui para ver o vídeo demonstrativo](ADICIONE_O_LINK_DA_SUA_PUBLICACAO_AQUI)