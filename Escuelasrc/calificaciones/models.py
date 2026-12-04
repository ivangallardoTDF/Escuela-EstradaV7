from django.db import models
from datetime import date

# Create your models here.
class Notas(models.Model):
    estudiante = models.ForeignKey(
        'estudiantes.Estudiante',
        on_delete=models.CASCADE
    )
    materia = models.ForeignKey(
        'materias.Materias',
        on_delete=models.CASCADE
    )
    nota = models.IntegerField()
    fecha = models.DateField("Fecha de calificacion", default=date.today)

    def __str__(self):
        return f"{self.estudiante} - {self.materia} - {self.nota}"