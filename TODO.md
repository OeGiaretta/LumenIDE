# ✅ Lumen IDE – Plano de Desenvolvimento

> **Lumen IDE** é um editor de código moderno e inteligente, escrito em Python, com foco em fluidez, extensibilidade e visualização interativa das relações entre classes e funções.

---

## 🚀 Fase 1 – Fundamentos e Estrutura
### 🎯 Objetivo: Montar a base do projeto e arquitetura inicial

- [x] Criar estrutura de pastas e arquivos principais (`setup_lumen_structure.bat`)
- [x] Criar documentação inicial (`README.md`, `ARCHITECTURE.md`, `TODO.md`)
- [x] Configurar ambiente virtual (venv)
- [X] Criar `requirements.txt` com dependências iniciais
- [X] Implementar `main.py` com inicialização básica da aplicação
- [ ] Criar `AppManager` para gerenciar o ciclo de vida do app
- [ ] Configurar logging e sistema de eventos internos

---

## 🧠 Fase 2 – Interface Gráfica (UI)
### 🎯 Objetivo: Desenvolver uma interface fluida e moderna com PyQt6

- [ ] Criar janela principal (`MainWindow`)
- [ ] Implementar sistema de temas claro/escuro (`ThemeManager`)
- [ ] Adicionar barra de ferramentas redonda e moderna
- [ ] Implementar sistema de abas para múltiplos arquivos
- [ ] Adicionar painel lateral de navegação (explorer)
- [ ] Implementar status bar com informações do arquivo aberto
- [ ] Criar ícones customizados e tema visual próprio

---

## 🧩 Fase 3 – Editor de Código
### 🎯 Objetivo: Criar um editor funcional com recursos inteligentes

- [ ] Implementar componente de edição (`CodeEditor`) com PyQt6 QPlainTextEdit
- [ ] Adicionar destaque de sintaxe para Python
- [ ] Implementar numeração de linhas
- [ ] Criar recurso de autocompletar básico (`Autocomplete`)
- [ ] Adicionar auto-indentação e coloração de pares (chaves, parênteses)
- [ ] Suporte para abrir/salvar arquivos
- [ ] Adicionar sistema de "recent files"

---

## 🧠 Fase 4 – Visualizador de Relações (Class & Function Map)
### 🎯 Objetivo: Visualizar relações entre classes e funções no código

- [ ] Criar módulo `visualizer`
- [ ] Implementar analisador estático de código (AST parser)
- [ ] Gerar grafo de dependências entre classes e funções
- [ ] Exibir grafo interativo no painel direito (usando PyQtGraph ou Graphviz)
- [ ] Permitir zoom, foco e clique em elementos do grafo
- [ ] Integração com o editor: clicar em uma classe → destacar no código

---

## ⚙️ Fase 5 – Sistema de Extensões
### 🎯 Objetivo: Permitir que usuários adicionem novas funcionalidades

- [ ] Criar `ExtensionManager`
- [ ] Definir API simples para criação de plugins (carregamento dinâmico)
- [ ] Implementar sistema de registro e ativação de extensões
- [ ] Criar exemplos de extensões (ex: snippets, lint, color picker)
- [ ] Adicionar painel de gerenciamento de extensões

---

## 💬 Fase 6 – Terminal Integrado
### 🎯 Objetivo: Executar comandos dentro do IDE

- [ ] Criar componente `TerminalWidget`
- [ ] Integrar terminal com o ambiente do sistema (bash/powershell)
- [ ] Permitir rodar comandos diretamente da IDE
- [ ] Adicionar histórico de comandos
- [ ] Suporte a múltiplas abas de terminal

---

## ⚙️ Fase 7 – Configurações e Preferências
### 🎯 Objetivo: Criar sistema de configuração persistente

- [ ] Implementar `ConfigManager` com JSON/YAML
- [ ] Criar tela de configurações (atalhos, temas, comportamento)
- [ ] Permitir personalizar fontes e cores
- [ ] Adicionar sistema de atalhos globais

---

## 📦 Fase 8 – Estabilidade, Performance e Release
### 🎯 Objetivo: Otimizar e empacotar o Lumen IDE

- [ ] Revisar desempenho do editor (lazy load, async I/O)
- [ ] Adicionar testes unitários
- [ ] Configurar CI/CD básico (GitHub Actions)
- [ ] Criar instalador (PyInstaller ou Briefcase)
- [ ] Testar em Windows, Linux e macOS
- [ ] Publicar versão Alpha

---

## 🌟 Fase 9 – Recursos Futuramente Planejados
- [ ] Suporte a múltiplas linguagens (JS, C++, Java)
- [ ] Controle de versão embutido (Git Integration)
- [ ] IA assistiva para autocompletar e refatorar código
- [ ] Colaboração em tempo real (modo “pair programming”)
- [ ] Integração com repositórios (GitHub, GitLab)

---

## 🧭 Progresso Geral

| Fase | Descrição | Status |
|------|------------|--------|
| 1 | Fundamentos e Estrutura | 🟢 Em progresso |
| 2 | Interface Gráfica | ⚪ A iniciar |
| 3 | Editor de Código | ⚪ A iniciar |
| 4 | Visualizador de Relações | ⚪ A iniciar |
| 5 | Sistema de Extensões | ⚪ A iniciar |
| 6 | Terminal Integrado | ⚪ A iniciar |
| 7 | Configurações e Preferências | ⚪ A iniciar |
| 8 | Release e Otimização | ⚪ A iniciar |

---

### ✨ Meta final
Criar o **Lumen IDE**:  
Um ambiente de desenvolvimento moderno, inteligente e visual —  
que une **design, clareza e compreensão profunda do código**.
