from django.urls import path

from accounts.views import Login, Logout
from accounts.views import RegisterForm

urlpatterns = [
    path('register/', RegisterForm, name='register'),
    path('login/', Login, name='login'),
    path('logout/', Logout, name='logout'),
]