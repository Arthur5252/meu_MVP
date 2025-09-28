from flask import Flask, send_from_directory
from config import Config
from extensions import db, cors
import os

def create_app():
    # O static_folder agora aponta para a raiz da pasta static
    static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
    app = Flask(__name__, static_folder=static_dir)
    
    app.config.from_object(Config)

    # Inicializa extensões
    db.init_app(app)
    cors.init_app(app, resources={r"/*": {"origins": "*"}})

    # Rota para servir o arquivo swagger.json
    @app.route('/swagger.json')
    def swagger_spec():
        return send_from_directory(app.static_folder, 'swagger.json')

    # Rota para servir a página principal do Swagger UI
    @app.route('/apidocs/')
    def swagger_ui_index():
        return send_from_directory(os.path.join(app.static_folder, 'swagger-ui'), 'index.html')

    # Rota para servir QUALQUER outro arquivo estático do Swagger UI (CSS, JS, etc.)
    @app.route('/apidocs/<path:filename>')
    def swagger_ui_static(filename):
        return send_from_directory(os.path.join(app.static_folder, 'swagger-ui'), filename)

    # Importa modelos
    from models import Categoria, Despesa

    # Importa e registra rotas da API
    from routes.despesas import despesas_bp
    from routes.categorias import categorias_bp
    app.register_blueprint(despesas_bp, url_prefix="/despesas")
    app.register_blueprint(categorias_bp, url_prefix="/categorias")

    # Cria tabelas
    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)