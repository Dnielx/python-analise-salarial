<div align="center">

# 💵 Salários dos 3 Primeiros Meses do Ano (`CLI`)

**Script em Python para registrar salários de janeiro, fevereiro e março, avaliar faixas, calcular média geral e consultar dados por menu interativo no terminal.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-2EA44F?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-007EC6?style=for-the-badge)

</div>

---

## 📌 Sobre o Projeto

Script em Python (biblioteca padrão, terminal) que armazena os três primeiros meses em uma tupla (`meses`), coleta os salários em uma lista (`salarios`) com `.append()`, avalia cada mês com condicionais, calcula a média geral por função (`conta_media`) e mantém um menu interativo com `while True`.

---

## ⚙️ Funcionalidades

| Recurso | Descrição |
| :--- | :--- |
| **📥 Coleta de Salários** | Lê os salários de `janeiro`, `fevereiro` e `março` com `input()` e adiciona na lista `salarios` via `.append()`. |
| **📋 Exibição dos 3 Salários** | Exibe os valores registrados para cada mês usando indexação de `meses` e `salarios`. |
| **📊 Métrica de Qualidade** | Converte cada salário para `float` e classifica com `if`, `elif` e `else` (`>= 2000`, `>= 1500` ou abaixo). |
| **🧮 Média Geral (`conta_media`)** | Calcula `(float(conta1) + float(conta2) + float(conta3)) / 3` e formata com `:.2f`. |
| **🔄 Menu Interativo (`while True`)** | Permite consultar cada mês (`1` a `3`), ver a média geral (`4`) ou encerrar com `break` (`5`). |

---

## 🧠 Conceitos e Recursos da Linguagem

- **📦 Estruturas `tuple` e `list`:** `meses` como tupla imutável e `salarios` como lista mutável com `.append()` e acesso por índice (`[0]`, `[1]`, `[2]`).
- **🧩 Funções (`def`) e Retorno (`return`):** cálculo da média geral encapsulado em `conta_media(conta1, conta2, conta3)`.
- **🔢 Tipos e Conversão (`float`, `int`, `str`):** conversão de entradas com `float()` para cálculos/métricas e `int()` para opção do menu.
- **🔄 Controle de Fluxo:** laços `for` com `break`, laço contínuo `while True` com `break` na saída e condicionais `if`/`elif`/`else`.
- **🧮 Operadores e Formatação:** soma (`+`), divisão (`/`), comparação (`>=`), `print()`, f-strings (`f"..."`), formatação decimal (`:.2f`) e quebras de linha (`\n`).

---

## 🚀 Como Executar

1. **Clone o repositório:**
