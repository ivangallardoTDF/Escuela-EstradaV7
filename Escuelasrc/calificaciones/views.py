from django.shortcuts import render, redirect, get_object_or_404
from .forms import NotasForm
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Notas

class ListacalificacionView(ListView):
    model = Notas
    template_name = 'calificacion/inicio_calificacion.html'
    context_object_name = 'notas'

def crear_nota(request):
    if request.method == 'POST':
        form = NotasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('calificacion:inicio_calificacion')
    else:
        form = NotasForm()

    return render(request, 'calificacion/crear_nota.html', {'form': form})

def editar_nota(request, pk):
    nota = get_object_or_404(Notas, pk=pk)
    if request.method == 'POST':

        form = NotasForm(request.POST, instance= nota)
        if form.is_valid():
            form.save()
            return redirect('califcacion:inicio_calificacion')
    else:
        form = NotasForm(instance= nota)

    return render(request, 'calificacion/editar_nota.html', {'form': form})

def borrar_nota(request, pk):
    nota = get_object_or_404(Notas, pk=pk)
    if request.method == 'POST':
        nota.delete()  # Borra también las Direcciones por CASCADE
        return redirect('calificacion:inicio_calificacion')

    return render(request, 'calificacion/borrar_calificacion.html', {'nota': nota})
