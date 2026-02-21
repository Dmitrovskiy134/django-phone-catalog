from django.urls import path
from . import views

urlpatterns = [
    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<slug:phone_slug>/', views.phone_detail, name='phone_detail'),
]
