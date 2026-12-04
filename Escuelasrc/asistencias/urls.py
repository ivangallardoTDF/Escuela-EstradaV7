from django.urls import path
from . import views
from .views import ListaasistenciasView, inicio

app_name = 'asistencia'

urlpatterns = [
    path('', inicio, name='inicio'),
    path('inicio_asistencia/', ListaasistenciasView.as_view(), name='inicio_asistencia'),
    path('alta_asistencia/', views.crear_asistencia, name='alta_asistencia'),
    path('editar_asistencia/<int:pk>/', views.editar_asistencia, name='editar_asistencia'),
    path('borrar_asistencia/<int:pk>/', views.borrar_asistencia, name='borrar_asistencia'),
]