from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        #si modifico los campos que aparecen debo actualizar los models, eso me lleva a
        #make migrations y migrate, hay que tener cuidado con los datos que ya estan cargados
        fields = ['nombre', 'apellido', 'curso']