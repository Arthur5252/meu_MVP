# Frontend - Mini Gerenciador de Despesas

Este é o projeto frontend para a aplicação "Mini Gerenciador de Despesas". Ele consiste em uma Single Page Application (SPA) desenvolvida para consumir a API backend, permitindo ao usuário interagir com o sistema de forma visual e intuitiva.

A interface permite gerenciar categorias e despesas, exibindo os dados em tempo real e calculando o total de gastos.

## Funcionalidades

* **Gerenciamento de Categorias:**
    * Formulário para adicionar novas categorias de despesa.
    * Visualização da lista de categorias existentes.
    * Botão para excluir cada categoria.
* **Gerenciamento de Despesas:**
    * Formulário para registrar novas despesas, incluindo descrição, valor, data e categoria associada.
    * Exibição de todas as despesas em uma tabela formatada.
    * Botão para excluir cada despesa.
* **Visualização de Totais:**
    * Exibição do valor total de todas as despesas cadastradas, atualizado dinamicamente.

## Tecnologias Utilizadas

Este projeto foi construído utilizando tecnologias web fundamentais, sem o uso de frameworks JavaScript complexos, conforme os requisitos do MVP.

* **HTML5**
* **CSS3** (com estilos personalizados)
* **JavaScript (ES6+)** (Puro, com `async/await` e `Fetch API` para comunicação com o backend)
* **Bootstrap 5** (para a estrutura de layout e componentes visuais)

## Pré-requisitos

1.  **Backend em Execução:** A API do backend deve estar em execução no endereço `http://127.0.0.1:5000`. Sem o backend, a aplicação não funcionará.
2.  **Navegador Web:** Um navegador de internet moderno (Google Chrome, Mozilla Firefox, Microsoft Edge, etc.).

## Como Executar a Aplicação

A grande vantagem deste frontend é a sua simplicidade. Não há necessidade de instalar dependências ou iniciar um servidor local.

Basta **abrir o arquivo `index.html` diretamente no seu navegador de preferência**.