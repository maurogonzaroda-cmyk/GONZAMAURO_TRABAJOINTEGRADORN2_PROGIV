from django.urls import path
from .views import MateriaListView

urlpatterns = [

    path(
        '',
        MateriaListView.as_view(),
        name='materias_list'
    ),
]