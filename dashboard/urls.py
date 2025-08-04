from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='base'),  # Ruta raíz de la app dashboard
]