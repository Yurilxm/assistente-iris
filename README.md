# 🧠 Iris - Assistente Virtual de Notícias com IA

O Iris é um assistente virtual simples desenvolvido em Python que simula um sistema editorial baseado em inteligência artificial.

Ele utiliza uma base de conhecimento estruturada em notícias e responde perguntas classificando intenções por categoria.

---

## 🚀 Funcionalidades

- Interpretação de perguntas por categoria (Tecnologia, Economia, Esportes)
- Base de conhecimento em Markdown
- Respostas estruturadas e organizadas
- Simulação de assistente editorial
- Fallback inteligente quando não encontra informações

---

## 🧱 Estrutura do Projeto

```
assistente-iris/
│
├── data/
│   └── noticias.md
│
├── src/
│   ├── iris.py
│   └── knowledge_loader.py
│
├── docs/
│   ├── agente.md
│   ├── prompts.md
│   ├── metricas.md
│   └── pitch.md
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🧠 Como funciona

1. Usuário faz uma pergunta
2. O sistema identifica a categoria
3. Busca informações na base de conhecimento
4. Retorna uma resposta organizada

---

## 🎯 Objetivo do projeto

Demonstrar como sistemas simples de IA podem simular assistentes inteligentes utilizando:

- Regras de decisão
- Base de conhecimento estruturada
- Processamento de linguagem simples

---

## 🛠️ Tecnologias

- Python
- Estrutura de dados em Markdown

---

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd assistente-iris
```

### 2. Executar o projeto

```bash
python main.py
```