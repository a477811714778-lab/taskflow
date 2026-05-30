# src/models.py
# Modelos de dados do TaskFlow
# Define a estrutura de uma Tarefa e seu armazenamento em memória

from datetime import datetime

# Banco de dados em memória (lista de dicionários)
_tarefas = []
_proximo_id = 1

# Status válidos para uma tarefa
STATUS_VALIDOS = ["A Fazer", "Em Progresso", "Concluído"]

# Prioridades válidas para uma tarefa
PRIORIDADES_VALIDAS = ["Alta", "Média", "Baixa"]


def criar_tarefa(titulo: str, descricao: str, prioridade: str,
                 status: str = "A Fazer", responsavel: str = "") -> dict:
    """
    Cria uma nova tarefa e a armazena na lista.

    Args:
        titulo: Título da tarefa (obrigatório)
        descricao: Descrição detalhada da tarefa
        prioridade: Nível de prioridade — Alta, Média ou Baixa
        status: Status inicial (padrão: 'A Fazer')
        responsavel: Nome do responsável pela tarefa (campo adicionado na mudança de escopo)

    Returns:
        Dicionário com os dados da tarefa criada.

    Raises:
        ValueError: Se status ou prioridade forem inválidos, ou se o título estiver vazio.
    """
    global _proximo_id

    # Validações de entrada
    if not titulo or not titulo.strip():
        raise ValueError("O título da tarefa não pode ser vazio.")

    if status not in STATUS_VALIDOS:
        raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")

    if prioridade not in PRIORIDADES_VALIDAS:
        raise ValueError(f"Prioridade inválida. Use: {PRIORIDADES_VALIDAS}")

    # Criação do objeto tarefa
    tarefa = {
        "id": _proximo_id,
        "titulo": titulo.strip(),
        "descricao": descricao.strip() if descricao else "",
        "prioridade": prioridade,
        "status": status,
        "responsavel": responsavel.strip() if responsavel else "",
        "criado_em": datetime.now().isoformat(),
        "atualizado_em": datetime.now().isoformat()
    }

    _tarefas.append(tarefa)
    _proximo_id += 1
    return tarefa


def listar_tarefas() -> list:
    """Retorna todas as tarefas cadastradas."""
    return list(_tarefas)


def buscar_tarefa_por_id(tarefa_id: int) -> dict | None:
    """
    Busca uma tarefa pelo seu ID.

    Args:
        tarefa_id: Identificador único da tarefa.

    Returns:
        Dicionário com dados da tarefa ou None se não encontrada.
    """
    for tarefa in _tarefas:
        if tarefa["id"] == tarefa_id:
            return tarefa
    return None


def atualizar_tarefa(tarefa_id: int, dados: dict) -> dict | None:
    """
    Atualiza os campos de uma tarefa existente.

    Args:
        tarefa_id: ID da tarefa a ser atualizada.
        dados: Dicionário com os campos a alterar.

    Returns:
        Tarefa atualizada ou None se não encontrada.
    """
    tarefa = buscar_tarefa_por_id(tarefa_id)
    if tarefa is None:
        return None

    # Validações antes de aplicar as mudanças
    if "status" in dados and dados["status"] not in STATUS_VALIDOS:
        raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")

    if "prioridade" in dados and dados["prioridade"] not in PRIORIDADES_VALIDAS:
        raise ValueError(f"Prioridade inválida. Use: {PRIORIDADES_VALIDAS}")

    if "titulo" in dados and not dados["titulo"].strip():
        raise ValueError("O título não pode ser vazio.")

    # Campos permitidos para atualização
    campos_editaveis = ["titulo", "descricao", "prioridade", "status", "responsavel"]
    for campo in campos_editaveis:
        if campo in dados:
            tarefa[campo] = dados[campo].strip() if isinstance(dados[campo], str) else dados[campo]

    tarefa["atualizado_em"] = datetime.now().isoformat()
    return tarefa


def deletar_tarefa(tarefa_id: int) -> bool:
    """
    Remove uma tarefa da lista.

    Args:
        tarefa_id: ID da tarefa a ser removida.

    Returns:
        True se removida com sucesso, False se não encontrada.
    """
    global _tarefas
    tamanho_antes = len(_tarefas)
    _tarefas = [t for t in _tarefas if t["id"] != tarefa_id]
    return len(_tarefas) < tamanho_antes


def buscar_por_responsavel(nome_responsavel: str) -> list:
    """
    Filtra tarefas por responsável (funcionalidade adicionada na mudança de escopo).

    Args:
        nome_responsavel: Nome do responsável para filtrar.

    Returns:
        Lista de tarefas associadas ao responsável informado.
    """
    nome = nome_responsavel.strip().lower()
    return [t for t in _tarefas if t.get("responsavel", "").lower() == nome]


def resetar_banco() -> None:
    """Limpa todas as tarefas — usado exclusivamente nos testes."""
    global _tarefas, _proximo_id
    _tarefas = []
    _proximo_id = 1
