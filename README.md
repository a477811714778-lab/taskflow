# 📋 TaskFlow — Sistema de Gerenciamento de Tarefas

> Projeto desenvolvido para a disciplina de Engenharia de Software — UniFECAF  
> Empresa fictícia: **TechFlow Solutions** | Cliente: startup de logística

---

## 🎯 Objetivo

Desenvolver um sistema web de gerenciamento de tarefas que permita:
- Acompanhar o fluxo de trabalho em tempo real
- Priorizar tarefas críticas
- Monitorar o desempenho da equipe

---

## 📦 Escopo Inicial

O sistema contempla as seguintes funcionalidades:

1. **CRUD de Tarefas** — Criar, listar, atualizar e excluir tarefas
2. **Priorização** — Níveis de prioridade: Alta, Média, Baixa
3. **Status do fluxo** — A Fazer, Em Progresso, Concluído
4. **API REST** — Endpoints para consumo por qualquer frontend

---

## 🔄 Mudança de Escopo

**Motivo:** Durante o desenvolvimento, o cliente (startup de logística) identificou a necessidade de associar tarefas a responsáveis específicos da equipe, permitindo rastreabilidade individual de desempenho.

**Alteração realizada:** Adição do campo `responsavel` no modelo de Tarefa e novo endpoint `GET /tarefas/responsavel/<nome>` para filtragem por colaborador.

Esta mudança foi incorporada ao Kanban com um novo card na coluna "To Do" → "In Progress" → "Done".

---

## 🛠️ Metodologia

**Scrum + Kanban (híbrido)**

- Sprints semanais de planejamento e revisão
- Quadro Kanban no GitHub Projects com colunas: **To Do**, **In Progress**, **Done**
- Commits semânticos seguindo a convenção: `feat:`, `fix:`, `test:`, `docs:`, `chore:`

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.10+
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/taskflow.git
cd taskflow

# Instale as dependências
pip install -r requirements.txt

# Execute a aplicação
python src/app.py
```

A API estará disponível em `http://localhost:5000`

### Endpoints disponíveis

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/tarefas` | Lista todas as tarefas |
| POST | `/tarefas` | Cria nova tarefa |
| PUT | `/tarefas/<id>` | Atualiza tarefa existente |
| DELETE | `/tarefas/<id>` | Remove tarefa |
| GET | `/tarefas/responsavel/<nome>` | Filtra por responsável *(escopo alterado)* |

---

## 🧪 Testes Automatizados

```bash
# Execute os testes
pytest tests/ -v
```

Os testes cobrem: criação, leitura, atualização, exclusão e filtragem por responsável.

---

## ⚙️ CI/CD — GitHub Actions

O pipeline configurado em `.github/workflows/ci.yml` executa automaticamente a cada push:
1. Instalação das dependências
2. Execução dos testes com Pytest
3. Validação da cobertura de código

---

## 📁 Estrutura de Diretórios

```
taskflow/
├── src/
│   ├── app.py          # Aplicação principal Flask
│   ├── models.py       # Modelos de dados
│   └── routes.py       # Definição das rotas
├── tests/
│   └── test_tarefas.py # Testes unitários
├── docs/
│   └── diagramas/      # Diagramas UML
├── .github/
│   └── workflows/
│       └── ci.yml      # Pipeline GitHub Actions
├── requirements.txt
└── README.md
```

---

## 👨‍💻 Desenvolvido por

**TechFlow Solutions** — Disciplina de Engenharia de Software, UniFECAF
