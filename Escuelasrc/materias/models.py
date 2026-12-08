from django.db import models

# Create your models here.
class Materias(models.Model):
    materia = models.CharField(max_length=30)
    anio_materias = [
            ('1', '1°'),
            ('2', '2°'),
            ('3', '3°'),
            ('4A', '4° CS'),
            ('4B', '4° CN'),
            ('5A', '5° CS'),
            ('5B', '5° CN'),
            ('6A', '6° CS'),
            ('6B', '6° CN'),
        ]
    
        #aca enlazo la lista con el campo curso y es lo que se va a guardar en la bdd
    anio_materia = models.CharField(max_length=2, choices= anio_materias)

    def __str__(self):
        return str(self.materia)