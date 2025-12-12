from django.urls import path
from . import views

urlpatterns = [
    # HOME
    path('', views.home, name='home'),
    

    # PAISES
    path('paises/', views.paises_listar, name='paises_listar'),
    path('paises/crear/', views.paises_crear, name='paises_crear'),
    path('paises/editar/<int:id>/', views.paises_editar, name='paises_editar'),
    path('paises/eliminar/<int:id>/', views.paises_eliminar, name='paises_eliminar'),

    # DISCIPLINAS
    path('disciplinas/', views.disciplinas_listar, name='disciplinas_listar'),
    path('disciplinas/crear/', views.disciplinas_crear, name='crear_disciplina'),
    path('disciplinas/editar/<int:id>/', views.disciplinas_editar, name='editar_disciplina'),
    path('disciplinas/eliminar/<int:id>/', views.disciplinas_eliminar, name='eliminar_disciplina'),

    # DEPORTISTAS
    path('deportistas/', views.deportistas_listar, name='deportistas_listar'),
    path('deportistas/crear/', views.deportistas_crear, name='deportistas_crear'),
    path('deportistas/editar/<int:id>/', views.deportistas_editar, name='deportistas_editar'),
    path('deportistas/eliminar/<int:id>/', views.deportistas_eliminar, name='deportistas_eliminar'),
]
