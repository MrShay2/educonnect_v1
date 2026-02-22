from django.db.models import Q
from django.shortcuts import render

from blog.models import Article
from school.models import Classe, Eleve, Ecole
from store.models import Produit


def index(request):
    return render(request, 'base.html')
def finances(request):
    return render(request, 'admin/finances.html')
def reports(request):
    return render(request, 'admin/reports.html')


def search(request):
    query = request.GET.get('q', '').strip()

    ecoles = produits = articles = classe = eleve = []

    if query:
        ecoles = Ecole.objects.filter(
            Q(nom__icontains=query) |
            Q(adresse__icontains=query)
        )

        produits = Produit.objects.filter(
            Q(nom__icontains=query) |
            Q(slug__icontains=query)
        )

        articles = Article.objects.filter(
            Q(titre__icontains=query) |
            Q(slug__icontains=query)
        )

        classe = Classe.objects.filter(
            Q(nom__icontains=query)
        )

        eleve = Eleve.objects.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query)
        )

        context = {
            'query': query,
            'ecoles': ecoles,
            'produits': produits,
            'articles': articles,
            'classe': classe,
            'eleve': eleve
        }

        return render(request, 'search.html', context=context)

