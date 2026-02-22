from django.urls import path
from dashboard.views import index, finances, reports, search

urlpatterns = [
    path('', index, name='index'),
    path('finances/', finances, name='finances'),
    path('reports/', reports, name='reports'),
    path('search/', search, name='search'),

]
