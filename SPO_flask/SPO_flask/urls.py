from django.contrib import admin
from django.urls import path
from index import views

urlpatterns = [
    path('admin/', admin.site.urls),          # ← вот эта строка обязательна
    path('', views.index),
    path('about/', views.about),
    path('contact/', views.contact),
]