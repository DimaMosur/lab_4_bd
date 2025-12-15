from app.auth.dao.user_dao import UserDAO


class UserService:
    """Сервіс для бізнес-логіки роботи з користувачами"""

    @staticmethod
    def get_all_users():
        """Отримати список всіх користувачів"""
        users = UserDAO.get_all_users()
        return [user.to_dict() for user in users]

    @staticmethod
    def get_user(user_id):
        """Отримати користувача за ID"""
        user = UserDAO.get_user_by_id(user_id)
        if user:
            return user.to_dict()
        return None

    @staticmethod
    def create_user(user_data):
        """Створити нового користувача з валідацією"""
        # Валідація даних
        if not user_data.get('full_name'):
            return {'error': "Ім'я користувача обов'язкове"}, False

        if not user_data.get('email'):
            return {'error': 'Email обов\'язковий'}, False

        # Перевірка формату email (базова)
        if '@' not in user_data['email']:
            return {'error': 'Невірний формат email'}, False

        # Створення користувача
        user_id = UserDAO.create_user(user_data)

        if user_id:
            return {'user_id': user_id, 'message': 'Користувача успішно створено'}, True
        else:
            return {'error': 'Помилка при створенні користувача'}, False

    @staticmethod
    def update_user(user_id, user_data):
        """Оновити дані користувача"""
        # Перевірка існування користувача
        existing_user = UserDAO.get_user_by_id(user_id)
        if not existing_user:
            return {'error': 'Користувача не знайдено'}, False

        # Валідація даних
        if not user_data.get('full_name'):
            return {'error': "Ім'я користувача обов'язкове"}, False

        if not user_data.get('email'):
            return {'error': 'Email обов\'язковий'}, False

        # Оновлення
        success = UserDAO.update_user(user_id, user_data)

        if success:
            return {'message': 'Користувача успішно оновлено'}, True
        else:
            return {'error': 'Помилка при оновленні користувача'}, False

    @staticmethod
    def delete_user(user_id):
        """Видалити користувача"""
        # Перевірка існування користувача
        existing_user = UserDAO.get_user_by_id(user_id)
        if not existing_user:
            return {'error': 'Користувача не знайдено'}, False

        # Видалення
        success = UserDAO.delete_user(user_id)

        if success:
            return {'message': 'Користувача успішно видалено'}, True
        else:
            return {'error': 'Помилка при видаленні користувача'}, False

    @staticmethod
    def get_users_by_city(city):
        """Отримати користувачів за містом"""
        if not city:
            return {'error': 'Назва міста обов\'язкова'}, False

        users = UserDAO.get_users_by_city(city)
        return [user.to_dict() for user in users]