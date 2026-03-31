from django.shortcuts import render
from .models import HeroSection


def index(request):
    hero = HeroSection.objects.first()
    return render(request, 'index.html', {'hero': hero})