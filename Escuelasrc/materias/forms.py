from django import forms
from .models import Materias

class MateriasForm(forms.ModelForm):
    class Meta:
        model = Materias
        fields = ['materia', 'anio_materia']