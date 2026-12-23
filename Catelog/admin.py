from django.contrib import admin #type:ignore
from .models import Movie, Series, Genre, Episode

admin.site.register(Movie)
admin.site.register(Series)
admin.site.register(Genre)
admin.site.register(Episode)