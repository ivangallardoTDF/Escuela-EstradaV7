from django.urls import path
from . import views
from .views import ListaEstudianteView

app_name = 'estudiante'

urlpatterns = [
    path('inicio_estudiantev2/<str:curso>', ListaEstudianteView.as_view(), name='inicio_estudiantev2'),
    path('alta_estudiante/', views.crear_estudiante, name='alta_estudiante'),
    path('editar_estudiante/<int:pk>/', views.editar_estudiante, name='editar_estudiante'),
    path('borrar_estudiante/<int:pk>/', views.borrar_estudiante, name='borrar_estudiante'),
    path('boletin/<int:pk>/', views.ver_boletin, name='boletin'),
    path('seleccion_curso/', views.elegir_curso ,name='seleccion_curso'),
]