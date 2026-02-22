from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from accounts.forms import NewUserForm, LoginForm

def RegisterForm(request):
    if request.method == 'POST':
        form = NewUserForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)

            user.save()
            return redirect('login')
    else:
        form = NewUserForm()
    return render(request, 'accounts/register.html', {'form': form})

def Login(request):
    if request.method == 'POST':
        form = LoginForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if not form.cleaned_data.get('remember_me'):
                request.session.set_expiry(0)
            else:
                request.session.set_expiry(60 * 60 * 24 * 7)
            return redirect('index')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def Logout(request):
    logout(request)
    return redirect('login')

