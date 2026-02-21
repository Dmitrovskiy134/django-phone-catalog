from django.shortcuts import render, get_object_or_404
from .models import Phone

def catalog(request):
    # Получаем все телефоны
    phones = Phone.objects.all()
    
    # Получаем параметр сортировки из GET-запроса
    sort = request.GET.get('sort', '')
    
    # Применяем сортировку
    if sort == 'name':
        phones = phones.order_by('name')
        sort_desc = 'по названию'
    elif sort == 'min_price':
        phones = phones.order_by('price')
        sort_desc = 'сначала дешевые'
    elif sort == 'max_price':
        phones = phones.order_by('-price')
        sort_desc = 'сначала дорогие'
    else:
        phones = phones.order_by('name')
        sort_desc = 'по умолчанию'
    
    context = {
        'phones': phones,
        'current_sort': sort,
        'sort_desc': sort_desc,
        'total_phones': phones.count(),
    }
    return render(request, 'catalog.html', context)

def phone_detail(request, phone_slug):
    # Получаем телефон по slug или возвращаем 404
    phone = get_object_or_404(Phone, slug=phone_slug)
    
    # Получаем предыдущий и следующий телефон для навигации
    previous_phone = Phone.objects.filter(id__lt=phone.id).order_by('-id').first()
    next_phone = Phone.objects.filter(id__gt=phone.id).order_by('id').first()
    
    context = {
        'phone': phone,
        'previous_phone': previous_phone,
        'next_phone': next_phone,
    }
    return render(request, 'phone_detail.html', context)
