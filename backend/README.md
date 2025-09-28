# API - Mini Gerenciador de Despesas

Esta é a API backend para a aplicação "Mini Gerenciador de Despesas", um projeto desenvolvido como um Produto Mínimo Viável (MVP) para demonstrar a criação de uma API RESTful com Python e Flask.

A aplicação permite que os usuários gerenciem despesas pessoais, podendo criar categorias e registrar despesas associadas a elas.

## Funcionalidades

A API oferece endpoints para gerenciar categorias e despesas, incluindo:

* **Categorias**
    * Listar todas as categorias.
    * Adicionar uma nova categoria.
    * Excluir uma categoria (desde que não esteja vinculada a nenhuma despesa).
* **Despesas**
    * Listar todas as despesas.
    * Adicionar uma nova despesa.
    * Excluir uma despesa.
    * Obter o valor total de todas as despesas.

## Tecnologias Utilizadas

O backend foi construído com as seguintes tecnologias:

* **Linguagem:** Python
* **Framework:** Flask
* **Banco de Dados:** SQLite
* **ORM:** Flask-SQLAlchemy
* **Controle de CORS:** Flask-Cors
* **Documentação da API:** Swagger UI

## Documentação da API (Swagger)

A documentação completa dos endpoints, incluindo modelos de requisição e resposta, está disponível através do Swagger UI.

Após iniciar o servidor, acesse:
[**http://127.0.0.1:5000/apidocs/**](http://127.0.0.1:5000/apidocs/)

## Pré-requisitos

* Python 3.x
* `pip` (gerenciador de pacotes do Python)

## Instalação e Configuração

Siga os passos abaixo para configurar e executar o ambiente de desenvolvimento local.

1.  **Clone o repositório e navegue até a pasta do backend:**
    ```bash
    git clone <url-do-seu-repositorio>
    cd MVP/backend
    ```

2.  **Crie e ative um ambiente virtual:**
    *No Windows:*
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

    *No macOS/Linux:*
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências a partir do arquivo `requirements.txt`:**
    ```bash
    pip install -r requirements.txt
    ```

    ou instale as dependencias: 

    ```bash
    pip install Flask Flask-SQLAlchemy Flask-Cors
    ```

## Como Executar a Aplicação

Com o ambiente virtual ativado e as dependências instaladas, execute o seguinte comando no terminal, dentro da pasta `MVP/backend/`:

```bash
python app.py
```

O servidor será iniciado em modo de depuração e estará acessível em `http://127.0.0.1:5000`. A aplicação frontend poderá consumir os dados a partir desta URL.