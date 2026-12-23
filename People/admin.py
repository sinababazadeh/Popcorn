from django.contrib import admin #type:ignore
from .models import Person, Role

admin.site.register(Person)
admin.site.register(Role)
