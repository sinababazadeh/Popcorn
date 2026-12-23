from django.db import models # type: ignore
from django.core.validators import MinValueValidator, MaxValueValidator # type: ignore

class Movies(models.Model):
    title =          models.CharField(max_length=255)
    releaseDate =    models.DateField()
    ageRating =      models.CharField(max_length=10)
    duration =       models.IntegerField()
    score =          models.DecimalField(max_digits=3, decimal_places=1, validators=[MinValueValidator(0), MaxValueValidator(10),])


class Genre(models.Model):
    title = models.CharField(255)