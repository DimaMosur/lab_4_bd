from flask import Flask, jsonify
import yaml
import os


def create_app():
    """Фабрика додатку Flask"""
    app = Flask(__name__)

    # Завантаження конфігурації
    config_path = os.path.join(os.path.dirname(__file__), 'config', 'app.yml')
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.safe_load(file)

    app.config['SECRET_KEY'] = config['flask']['secret_key']
    app.config['DEBUG'] = config['flask']['debug']

    # Головна сторінка
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Airbnb API - Backend Project',
            'version': '1.0',
            'endpoints': {
                'users': '/api/users',
                'user_by_id': '/api/users/<id>',
                'users_by_city': '/api/users/city/<city>'
            }
        })

    # Реєстрація Blueprint'ів (в кінці, після створення app)
    with app.app_context():
        from app.auth.route.user_routes import user_bp
        app.register_blueprint(user_bp)

    return app