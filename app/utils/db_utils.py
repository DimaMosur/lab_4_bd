import mysql.connector
from mysql.connector import Error
import yaml
import os

class DatabaseConnection:
    _instance = None
    _connection = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        self._load_config()

    def _load_config(self):
        """Завантаження конфігурації з app.yml"""
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'app.yml')
        with open(config_path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
            self.db_config = config['database']

    def _connect(self):
        """Встановлення з'єднання з БД"""
        try:
            self._connection = mysql.connector.connect(
                host=self.db_config['host'],
                user=self.db_config['user'],
                password=self.db_config['password'],
                database=self.db_config['database'],
                port=self.db_config['port'],
                autocommit=False,
                pool_size=5,
                pool_reset_session=True
            )
            if self._connection.is_connected():
                print("✅ Успішно підключено до MySQL БД")
        except Error as e:
            print(f"❌ Помилка підключення до БД: {e}")
            raise

    def get_connection(self):
        """Отримання активного з'єднання з перевіркою"""
        try:
            if self._connection is None or not self._connection.is_connected():
                print("🔄 Перепідключення до БД...")
                self._connect()
            else:
                # Перевіряємо з'єднання простим запитом
                cursor = self._connection.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                cursor.close()
        except (Error, Exception) as e:
            print(f"⚠️ З'єднання втрачено, перепідключення... ({e})")
            self._connect()

        return self._connection

    def close_connection(self):
        """Закриття з'єднання"""
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self._connection = None
            print("🔒 З'єднання з MySQL закрито")

def get_db_connection():
    """Функція-помічник для отримання з'єднання"""
    return DatabaseConnection().get_connection()
