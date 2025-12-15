from app.utils.db_utils import get_db_connection
from app.auth.domain.user import User
from mysql.connector import Error


class UserDAO:
    """DAO для роботи з таблицею users"""

    @staticmethod
    def get_all_users():
        """Отримати всіх користувачів"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT u.*, GROUP_CONCAT(r.role_name) as roles
                FROM users u
                LEFT JOIN user_roles ur ON u.user_id = ur.user_id
                LEFT JOIN roles r ON ur.role_id = r.role_id
                GROUP BY u.user_id
            """

            cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()

            users = []
            for row in results:
                user_data = dict(row)
                if user_data['roles']:
                    user_data['roles'] = user_data['roles'].split(',')
                else:
                    user_data['roles'] = []
                # Перетворення datetime в string для JSON
                if user_data.get('created_at'):
                    user_data['created_at'] = user_data['created_at'].isoformat()
                users.append(User.from_dict(user_data))

            return users
        except Error as e:
            print(f"Помилка при отриманні користувачів: {e}")
            return []

    @staticmethod
    def get_user_by_id(user_id):
        """Отримати користувача за ID"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT u.*, GROUP_CONCAT(r.role_name) as roles
                FROM users u
                LEFT JOIN user_roles ur ON u.user_id = ur.user_id
                LEFT JOIN roles r ON ur.role_id = r.role_id
                WHERE u.user_id = %s
                GROUP BY u.user_id
            """

            cursor.execute(query, (user_id,))
            result = cursor.fetchone()
            cursor.close()

            if result:
                user_data = dict(result)
                if user_data['roles']:
                    user_data['roles'] = user_data['roles'].split(',')
                else:
                    user_data['roles'] = []
                # Перетворення datetime в string для JSON
                if user_data.get('created_at'):
                    user_data['created_at'] = user_data['created_at'].isoformat()
                return User.from_dict(user_data)
            return None
        except Error as e:
            print(f"Помилка при отриманні користувача: {e}")
            return None

    @staticmethod
    def create_user(user_data):
        """Створити нового користувача"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO users (full_name, email, phone)
                VALUES (%s, %s, %s)
            """

            cursor.execute(query, (
                user_data['full_name'],
                user_data['email'],
                user_data.get('phone')
            ))

            connection.commit()
            user_id = cursor.lastrowid
            cursor.close()

            return user_id
        except Error as e:
            print(f"Помилка при створенні користувача: {e}")
            connection.rollback()
            return None

    @staticmethod
    def update_user(user_id, user_data):
        """Оновити дані користувача"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
                UPDATE users 
                SET full_name = %s, email = %s, phone = %s
                WHERE user_id = %s
            """

            cursor.execute(query, (
                user_data['full_name'],
                user_data['email'],
                user_data.get('phone'),
                user_id
            ))

            connection.commit()
            affected_rows = cursor.rowcount
            cursor.close()

            return affected_rows > 0
        except Error as e:
            print(f"Помилка при оновленні користувача: {e}")
            connection.rollback()
            return False

    @staticmethod
    def delete_user(user_id):
        """Видалити користувача"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            # Спочатку видаляємо зв'язки з ролями
            cursor.execute("DELETE FROM user_roles WHERE user_id = %s", (user_id,))

            # Потім видаляємо користувача
            cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))

            connection.commit()
            affected_rows = cursor.rowcount
            cursor.close()

            return affected_rows > 0
        except Error as e:
            print(f"Помилка при видаленні користувача: {e}")
            connection.rollback()
            return False

    @staticmethod
    def get_users_by_city(city):
        """Отримати користувачів за містом (M:1 зв'язок через properties)"""
        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT DISTINCT u.*, GROUP_CONCAT(DISTINCT r.role_name) as roles
                FROM users u
                LEFT JOIN user_roles ur ON u.user_id = ur.user_id
                LEFT JOIN roles r ON ur.role_id = r.role_id
                LEFT JOIN properties p ON u.user_id = p.owner_id
                LEFT JOIN locations l ON p.location_id = l.location_id
                WHERE l.city = %s
                GROUP BY u.user_id
            """

            cursor.execute(query, (city,))
            results = cursor.fetchall()
            cursor.close()

            users = []
            for row in results:
                user_data = dict(row)
                if user_data['roles']:
                    user_data['roles'] = user_data['roles'].split(',')
                else:
                    user_data['roles'] = []
                # Перетворення datetime в string для JSON
                if user_data.get('created_at'):
                    user_data['created_at'] = user_data['created_at'].isoformat()
                users.append(User.from_dict(user_data))

            return users
        except Error as e:
            print(f"Помилка при отриманні користувачів за містом: {e}")
            return []