from django.shortcuts import render, redirect, get_object_or_404
from .forms import MateriasForm
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Materias

class ListamateriasView(ListView):
    model = Materias
    template_name = 'materia/inicio_materia.html'
    context_object_name = 'materias'

    def get_queryset(self):
        return Materias.objects.filter(anio_materia = self.kwargs["anio"])

def crear_materia(request):
    if request.method == 'POST':
        form = MateriasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('materia:seleccion_curso_materia')
    else:
        form = MateriasForm()

    return render(request, 'materia/crear_materia.html', {'form': form})

def editar_materia(request, pk):
    materia = get_object_or_404(Materias, pk=pk)
    if request.method == 'POST':

        form = MateriasForm(request.POST, instance= materia)
        if form.is_valid():
            form.save()
            return redirect('materia:inicio_materia', materia.anio_materia)
    else:
        form = MateriasForm(instance= materia)

    return render(request, 'materia/editar_materia.html', {'form': form, 'materia': materia})

def borrar_materia(request, pk):
    materia = get_object_or_404(Materias, pk=pk)
    if request.method == 'POST':
        materia.delete()  # Borra también las Direcciones por CASCADE
        return redirect('materia:inicio_materia', materia.anio_materia)

    return render(request, 'materia/borrar_materia.html', {'materia': materia})

def elegir_curso(request):
    return render(request, 'materia/seleccion_curso_materia.html')