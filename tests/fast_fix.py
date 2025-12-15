#!/usr/bin/env python3
"""
Автоматичне виправлення проблем з БД
"""
import os
import shutil
from datetime import datetime


def backup_file(filepath):
    """Створити резервну копію файлу"""
    if os.path.exists(filepath):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{filepath}.backup_{timestamp}"
        shutil.copy2(filepath, backup_path)
        print(f"✅ Створено резервну копію: {backup_path}")
        return True
    return False


def fix_db_utils():
    """Виправлення app/utils/db_utils.py"""
    filepath = '../app/utils/db_utils.py'

    new_content = '''import mysql.connector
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
'''

    if backup_file(filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"✅ Виправлено: {filepath}")
        return True
    else:
        print(f"❌ Файл не знайдено: {filepath}")
        return False


def fix_app_simple():
    """Виправлення опечатки в app_simple.py"""
    filepath = 'app_simple.py'

    if not os.path.exists(filepath):
        print(f"⚠️ Файл не знайдено: {filepath}")
        return False

    backup_file(filepath)

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Виправлення опечатки
    if 'pa  ssword' in content:
        content = content.replace('pa  ssword', 'password')

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"✅ Виправлено опечатку в: {filepath}")
        return True
    else:
        print(f"✅ Опечатка не знайдена в: {filepath}")
        return True


def main():
    """Основна функція"""
    print("=" * 60)
    print("🔧 АВТОМАТИЧНЕ ВИПРАВЛЕННЯ ПРОБЛЕМ З БД")
    print("=" * 60)
    print()

    # Перевірка, чи ми в правильній директорії
    if not os.path.exists('../app'):
        print("❌ ПОМИЛКА: Запустіть скрипт з кореневої директорії проекту!")
        print("   (де знаходиться папка 'app')")
        return

    print("📝 Починаю виправлення файлів...\n")

    # Виправлення файлів
    results = []

    print("1️⃣ Виправлення app/utils/db_utils.py...")
    results.append(fix_db_utils())
    print()

    print("2️⃣ Виправлення app_simple.py...")
    results.append(fix_app_simple())
    print()

    # Підсумок
    print("=" * 60)
    if all(results):
        print("✅ ВСІ ФАЙЛИ УСПІШНО ВИПРАВЛЕНО!")
        print()
        print("📋 Наступні кроки:")
        print("   1. Перевірте з'єднання: python test_database.py")
        print("   2. Запустіть API: python app.py")
        print("   3. Протестуйте: curl http://localhost:5000/api/users")
    else:
        print("⚠️ ДЕЯКІ ФАЙЛИ НЕ ВДАЛОСЯ ВИПРАВИТИ")
        print("   Перевірте резервні копії (.backup_*) якщо щось пішло не так")
    print("=" * 60)


if __name__ == '__main__':
    main()