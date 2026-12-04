from django.shortcuts import render, redirect, get_object_or_404
from .forms import EstudianteForm
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Estudiante
from calificaciones.models import Notas

#Lista donde se cargan los estudiantes
class ListaEstudianteView(ListView,):
    model = Estudiante
    template_name = 'estudiante/inicio_estudiantev2.html'
    context_object_name = 'estudiantes'

#Con este def filtro a los estudiantes segun el curso, con self.kwargs estoy filtrando 
#y haciendo webs dinamicas
    def get_queryset(self):
        return Estudiante.objects.filter(curso = self.kwargs["curso"])

#La limitacion que tiene usar el form de django es que no me puedo personlizar con Css
def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('estudiante:seleccion_curso')
    else:
        form = EstudianteForm()

    return render(request, 'estudiante/crear_estudiante.html', {'form': form})

def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':

        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('estudiante:inicio_estudiantev2', estudiante.curso)
    else:
        form = EstudianteForm(instance= estudiante)

    return render(request, 'estudiante/editar_estudiante.html', {'form': form, 'estudiante': estudiante,})

def borrar_estudiante(request, pk):
    #aca estoy obteniendo el id del estudiante, si lo borro por cascada se borra las notas
    #y asistencias, todo lo que este relacionado con ese id
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()  # Borra también las Direcciones por CASCADE
        return redirect('estudiante:inicio_estudiantev2', estudiante.curso)

    return render(request, 'estudiante/borrar_estudiante.html', {'estudiante': estudiante})

def ver_boletin(request, pk):
    #Para ver el boletin tengo que acceder al id del estudiante junto a sus notas
    estudiante = get_object_or_404(Estudiante, pk=pk)
    notas = Notas.objects.filter(estudiante=estudiante)

    #Aca estoy poniendo filtros para contar, nota__gt hace referencia al campo "nota" del
    #modelo Notas, gt es >, gte >=, lte <=, lt <
    aprobadas = Notas.objects.filter(estudiante=estudiante, nota__gt=5).count()
    desaprobadas = Notas.objects.filter(estudiante=estudiante, nota__lt=6).count()

    return render(request, 'estudiante/boletin.html', {'estudiante': estudiante, 
                                                       'notas': notas, 
                                                       'aprobadas': aprobadas, 
                                                       'desaprobadas': desaprobadas})

#ese es la pagina de seleccion de curso
def elegir_curso(request):
    return render(request, 'estudiante/seleccion_curso.html')
