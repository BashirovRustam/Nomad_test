import pandas as pd
import sys
import os

# Добавляем путь к корню проекта
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy.orm import Session
from app.db.database import engine, SessionLocal, init_db
from app.models.netflix import NetflixShow
from app.models.user import User

def load_csv_to_db():
    """Загрузка данных из CSV в базу данных"""
    
    # Инициализация базы данных
    print("Инициализация базы данных...")
    init_db()
    print("Таблицы созданы")
    
    # Создание сессии
    db = SessionLocal()
    
    try:
        # Создание тестового пользователя (всегда)
        create_test_user(db)
        
        # Проверяем, есть ли уже данные
        existing_count = db.query(NetflixShow).count()
        if existing_count > 0:
            print(f"В базе уже есть {existing_count} записей. Пропуск загрузки.")
            return
        
        # Чтение CSV файла
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix.csv')
        print(f"Чтение файла: {csv_path}")
        df = pd.read_csv(csv_path)
        
        print(f"Загружено {len(df)} записей из CSV")
        
        # Обработка данных
        df['show_id'] = df['show_id'].astype(str)
        df['date_added'] = pd.to_datetime(df['date_added'], format='%B %d, %Y', errors='coerce')
        df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').fillna(0).astype(int)
        
        # Заполнение пустых значений
        text_columns = ['director', 'cast', 'country', 'description', 'duration']
        for col in text_columns:
            df[col] = df[col].fillna('')
        
        # Загрузка в базу
        print("Загрузка данных в базу...")
        for index, row in df.iterrows():
            show = NetflixShow(
                show_id=row['show_id'],
                type=row['type'],
                title=row['title'],
                director=row['director'],
                cast=row['cast'],
                country=row['country'],
                date_added=row['date_added'],
                release_year=int(row['release_year']),
                rating=row['rating'] if pd.notna(row['rating']) else '',
                duration=row['duration'],
                listed_in=row['listed_in'],
                description=row['description']
            )
            db.add(show)
            
            if (index + 1) % 100 == 0:
                print(f"Обработано {index + 1} записей...")
                db.commit()
        
        db.commit()
        print(f"Успешно загружено {len(df)} записей в базу данных")
        
    except Exception as e:
        db.rollback()
        print(f"Ошибка при загрузке данных: {e}")
        raise
    finally:
        db.close()

def create_test_user(db: Session):
    """Создание тестового пользователя для авторизации"""
    existing_user = db.query(User).filter(User.username == "admin").first()
    if not existing_user:
        admin = User(
            username="admin",
            hashed_password=User.hash_password("admin123")
        )
        db.add(admin)
        db.commit()
        print("Создан тестовый пользователь: admin / admin123")
    else:
        print("Тестовый пользователь уже существует")

if __name__ == "__main__":
    load_csv_to_db()
