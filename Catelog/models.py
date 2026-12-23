from django.db import models # type: ignore
from django.core.validators import MinValueValidator, MaxValueValidator # type: ignore

class Genre(models.Model):
    title = models.CharField(max_length=25)

    def __str__(self):
        return self.title

class Movie(models.Model):
    title =          models.CharField(max_length=255)
    releaseDate =    models.DateField()
    ageRating =      models.CharField(max_length=10)
    duration =       models.IntegerField()
    score =          models.DecimalField(max_digits=3, decimal_places=1, validators=[MinValueValidator(0), MaxValueValidator(10),])
    genre =          models.ManyToManyField(Genre)
    actors =         models.ManyToManyField('People.Person', related_name='actedMovies')
    directors =      models.ManyToManyField('People.person', related_name='directedMovies')

    def __str__(self):
        return self.title

class Series(models.Model):
    title =          models.CharField(max_length=255)
    releaseDate =    models.DateField()
    finishDate =     models.DateField()
    ageRating =      models.CharField(max_length=10)
    avgDuration =    models.IntegerField()
    score =          models.DecimalField(max_digits=3, decimal_places=1, validators=[MinValueValidator(0), MaxValueValidator(10),])
    episodes =       models.IntegerField()   
    genre =          models.ManyToManyField(Genre)
    actors =         models.ManyToManyField('People.Person', related_name='actedSeries')
    directors =      models.ManyToManyField('People.person', related_name='directedSeries')

    def __str__(self):
        return self.title

class Episode(models.Model):
    pass