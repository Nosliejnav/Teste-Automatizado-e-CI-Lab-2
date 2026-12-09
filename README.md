# 🚀 API REST & Esteira de CI/CD (Lab 1 & Lab 2)

> **Módulo 4 — Computação em Nuvem**
> *Curso EMPREENDAIoT — Capacitação Básica*
> **Identificação do Aluno:** `aluno-7453`

---

## 📌 Sobre o Projeto

Este repositório contém a implementação da **Prática Guiada 2 (Lab 1)** e da **Prática Guiada 3 (Lab 2)** do curso EMPREENDAIoT:

1. **Lab 1 (API REST):** Aplicação *stateless* desenvolvida em Python com o *framework* **Flask**, simulando a comunicação com dispositivos IoT/sensores, com foco em boas práticas de observabilidade e validação de requisições.
2. **Lab 2 (CI/CD Automatizado):** Barreira de integração contínua implementada via **GitHub Actions** que executa testes unitários automatizados (`pytest`) a cada *push* na branch `main`, garantindo que códigos com erro não avancem no fluxo de implantação.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework Web:** Flask
* **Framework de Testes:** Pytest
* **Automação & CI/CD:** GitHub Actions
* **Ferramenta de Validação HTTP:** `curl` (terminal)
* **Ambiente de Execução:** Cloud Shell / Google Colab
* **Controle de Versão:** Git & GitHub

---

## 📂 Estrutura do Repositório

```text
├── .github/
│   └── workflows/
│       └── ci.yml       # Pipeline de Integração Contínua no GitHub Actions
├── .gitignore           # Regras para ignorar ambientes virtuais e arquivos temporários
├── README.md            # Documentação completa do repositório
├── app.py               # Código-fonte principal da API Flask
├── test_app.py          # Suíte de testes unitários automatizados (pytest)
└── saida_curl_bruta.txt # Evidência textual dos comandos curl -v
```
