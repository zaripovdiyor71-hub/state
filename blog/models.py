from django.db import models

class car(models.Model):
    rasm = models.ImageField()
    title =models.CharField(max_lenght=200)
    malumot = models.CharField(max_lenght=300)
    narx = models.BigIntegerField()

