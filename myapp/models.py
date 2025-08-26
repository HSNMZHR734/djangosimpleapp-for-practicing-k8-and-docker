from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    religion = models.CharField(max_length=50)

    def __str__(self):
        return self.name
