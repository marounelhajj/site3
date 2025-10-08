
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200)
    profession = models.CharField(max_length=200)
    tel_number = models.CharField(max_length=300)
    email = models.EmailField(max_length=254)

    def __str__(self):
        return self.name
