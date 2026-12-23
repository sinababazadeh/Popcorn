from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Movies(models.Model):
    title =          models.CharField(255)
    releaseDate =    models.DateField()
    ageRating =      models.CharField(10)
    duration =       models.IntegerField()
    score =          models.DecimalField(max_digits=3, decimal_places=1, validators=[MinValueValidator=(0), MaxValueValidator(10),])


class Genre(models.model):
    title = models.CharField(255)