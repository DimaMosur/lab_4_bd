from flask import jsonify, request
from app.auth.service.user_service import UserService


class UserController:
    """Контролер для обробки HTTP запитів щодо користувачів"""

    @staticmethod
    def get_all_users():
        """GET /api/users - Отримати всіх користувачів"""
        try:
            users = UserService.get_all_users()
            return jsonify({
                'success': True,
                'data': users,
                'count': len(users)
            }), 200
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

    @staticmethod
    def get_user(user_id):
        """GET /api/users/<id> - Отримати користувача за ID"""
        try:
            user = UserService.get_user(user_id)

            if user:
                return jsonify({
                    'success': True,
                    'data': user
                }), 200
            else:
                return jsonify({
                    'success': False,
                    'error': 'Користувача не знайдено'
                }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

    @staticmethod
    def create_user():
        """POST /api/users - Створити нового користувача"""
        try:
            data = request.get_json()

            if not data:
                return jsonify({
                    'success': False,
                    'error': 'Не надано даних'
                }), 400

            result, success = UserService.create_user(data)

            if success:
                return jsonify({
                    'success': True,
                    'data': result
                }), 201
            else:
                return jsonify({
                    'success': False,
                    'error': result.get('error')
                }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

    @staticmethod
    def update_user(user_id):
        """PUT /api/users/<id> - Оновити користувача"""
        try:
            data = request.get_json()

            if not data:
                return jsonify({
                    'success': False,
                    'error': 'Не надано даних'
                }), 400

            result, success = UserService.update_user(user_id, data)

            if success:
                return jsonify({
                    'success': True,
                    'data': result
                }), 200
            else:
                return jsonify({
                    'success': False,
                    'error': result.get('error')
                }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

    @staticmethod
    def delete_user(user_id):
        """DELETE /api/users/<id> - Видалити користувача"""
        try:
            result, success = UserService.delete_user(user_id)

            if success:
                return jsonify({
                    'success': True,
                    'data': result
                }), 200
            else:
                return jsonify({
                    'success': False,
                    'error': result.get('error')
                }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

    @staticmethod
    def get_users_by_city(city):
        """GET /api/users/city/<city> - Отримати користувачів за містом"""
        try:
            users = UserService.get_users_by_city(city)

            return jsonify({
                'success': True,
                'data': users,
                'count': len(users),
                'city': city
            }), 200
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500