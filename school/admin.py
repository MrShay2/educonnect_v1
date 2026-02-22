from django.contrib import admin

from school.models import Ecole, Classe, AnneScolaire, Option, NiveauScolaire, Eleve

admin.site.register(Ecole)
admin.site.register(Classe)
admin.site.register(AnneScolaire)
admin.site.register(Option)
admin.site.register(NiveauScolaire)
admin.site.register(Eleve)