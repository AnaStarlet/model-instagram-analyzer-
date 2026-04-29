# Instagram Analytics AI

AI система анализа комментариев Instagram:

- Анализ тональности (BERT)
- Классификация тем
- Приоритизация сообщений

## Запуск

### 1. Установка
pip install -r requirements.txt

### 2. Загрузка данных
положить JSON в папку data/

### 3. Создание БД
python data_loader.py

### 4. Обучение модели
python train_model.py

### 5. Запуск приложения
streamlit run app.py