from django.db import models

# Create your models here.
class Asistencias(models.Model):
    estudiante = models.ForeignKey(
        'estudiantes.Estudiante',
        on_delete=models.CASCADE
    )
    ausente = models.BooleanField(default=False)
    fecha = models.DateField()

    def __str__(self):
        if self.ausente:
            estado = "Ausente"
        else:
            estado = "Presente"

        return f"{self.estudiante} - {self.fecha} - {estado}"
