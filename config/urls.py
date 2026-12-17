from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Все остальные запросы передаем в наше приложение main
    path('', include('main.urls')),
]
