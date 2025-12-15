"""
Скрипт для діагностики проблем з базою даних
"""
import mysql.connector
from mysql.connector import Error
import yaml
import os


def load_config():
    """Завантаження конфігурації"""
    config_path = '../app/config/app.yml'
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.safe_load(file)
        return config['database']


def test_connection():
    """Тестування з'єднання з БД"""
    print("=" * 60)
    print("🔍 ДІАГНОСТИКА З'ЄДНАННЯ З БАЗОЮ ДАНИХ")
    print("=" * 60)

    try:
        db_config = load_config()
        print(f"\n📋 Конфігурація:")
        print(f"   Host: {db_config['host']}")
        print(f"   Port: {db_config['port']}")
        print(f"   Database: {db_config['database']}")
        print(f"   User: {db_config['user']}")

        print("\n🔌 Спроба підключення...")
        connection = mysql.connector.connect(
            host=db_config['host'],
            user=db_config['user'],
            password=db_config['password'],
            database=db_config['database'],
            port=db_config['port']
        )

        if connection.is_connected():
            print("✅ З'єднання встановлено успішно!")

            # Отримання інформації про сервер
            db_info = connection.get_server_info()
            print(f"📊 Версія MySQL сервера: {db_info}")

            cursor = connection.cursor(dictionary=True)

            # Перевірка таблиць
            print("\n📁 Перевірка таблиць:")
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"   Знайдено таблиць: {len(tables)}")
            for table in tables:
                table_name = list(table.values())[0]
                cursor.execute(f"SELECT COUNT(*) as count FROM {table_name}")
                count = cursor.fetchone()['count']
                print(f"   - {table_name}: {count} записів")

            # Перевірка користувачів
            print("\n👥 Перевірка таблиці users:")
            cursor.execute("SELECT COUNT(*) as count FROM users")
            user_count = cursor.fetchone()['count']
            print(f"   Всього користувачів: {user_count}")

            # Перевірка користувачів з ID 1-15
            print("\n🔍 Перевірка користувачів з ID 1-15:")
            cursor.execute("""
                SELECT user_id, full_name, email 
                FROM users 
                WHERE user_id BETWEEN 1 AND 15
                ORDER BY user_id
            """)
            users = cursor.fetchall()

            if users:
                print(f"   Знайдено {len(users)} користувачів:")
                for user in users:
                    print(f"   ID {user['user_id']}: {user['full_name']} ({user['email']})")
            else:
                print("   ❌ Жодного користувача не знайдено!")

            # Перевірка ролей
            print("\n🎭 Перевірка таблиці user_roles:")
            cursor.execute("""
                SELECT ur.user_id, u.full_name, r.role_name
                FROM user_roles ur
                JOIN users u ON ur.user_id = u.user_id
                JOIN roles r ON ur.role_id = r.role_id
                WHERE ur.user_id BETWEEN 1 AND 15
                ORDER BY ur.user_id
            """)
            roles = cursor.fetchall()

            if roles:
                print(f"   Знайдено {len(roles)} записів про ролі:")
                for role in roles:
                    print(f"   User {role['user_id']} ({role['full_name']}): {role['role_name']}")
            else:
                print("   ❌ Жодної ролі не призначено!")

            # Тестування JOIN запиту
            print("\n🔗 Тестування JOIN запиту (як в API):")
            cursor.execute("""
                SELECT u.*, GROUP_CONCAT(r.role_name) as roles
                FROM users u
                LEFT JOIN user_roles ur ON u.user_id = ur.user_id
                LEFT JOIN roles r ON ur.role_id = r.role_id
                WHERE u.user_id BETWEEN 1 AND 15
                GROUP BY u.user_id
                ORDER BY u.user_id
                LIMIT 5
            """)
            results = cursor.fetchall()

            if results:
                print(f"   Перші 5 користувачів з ролями:")
                for user in results:
                    roles_str = user['roles'] if user['roles'] else 'немає ролей'
                    print(f"   ID {user['user_id']}: {user['full_name']} - Ролі: {roles_str}")
            else:
                print("   ❌ JOIN запит не повернув результатів!")

            cursor.close()
            connection.close()

            print("\n" + "=" * 60)
            print("✅ ДІАГНОСТИКА ЗАВЕРШЕНА УСПІШНО")
            print("=" * 60)

    except Error as e:
        print(f"\n❌ ПОМИЛКА: {e}")
        print("\n💡 Можливі причини:")
        print("   1. MySQL сервер не запущений")
        print("   2. Невірний пароль у app/config/app.yml")
        print("   3. База даних 'airbnb2' не існує")
        print("   4. Користувач 'root' не має прав доступу")
        print("\n🔧 Рекомендації:")
        print("   1. Перевірте, чи запущений MySQL: sudo systemctl status mysql")
        print("   2. Перевірте пароль у app/config/app.yml")
        print("   3. Імпортуйте data.sql: mysql -u root -p < data.sql")
        print("=" * 60)


if __name__ == '__main__':
    test_connection()