# src/routes.py
# Definição das rotas (endpoints) da API REST do TaskFlow
# Utiliza Flask Blueprint para organização modular

from flask import Blueprint, jsonify, request
import models

# Blueprint para agrupar todas as rotas relacionadas a tarefas
tarefas_bp = Blueprint("tarefas", __name__)


@tarefas_bp.route("/tarefas", methods=["GET"])
def get_tarefas():
    """
    Lista todas as tarefas cadastradas.
    GET /tarefas
    """
    tarefas = models.listar_tarefas()
    return jsonify({"tarefas": tarefas, "total": len(tarefas)}), 200


@tarefas_bp.route("/tarefas/<int:tarefa_id>", methods=["GET"])
def get_tarefa(tarefa_id):
    """
    Retorna uma tarefa específica pelo ID.
    GET /tarefas/<id>
    """
    tarefa = models.buscar_tarefa_por_id(tarefa_id)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada."}), 404
    return jsonify(tarefa), 200


@tarefas_bp.route("/tarefas", methods=["POST"])
def criar_tarefa():
    """
    Cria uma nova tarefa.
    POST /tarefas
    Body JSON: { titulo, descricao, prioridade, status?, responsavel? }
    """
    dados = request.get_json()

    # Verificação dos campos obrigatórios
    if not dados or "titulo" not in dados or "prioridade" not in dados:
        return jsonify({"erro": "Campos obrigatórios: titulo, prioridade"}), 400

    try:
        tarefa = models.criar_tarefa(
            titulo=dados.get("titulo", ""),
            descricao=dados.get("descricao", ""),
            prioridade=dados.get("prioridade", ""),
            status=dados.get("status", "A Fazer"),
            responsavel=dados.get("responsavel", "")
        )
        return jsonify(tarefa), 201

    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@tarefas_bp.route("/tarefas/<int:tarefa_id>", methods=["PUT"])
def atualizar_tarefa(tarefa_id):
    """
    Atualiza os dados de uma tarefa existente.
    PUT /tarefas/<id>
    Body JSON: campos a atualizar
    """
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Nenhum dado enviado para atualização."}), 400

    try:
        tarefa = models.atualizar_tarefa(tarefa_id, dados)
        if tarefa is None:
            return jsonify({"erro": "Tarefa não encontrada."}), 404
        return jsonify(tarefa), 200

    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@tarefas_bp.route("/tarefas/<int:tarefa_id>", methods=["DELETE"])
def deletar_tarefa(tarefa_id):
    """
    Remove uma tarefa pelo ID.
    DELETE /tarefas/<id>
    """
    removida = models.deletar_tarefa(tarefa_id)
    if not removida:
        return jsonify({"erro": "Tarefa não encontrada."}), 404
    return jsonify({"mensagem": f"Tarefa {tarefa_id} removida com sucesso."}), 200


@tarefas_bp.route("/tarefas/responsavel/<string:nome>", methods=["GET"])
def tarefas_por_responsavel(nome):
    """
    Filtra tarefas pelo nome do responsável (adicionado na mudança de escopo).
    GET /tarefas/responsavel/<nome>
    """
    tarefas = models.buscar_por_responsavel(nome)
    return jsonify({"responsavel": nome, "tarefas": tarefas, "total": len(tarefas)}), 200
