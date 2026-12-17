from django.urls import path
from . import views

app_name = 'main'  # Пространство имен, чтобы ссылки не путались

urlpatterns = [
    path('', views.index, name='index'),          # Главная страница (/)
    path('about/', views.about, name='about'),    # Страница "О нас" (/about/)
    path('contacts/', views.contacts, name='contacts'), # Контакты (/contacts/)
]