from django.db import models
#Se puede poner todo en una sola app debido a que es chica 
#Esto es porque al estar todo relacionado se puede mezclar, si no es como que voy para todos
#Lados buscando algo especifico, la unica ventaja que le veo es que esta separado en modulos

# Create your models here.
class Estudiante(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)

    #para reduccir el riesgo de errores, dejo un desplegable,
    # no es mas que una lista, esto es para que seleccionen una opcion
    # (x, y), x es lo que se guarda en la bdd e y lo que ve el user
    cursos = [
        ('1A', '1° A'),
        ('1B', '1° B'),
        ('2A', '2° A'),
        ('2B', '2° B'),
        ('3A', '3° A'),
        ('3B', '3° B'),
        ('4A', '4° A'),
        ('4B', '4° B'),
        ('5A', '5° A'),
        ('5B', '5° B'),
        ('6A', '6° A'),
        ('6B', '6° B'),
    ]

    #aca enlazo la lista con el campo curso y es lo que se va a guardar en la bdd
    curso = models.CharField(max_length=2, choices= cursos)

    def __str__(self):
        return self.nombre