# tests/test_tarefas.py
# Testes automatizados do TaskFlow usando Pytest
# Cobrem todas as operações CRUD e a filtragem por responsável

import sys
import os

# Garante que o diretório src seja encontrado pelo Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
import models


# ──────────────────────────────────────────────
# FIXTURE: reinicia o banco antes de cada teste
# ──────────────────────────────────────────────

@pytest.fixture(autouse=True)
def resetar():
    """Garante isolamento entre testes limpando o banco de dados em memória."""
    models.resetar_banco()
    yield
    models.resetar_banco()


# ──────────────────────────────────────────────
# TESTES: Criação de tarefas (CREATE)
# ──────────────────────────────────────────────

def test_criar_tarefa_valida():
    """Deve criar uma tarefa com todos os campos válidos."""
    tarefa = models.criar_tarefa(
        titulo="Implementar login",
        descricao="Criar tela de autenticação",
        prioridade="Alta"
    )
    assert tarefa["id"] == 1
    assert tarefa["titulo"] == "Implementar login"
    assert tarefa["status"] == "A Fazer"
    assert tarefa["prioridade"] == "Alta"


def test_criar_tarefa_titulo_vazio():
    """Deve lançar ValueError ao tentar criar tarefa sem título."""
    with pytest.raises(ValueError, match="título"):
        models.criar_tarefa(titulo="", descricao="Desc", prioridade="Baixa")


def test_criar_tarefa_status_invalido():
    """Deve lançar ValueError ao informar status não permitido."""
    with pytest.raises(ValueError, match="Status"):
        models.criar_tarefa(titulo="Teste", descricao="", prioridade="Alta", status="Pendente")


def test_criar_tarefa_prioridade_invalida():
    """Deve lançar ValueError ao informar prioridade não permitida."""
    with pytest.raises(ValueError, match="Prioridade"):
        models.criar_tarefa(titulo="Teste", descricao="", prioridade="Urgente")


def test_criar_tarefa_com_responsavel():
    """Deve criar tarefa com campo responsável preenchido (mudança de escopo)."""
    tarefa = models.criar_tarefa(
        titulo="Revisar sprint",
        descricao="",
        prioridade="Média",
        responsavel="Ana Silva"
    )
    assert tarefa["responsavel"] == "Ana Silva"


# ──────────────────────────────────────────────
# TESTES: Leitura de tarefas (READ)
# ──────────────────────────────────────────────

def test_listar_tarefas_vazio():
    """Deve retornar lista vazia quando não há tarefas."""
    assert models.listar_tarefas() == []


def test_listar_tarefas_com_dados():
    """Deve retornar todas as tarefas cadastradas."""
    models.criar_tarefa("T1", "", "Alta")
    models.criar_tarefa("T2", "", "Baixa")
    tarefas = models.listar_tarefas()
    assert len(tarefas) == 2


def test_buscar_tarefa_por_id_existente():
    """Deve retornar a tarefa correta para um ID válido."""
    models.criar_tarefa("Tarefa X", "Desc", "Média")
    tarefa = models.buscar_tarefa_por_id(1)
    assert tarefa is not None
    assert tarefa["titulo"] == "Tarefa X"


def test_buscar_tarefa_por_id_inexistente():
    """Deve retornar None para ID que não existe."""
    resultado = models.buscar_tarefa_por_id(999)
    assert resultado is None


# ──────────────────────────────────────────────
# TESTES: Atualização de tarefas (UPDATE)
# ──────────────────────────────────────────────

def test_atualizar_tarefa_status():
    """Deve atualizar o status de uma tarefa existente."""
    models.criar_tarefa("Deploy", "", "Alta")
    tarefa = models.atualizar_tarefa(1, {"status": "Em Progresso"})
    assert tarefa["status"] == "Em Progresso"


def test_atualizar_tarefa_responsavel():
    """Deve atualizar o responsável da tarefa."""
    models.criar_tarefa("Revisão", "", "Baixa")
    tarefa = models.atualizar_tarefa(1, {"responsavel": "Carlos Souza"})
    assert tarefa["responsavel"] == "Carlos Souza"


def test_atualizar_tarefa_inexistente():
    """Deve retornar None ao tentar atualizar tarefa que não existe."""
    resultado = models.atualizar_tarefa(999, {"status": "Concluído"})
    assert resultado is None


def test_atualizar_tarefa_status_invalido():
    """Deve lançar ValueError ao atualizar com status inválido."""
    models.criar_tarefa("Teste", "", "Alta")
    with pytest.raises(ValueError, match="Status"):
        models.atualizar_tarefa(1, {"status": "Cancelado"})


# ──────────────────────────────────────────────
# TESTES: Remoção de tarefas (DELETE)
# ──────────────────────────────────────────────

def test_deletar_tarefa_existente():
    """Deve remover uma tarefa existente e retornar True."""
    models.criar_tarefa("Remover esta", "", "Baixa")
    resultado = models.deletar_tarefa(1)
    assert resultado is True
    assert models.buscar_tarefa_por_id(1) is None


def test_deletar_tarefa_inexistente():
    """Deve retornar False ao tentar deletar tarefa que não existe."""
    resultado = models.deletar_tarefa(999)
    assert resultado is False


# ──────────────────────────────────────────────
# TESTES: Filtragem por responsável (MUDANÇA DE ESCOPO)
# ──────────────────────────────────────────────

def test_buscar_por_responsavel_com_resultado():
    """Deve retornar apenas as tarefas do responsável informado."""
    models.criar_tarefa("T1", "", "Alta", responsavel="Maria")
    models.criar_tarefa("T2", "", "Baixa", responsavel="João")
    models.criar_tarefa("T3", "", "Média", responsavel="Maria")

    resultado = models.buscar_por_responsavel("Maria")
    assert len(resultado) == 2
    for t in resultado:
        assert t["responsavel"].lower() == "maria"


def test_buscar_por_responsavel_sem_resultado():
    """Deve retornar lista vazia para responsável inexistente."""
    models.criar_tarefa("T1", "", "Alta", responsavel="Ana")
    resultado = models.buscar_por_responsavel("Inexistente")
    assert resultado == []


def test_buscar_por_responsavel_case_insensitive():
    """A busca por responsável deve ser insensível a maiúsculas/minúsculas."""
    models.criar_tarefa("T1", "", "Alta", responsavel="ana silva")
    resultado = models.buscar_por_responsavel("ANA SILVA")
    assert len(resultado) == 1
