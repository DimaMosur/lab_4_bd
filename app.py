from app import create_app

# Створення екземпляру додатку
app = create_app()

if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("🚀 Запуск Airbnb API Backend")
    print("=" * 50)
    print("📍 Сервер доступний на: http://localhost:5000")
    print("📍 API endpoints: http://localhost:5000/api/users")
    print("=" * 50 + "\n")

    # Запуск сервера
    app.run(host='0.0.0.0', port=5000, debug=True)