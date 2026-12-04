from django.db import models

# Create your models here.
class Materias(models.Model):
    materia = models.CharField(max_length=30)
    anio = models.IntegerField()

    def __str__(self):
        return str(self.materia)