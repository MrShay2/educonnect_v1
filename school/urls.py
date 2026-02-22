from django.urls import path

from school.views import list_school, view_school, create_school, create_student, create_classe, classe_view, eleve_view

urlpatterns = [
    path('list_ecoles/', list_school, name="list_ecoles"),
    path('<int:id>/', view_school, name="view_school"),
    path('create_school/', create_school, name="create_school"),
    path('<int:ecole_id>/create_classe/', create_classe, name="create_classe"),
    path('<int:ecole_id>/new_student/', create_student, name="new_student"),
    path('classe/<int:id>/', classe_view, name="classe_detail"),
    path('eleve/<int:id>/', eleve_view, name="eleve_view"),
]