from django.urls import path
from . import views
from .views import ListamateriasView

app_name = 'materia'

urlpatterns = [
    path('inicio_materia/<str:anio>', ListamateriasView.as_view(), name='inicio_materia'),
    path('alta_materia/', views.crear_materia, name='alta_materia'),
    path('editar_materia/<int:pk>/', views.editar_materia, name='editar_materia'),
    path('borrar_materia/<int:pk>/', views.borrar_materia, name='borrar_materia'),
    path('seleccion_curso_materia/', views.elegir_curso ,name='seleccion_curso_materia'),
]