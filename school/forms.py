from django import forms
from school.models import Eleve, Classe, Ecole


class EleveForm(forms.ModelForm):
    class Meta:
        model = Eleve
        fields = ['photo_passport', 'nom', 'prenom', 'genre', 'date_naissance', 'classe', 'option', 'niveau']
        widgets = {
            'date_naissance': forms.DateInput(),
        }



class EcoleForm(forms.ModelForm):
    class Meta:
        model = Ecole
        fields = ['embleme', 'nom', 'descript', 'adresse', 'bp', 'admin']

class ClasseForm(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ['nom', 'niveau', 'option', 'annee_scolaire']
