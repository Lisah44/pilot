
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def speaker_details(request):
    return render(request, 'speaker-details.html')

def starter_page(request):
    return render(request, 'starter-page.html')

