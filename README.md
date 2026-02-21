# 📱 Django Phone Catalog

Каталог телефонов на Django с импортом данных из CSV.

## Функционал
- 📋 Просмотр каталога телефонов
- 🔍 Детальная информация о каждом телефоне
- 📊 Сортировка по названию и цене
- 💾 Импорт данных из CSV файла

## Установка
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py import_phones
python manage.py runserver
```

## Использование
- Каталог: http://127.0.0.1:8000/catalog/
- Админка: http://127.0.0.1:8000/admin/
