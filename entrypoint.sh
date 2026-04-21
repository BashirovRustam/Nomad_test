#!/bin/bash

# Ожидание готовности PostgreSQL
echo "Ожидание готовности PostgreSQL..."
while ! pg_isready -h postgres -U netflix_user -d netflix_db > /dev/null 2>&1; do
    sleep 2
done

echo "PostgreSQL готов!"

# Загрузка данных в базу
echo "Загрузка данных из CSV в базу..."
cd /app && PYTHONPATH=/app python app/scripts/load_data.py

# Запуск приложения
echo "Запуск FastAPI приложения..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
