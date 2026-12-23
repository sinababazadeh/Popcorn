from django.shortcuts import render #type:ignore
from .models import Movie

def index(request):
    movies = Movie.objects.all()
    return render(request, 'Movies/index.html', {'movies': movies})
