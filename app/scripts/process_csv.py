import pandas as pd
from datetime import datetime
import os

def process_csv():
    """Читает и обрабатывает CSV файл с данными Netflix"""
    
    # Путь к CSV файлу
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix.csv')
    
    # Чтение CSV файла
    df = pd.read_csv(csv_path)
    
    print(f"Загружено {len(df)} записей из CSV файла")
    print(f"Колонки: {df.columns.tolist()}")
    
    # Обработка данных
    
    # 1. show_id - конвертируем в строку (внешний ID)
    df['show_id'] = df['show_id'].astype(str)
    
    # 2. date_added - конвертируем в формат даты
    # Формат в CSV: "September 9, 2019"
    df['date_added'] = pd.to_datetime(df['date_added'], format='%B %d, %Y', errors='coerce')
    
    # 3. release_year - убеждаемся что это integer
    df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').fillna(0).astype(int)
    
    # 4. Обработка пустых значений в текстовых полях
    text_columns = ['director', 'cast', 'country', 'description']
    for col in text_columns:
        df[col] = df[col].fillna('')
    
    # 5. duration - оставляем как строку (может быть "90 min" или "1 Season")
    df['duration'] = df['duration'].fillna('')
    
    # Вывод статистики
    print("\nСтатистика по типам:")
    print(df['type'].value_counts())
    
    print("\nСтатистика по рейтингам:")
    print(df['rating'].value_counts().head(10))
    
    print("\nПример обработанных данных:")
    print(df.head(3).to_string())
    
    # Сохранение обработанных данных (опционально)
    output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix_processed.csv')
    df.to_csv(output_path, index=False)
    print(f"\nОбработанные данные сохранены в: {output_path}")
    
    return df

if __name__ == "__main__":
    process_csv()
