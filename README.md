# Mini Gerenciador de Despesas (MVP)

Bem-vindo ao Mini Gerenciador de Despesas! Este é um projeto Full Stack desenvolvido como um Produto Mínimo Viável (MVP) para demonstrar a criação de uma aplicação web com responsabilidades separadas entre um backend (API) e um frontend (cliente).

A aplicação é uma ferramenta simples que permite aos usuários registrar e visualizar despesas pessoais, além de organizá-las por categorias.

## Arquitetura do Projeto

O projeto segue uma arquitetura cliente-servidor, com duas bases de código completamente independentes e desacopladas:

* **Backend (`/backend`)**: Uma API RESTful desenvolvida em Python com Flask, responsável por toda a lógica de negócio, interações com o banco de dados e por servir os dados no formato JSON.
* **Frontend (`/frontend`)**: Uma Single Page Application (SPA) desenvolvida com HTML, CSS e JavaScript puros. Ela é responsável pela interface do usuário e consome os dados fornecidos pela API backend.

Esta separação é um requisito fundamental do projeto e garante a modularidade e a escalabilidade da aplicação.

## Funcionalidades Principais

* **Gerenciamento de Categorias:** Crie, visualize e exclua categorias para organizar suas despesas.
* **Gerenciamento de Despesas:** Adicione novas despesas com descrição, valor, data e associe-as a uma categoria.
* **Visualização Clara:** Todas as despesas são listadas em uma tabela, e o valor total de gastos é calculado e exibido em tempo real.
* **API Documentada:** O backend possui uma documentação completa via Swagger, detalhando todos os endpoints disponíveis.

### Backend

* **Linguagem:** Python
* **Framework:** Flask
* **Banco de Dados:** SQLite
* **ORM:** Flask-SQLAlchemy
* **Documentação:** Swagger UI

### Frontend

* **Estrutura:** HTML5
* **Estilização:** CSS3 e Bootstrap 5
* **Lógica:** JavaScript puro

## Como Executar o Projeto Completo

Para que a aplicação funcione, o backend precisa estar em execução para que o frontend possa consumir seus dados. Siga os passos abaixo na ordem correta.

### 1. Executar o Backend

1.  **Navegue até a pasta do backend:**
    ```bash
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

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Inicie o servidor Flask:**
    ```bash
    python app.py
    ```
    O servidor estará rodando em `http://127.0.0.1:5000`. Deixe este terminal aberto.

### 2. Executar o Frontend

1.  **Navegue até a pasta do frontend em um novo terminal:**
    ```bash
    cd MVP/frontend
    ```

2.  **Abra o arquivo `index.html`** no seu navegador de internet.

A aplicação estará totalmente funcional! Você poderá adicionar categorias e despesas e ver tudo sendo atualizado na tela.