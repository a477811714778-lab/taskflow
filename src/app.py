# src/app.py
# Aplicação principal do TaskFlow — Sistema de Gerenciamento de Tarefas
# TechFlow Solutions | Disciplina: Engenharia de Software — UniFECAF

from flask import Flask
from routes import tarefas_bp

# Inicialização da aplicação Flask
app = Flask(__name__)

# Registro do blueprint de tarefas
app.register_blueprint(tarefas_bp)

if __name__ == '__main__':
    # Executa o servidor em modo debug para desenvolvimento
    app.run(debug=True, port=5000)
