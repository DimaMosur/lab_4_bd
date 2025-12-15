from flask import Blueprint

# Створення Blueprint для маршрутів користувачів
user_bp = Blueprint('users', __name__, url_prefix='/api/users')

# Імпортуємо контролер після створення Blueprint
from app.auth.controller.user_controller import UserController

# Реєстрація маршрутів
@user_bp.route('/', methods=['GET'])
def get_all_users():
    return UserController.get_all_users()

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return UserController.get_user(user_id)

@user_bp.route('/', methods=['POST'])
def create_user():
    return UserController.create_user()

@user_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    return UserController.update_user(user_id)

@user_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    return UserController.delete_user(user_id)

@user_bp.route('/city/<string:city>', methods=['GET'])
def get_users_by_city(city):
    return UserController.get_users_by_city(city)