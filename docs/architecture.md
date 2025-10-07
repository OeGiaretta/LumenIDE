# 🏗️ Arquitetura do Projeto – Lumen IDE

## 🌟 Visão Geral

**Lumen IDE** é um editor de código moderno, inteligente e fluido, projetado para oferecer uma experiência de desenvolvimento intuitiva e poderosa.  
Construído em **Python**, seu núcleo combina **modularidade, performance e extensibilidade**, permitindo integração de IA, personalização visual e uma ferramenta exclusiva:

> **Visualização interativa das relações entre classes e funções.**

---

## 🧩 Estrutura de Diretórios

```

LumenIDE/
├── src/
│   ├── main.py
│   ├── core/
│   │   ├── app_manager.py
│   │   ├── file_manager.py
│   ├── ui/
│   │   ├── main_window.py
│   │   ├── theme_manager.py
│   ├── editor/
│   │   ├── code_editor.py
│   │   ├── autocomplete.py
│   ├── extensions/
│   │   ├── extension_manager.py
│   ├── visualizer/
│   │   ├── class_relation_view.py
│   ├── terminal/
│   │   ├── terminal_widget.py
│   ├── settings/
│   │   ├── config_manager.py
│   ├── utils/
│   │   ├── helpers.py
├── tests/
├── docs/
├── assets/
│   ├── icons/
│   ├── themes/
└── README.md

```

---

## ⚙️ Núcleo do Sistema (`src/core/`)

Gerencia o **ciclo de vida da aplicação**, **arquivos** e **recursos principais**.

- `app_manager.py` → controla inicialização, módulos e estado global.  
- `file_manager.py` → manipula arquivos e projetos (abrir, salvar, detectar linguagem, etc).

---

## 🪟 Interface (`src/ui/`)

Responsável pela **interface visual**, **temas** e **componentes gráficos**.

- `main_window.py` → estrutura principal da janela (menu, abas, layout).  
- `theme_manager.py` → gerencia temas claros/escuros e personalização visual.

---

## ✍️ Editor de Código (`src/editor/`)

Onde ocorre a **edição real do código** — o coração do IDE.

- `code_editor.py` → área de edição com syntax highlighting, numeração de linhas e autoidentação.  
- `autocomplete.py` → fornece sugestões de código e integração com LSP (Language Server Protocol).

---

## 🔌 Extensões (`src/extensions/`)

Permite adicionar funcionalidades externas ao Lumen IDE.

- `extension_manager.py` → registra, carrega e gerencia extensões (plugins em Python).

> O sistema de extensões é modular e poderá incluir IA, análise estática e integração com frameworks externos.

---

## 🔍 Visualizador de Estruturas (`src/visualizer/`)

Módulo inovador do Lumen IDE:

- `class_relation_view.py` → gera um **mapa interativo** mostrando relações entre **classes, funções e módulos**.  
  - Leitura estática do código Python (via AST).  
  - Visualização com **nós e conexões dinâmicas**.  
  - Possibilidade de navegar entre entidades clicando no grafo.

---

## 💻 Terminal Integrado (`src/terminal/`)

Executa comandos dentro do próprio IDE.

- `terminal_widget.py` → integra um terminal shell embutido (via `subprocess` ou `pty`).

---

## ⚙️ Configurações e Utilitários

### `src/settings/`
- `config_manager.py` → lê e grava preferências do usuário (tema, atalhos, layout, IA, etc).

### `src/utils/`
- `helpers.py` → funções auxiliares para logs, conversões e gerenciamento de caminhos.

---

## 🧠 Tecnologias-Chave

| Área | Tecnologia |
|------|-------------|
| Linguagem base | Python 3.12+ |
| GUI | PyQt6 (ou Qt for Python) |
| Visualização de relações | Graphviz, NetworkX ou PyVis |
| Autocomplete | LSP (Language Server Protocol) + Jedi |
| Tema e ícones | JSON + SVG |
| Sistema de extensões | Plugin loader via `importlib` |

---

## 🔮 Futuras Integrações

- 🔹 **IA assistiva** (sugestões contextuais e refatoração inteligente)  
- 🔹 **Análise estática e refatoração automática**  
- 🔹 **Suporte multi-linguagem via LSP**  
- 🔹 **Debugging visual integrado**  
- 🔹 **Sincronização de configurações na nuvem**

---

## 🧭 Fluxo Geral de Execução

```

main.py
└── app_manager inicia aplicação
├── carrega configurações
├── inicializa janela principal (UI)
├── conecta editor + terminal + visualizador
├── carrega extensões
└── executa loop principal

```

---

## ✨ Conceito Central

> O Lumen IDE nasce da ideia de **iluminar a estrutura do código**.  
> Ele não é apenas um editor, mas um **ambiente de compreensão** — onde o desenvolvedor **vê as conexões**, **sente o fluxo** e **domina a lógica** por trás do que escreve.
```
