from django.db import models #type: ignore

class Person(models.Model):
    firstName = models.CharField(max_length=255)
    middleName = models.CharField(max_length=255)
    lastName = models.CharField(max_length=255)

    def __str__(self):
        return self.firstName + ' ' + self.lastName

class Role(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title