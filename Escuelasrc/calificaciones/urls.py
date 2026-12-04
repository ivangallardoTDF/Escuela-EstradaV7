from django.urls import path
from . import views
from .views import ListacalificacionView

app_name = 'calificacion'

urlpatterns = [
    path('inicio_calificacion/', ListacalificacionView.as_view(), name='inicio_calificacion'),
    path('alta_calificacion/', views.crear_nota, name='alta_calificacion'),
    path('editar_calificacion/<int:pk>/', views.editar_nota, name='editar_calificacion'),
    path('borrar_calificacion/<int:pk>/', views.borrar_nota, name='borrar_calificacion'),
]