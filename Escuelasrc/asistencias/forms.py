from django import forms
from .models import Asistencias

class AsistenciasForm(forms.ModelForm):
    class Meta:
        model = Asistencias
        fields = ['estudiante', 'fecha', 'ausente']