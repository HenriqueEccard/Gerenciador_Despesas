# Gerenciador de Despesas Pessoais

Este é um projeto simples em **Python** para controle de finanças pessoais.  
A ideia é registrar **receitas** e **despesas**, armazenar os dados em um arquivo JSON e calcular o saldo atual.  

Foi desenvolvido como projeto de estudo para praticar:
- Estruturas de dados (`listas` e `dicionários`);
- Manipulação de arquivos (`JSON`);
- Organização de funções;
- Entrada e saída no terminal.

---

## Funcionalidades
- Adicionar receitas e despesas;
- Listar todas as transações registradas;
- Calcular e exibir o saldo atual;
- Dados salvos em arquivo `despesas.json`, para não perder ao fechar o programa.

---

## Estrutura do Projeto
gerenciador_despesas/
│── despesas.json # arquivo onde ficam as transações
│── gerenciador.py # código principal
│── README.md # documentação do projeto

## Como executar
1. Clone este repositório:
2. Execute o programa:
    python gerenciador.py
3. Escolha uma das opções do menu:
    1. Adicionar Receita
    2. Adicionar Despesa
    3. Listar Transações
    4. Mostrar Saldo
    5. Sair
