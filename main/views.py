from django.shortcuts import render
from settings.models import Settings

def index(request):
    settings_data = Settings.objects.first()
    return render(request, 'index.html', {'settings': settings_data})

def contacts(request):
    settings_data = Settings.objects.first()
    return render(request, 'contacts.html', {'settings': settings_data})
