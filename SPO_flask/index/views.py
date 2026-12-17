from django.shortcuts import render
from django.http import HttpResponse
from .models import Worker, Client
from datetime import date
def index(request):
    workers = Worker.objects.all()
    clients = Client.objects.all()

    today = date.today()

    for client in clients:
        age = today.year - client.birth_date.year

        if (today.month, today.day) < (client.birth_date.month, client.birth_date.day):
            age -= 1

        client.age = age
        client.is_adult = age >= 18

    context = {
        'workers': workers,
        'clients': clients
    }

    return render(request, 'index.html', context)

def about(request):
    return HttpResponse("<h1>О сайте</h1>")

def contact(request):
    return HttpResponse("<h1>Контакты</h1>")