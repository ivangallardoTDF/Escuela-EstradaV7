from django.shortcuts import render, redirect, get_object_or_404
from .forms import AsistenciasForm
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Asistencias

def inicio(request):
    return render(request, 'inicio.html')

class ListaasistenciasView(ListView):
    model = Asistencias
    template_name = 'asistencia/inicio_asistencia.html'
    context_object_name = 'asistencias'

def crear_asistencia(request):
    if request.method == 'POST':
        form = AsistenciasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('asistencia:inicio_asistencia')
    else:
        form = AsistenciasForm()

    return render(request, 'asistencia/crear_asistencia.html', {'form': form})

def editar_asistencia(request, pk):
    asistencia = get_object_or_404(Asistencias, pk=pk)
    if request.method == 'POST':

        form = AsistenciasForm(request.POST, instance= asistencia)
        if form.is_valid():
            form.save()
            return redirect('asistencia:inicio_asistencia')
    else:
        form = AsistenciasForm(instance= asistencia)

    return render(request, 'asistencia/editar_asistencia.html', {'form': form})

def borrar_asistencia(request, pk):
    asistencia = get_object_or_404(Asistencias, pk=pk)
    if request.method == 'POST':
        asistencia.delete()  # Borra también las Direcciones por CASCADE
        return redirect('asistencia:inicio_asistencia')

    return render(request, 'materia/borrar_asistencia.html', {'asistencia': asistencia})