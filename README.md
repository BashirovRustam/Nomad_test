# Netflix Movies API

Проект для поиска и фильтрации фильмов и сериалов Netflix с веб-интерфейсом.

## Технологии

- **Python 3.11**
- **FastAPI** - веб-фреймворк
- **SQLAlchemy** - ORM для работы с базой данных
- **PostgreSQL 15** - база данных
- **pandas** - обработка CSV данных
- **Docker & Docker Compose** - контейнеризация

## Установка и запуск

### Требования

- Docker
- Docker Compose

### Быстрый старт

```bash
docker compose up --build
```

После запуска приложение будет доступно по адресу:
- Веб-интерфейс: http://localhost:8000
- API документация: http://localhost:8000/docs
- Health check: http://localhost:8000/health


### Тестовые данные для входа

- **Username:** admin
- **Password:** admin123

### Остановка

```bash
docker compose down
```

### Полная очистка (включая данные)

```bash
docker compose down -v
```

## API Endpoints

### Авторизация
- `POST /auth/login` - авторизация и получение JWT токена

### Фильмы и сериалы
- `GET /netflix/shows` - поиск с фильтрами и пагинацией
- `GET /netflix/shows/{show_id}` - получение конкретной записи
- `GET /netflix/filters` - получение доступных значений для фильтров

### Фильтры поиска

- `type` - Movie или TV Show
- `rating` - рейтинг (TV-PG, TV-MA, R и т.д.)
- `country` - страна производства
- `listed_in` - категория/жанр
- `release_year` - год выпуска
- `search` - поиск по названию
- `page` - номер страницы (по умолчанию 1)
- `page_size` - размер страницы (по умолчанию 20, максимум 100)

## Структура проекта

```
Nomad_test/
├── app/
│   ├── api/              # API роутеры
│   ├── core/             # конфигурация и безопасность
│   ├── data/             # CSV файл с данными
│   ├── db/               # подключение к БД
│   ├── models/           # SQLAlchemy модели
│   ├── schemas/          # Pydantic схемы
│   ├── scripts/          # скрипты для обработки данных
│   ├── templates/        # HTML шаблоны
│   └── main.py           # точка входа FastAPI
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh         # скрипт инициализации
├── requirements.txt
└── README.md
```

## Загрузка данных

Данные из CSV файла `app/data/netflix.csv` автоматически загружаются в базу данных при первом запуске контейнера.

## Разработка

Для локальной разработки без Docker:

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Настройте переменные окружения в `.env` файле:
```
DATABASE_URL=postgresql://netflix_user:netflix_password@localhost:5432/netflix_db
SECRET_KEY=your-secret-key-change-in-production
```

3. Запустите PostgreSQL (например, через Docker):
```bash
docker run -d --name postgres_dev -e POSTGRES_PASSWORD=netflix_password -e POSTGRES_USER=netflix_user -e POSTGRES_DB=netflix_db -p 5432:5432 postgres:15-alpine
```

4. Загрузите данные:
```bash
python app/scripts/load_data.py
```

5. Запустите приложение:
```bash
uvicorn app.main:app --reload
```
