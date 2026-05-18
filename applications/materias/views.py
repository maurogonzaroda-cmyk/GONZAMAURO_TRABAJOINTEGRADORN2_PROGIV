from django.views.generic import ListView
from .models import Materia

class MateriaListView(ListView):

    model = Materia

    template_name = 'materias/materia_list.html'

    paginate_by = 5