# 💾 Product Management System / Sistema de Cadastro de Produtos

<p align="center">
  <a href="#-english-version">🇺🇸 English</a> • 
  <a href="#-versão-em-português">🇧🇷 Português</a>
</p>

---
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Data](https://img.shields.io/badge/Storage-In--Memory%20List-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Bem-vindo ao **Sistema de Cadastro de Produtos**, uma aplicação interativa via linha de comando desenvolvida em Python. O objetivo deste projeto é demonstrar a implementação simples e prática das quatro operações essenciais de um CRUD (Criar, Ler, Atualizar e Deletar) para o gerenciamento básico de inventário[cite: 2].

Os dados são armazenados dinamicamente em uma lista de dicionários na memória RAM durante a execução, simulando o comportamento de um banco de dados temporário.

---

### 🚀 Funcionalidades do Sistema

O script disponibiliza um menu de navegação em laço contínuo com as seguintes rotinas de controle:

1. **Cadastrar Produto (Create):** Recebe os campos estruturados do produto (Descrição, Valor, Quantidade e Validade), gera uma chave de identificação automática (`id`) e insere o registro na lista principal.
2. **Listar Produtos (Read):** Percorre toda a memória do sistema para formatar e exibir os produtos cadastrados com seus respectivos valores em Real (`R$`). Caso a lista esteja vazia, emite uma mensagem de aviso em tempo real.
3. **Atualizar Produto (Update):** Permite a modificação opcional e parcial de qualquer campo de um produto existente com base em seu ID. Se o usuário pressionar `Enter` deixando o campo em branco, o sistema preserva o valor atual de forma inteligente.
4. **Excluir Produto (Delete):** Localiza e remove permanentemente o registro selecionado a partir de sua chave identificadora (ID), reorganizando a lista em tempo de execução.

---

### 🛠️ Estrutura de Lógica Aplicada

Este repositório reflete o uso prático de conceitos fundamentais e eficientes de lógica de programação:
- [x] Estruturas de dados nativas (`list` e `dict`) para representação e modelagem de entidades de mercado.
- [x] Manipulação e escopo de variáveis (`global`) para controle e incremento sequencial de chaves primárias.
- [x] Funções modulares focadas em responsabilidade única, deixando o fluxo limpo e de fácil manutenção.
- [x] Laço de repetição condicional (`while True`) associado a estruturas de decisão para criar um menu iterativo de console.

---
## 🇺🇸 English Version

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Data](https://img.shields.io/badge/Storage-In--Memory%20List-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Welcome to the **Product Management System**, an interactive command-line interface (CLI) application built in Python. The purpose of this project is to demonstrate a clean and straightforward implementation of the four essential CRUD operations (Create, Read, Update, and Delete) for basic inventory management.

Data is dynamically stored within a list of dictionaries in the RAM memory during runtime, simulating the behavior of a temporary database.

---

### 🚀 System Features

The script provides a continuous loop navigation menu with the following control routines:

1. **Register Product (Create):** Receives structured product fields (Description, Value, Quantity, and Expiration Date), auto-generates a unique identifier (`id`), and inserts the record into the main list.
2. **List Products (Read):** Iterates through the system's memory to format and display all registered products. If the inventory is empty, it outputs a real-time warning message.
3. **Update Product (Update):** Allows optional and partial modifications of any field for an existing product based on its ID. If the user presses `Enter` leaving a field blank, the system intelligently preserves the current value.
4. **Delete Product (Delete):** Locates and permanently removes the selected record using its ID key, instantly reorganizing the inventory list.

---

### 🛠️ Core Concepts Applied

This repository reflects the practical use of fundamental programming and software logic concepts:
- [x] Native data structures (`list` and `dict`) for real-world entity modeling.
- [x] Variable scope handling (`global`) for secure sequential primary key incrementation.
- [x] Modular functions focused on single responsibility, keeping the codebase clean and maintainable.
- [x] Conditional loops (`while True`) paired with decision structures to build an interactive console menu.

---