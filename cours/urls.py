from django.urls import path

from cours.views import create_cours, list_courses, view_course, create_video_cours, view_video_course, mes_cours

urlpatterns = [
    path('', list_courses, name='list_course'),
    path('<slug:slug>', view_course, name='view_course'),
    path('create/', create_cours, name='create_cours'),
    path('create_video/', create_video_cours, name='create_video_cours'),
    path('video/<slug:slug>', view_video_course, name='view_video_course'),
    path('my_courses/', mes_cours, name='my_courses'),
]