import csv
import os
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from criofrost.models import Phone

class Command(BaseCommand):
    help = 'Импорт телефонов из CSV файла'
    
    def add_arguments(self, parser):
        parser.add_argument('--csv', type=str, help='Путь к CSV файлу', default='phones.csv')
    
    def handle(self, *args, **options):
        csv_file = options['csv']
        
        # Проверяем существование файла
        if not os.path.exists(csv_file):
            self.stdout.write(self.style.ERROR(f'Файл {csv_file} не найден!'))
            self.stdout.write(self.style.WARNING('Убедитесь, что файл phones.csv находится в папке с manage.py'))
            return
        
        self.stdout.write(self.style.SUCCESS(f'Начинаю импорт из файла: {csv_file}'))
        
        try:
            with open(csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')
                
                # Проверяем, есть ли заголовки
                if not reader.fieldnames:
                    self.stdout.write(self.style.ERROR('Файл CSV не содержит заголовков!'))
                    return
                
                self.stdout.write(f'Найдены колонки: {", ".join(reader.fieldnames)}')
                
                created_count = 0
                updated_count = 0
                
                for row in reader:
                    try:
                        # Очищаем данные
                        name = row['name'].strip()
                        price = float(row['price'].replace(',', '.'))
                        image = row['image'].strip()
                        release_date = row['release_date'].strip()
                        lte_exists = row['lte_exists'].strip().lower() == 'true'
                        
                        # Создаем slug
                        slug = slugify(name)
                        
                        # Создаем или обновляем запись
                        phone, created = Phone.objects.update_or_create(
                            id=row['id'],
                            defaults={
                                'name': name,
                                'price': price,
                                'image': image,
                                'release_date': release_date,
                                'lte_exists': lte_exists,
                                'slug': slug,
                            }
                        )
                        
                        if created:
                            created_count += 1
                            self.stdout.write(f'  ✓ Создан: {name}')
                        else:
                            updated_count += 1
                            self.stdout.write(f'  ↻ Обновлен: {name}')
                            
                    except Exception as e:
                        self.stdout.write(self.style.ERROR(f'  ✗ Ошибка при обработке строки {row}: {e}'))
                
                self.stdout.write(self.style.SUCCESS(
                    f'\nИмпорт завершен! Создано: {created_count}, Обновлено: {updated_count}'
                ))
                
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ошибка при открытии файла: {e}'))
