import secrets

from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import render, get_object_or_404, redirect

from accounts.models import EduUser
from school.forms import EleveForm, EcoleForm, ClasseForm
from school.models import Ecole, Classe, Option, NiveauScolaire, Eleve


def list_school(request):
    user = request.user
    if user.role == 'admin':
        schools = Ecole.objects.filter(admin=request.user)
    elif user.role == 'parent':
        schools = Ecole.objects.all()
    else:
        schools = None
    return render(request, 'school_list.html', {'schools': schools})

def view_school(request, id):
    user = request.user
    if user.role == 'admin':
        school = get_object_or_404(Ecole, id=id, admin=request.user)
        classes = Classe.objects.filter(ecole=school)
        options = Option.objects.all().order_by('nom')
        niveaux = NiveauScolaire.objects.all().order_by('nom')
    elif user.role == 'parent':
        school = get_object_or_404(Ecole, id=id)
        classes = Classe.objects.filter(ecole=school)
        options = Option.objects.all().order_by('nom')
        niveaux = NiveauScolaire.objects.all().order_by('nom')
    else:
        school = None

    context = {
        'school': school,
        'classes': classes,
        'options': options,
        'niveaux': niveaux,
    }
    return render(request, 'school_detail.html', context=context)

@login_required
def create_student(request, ecole_id):
    ecole = get_object_or_404(Ecole, id=ecole_id)
    if request.method == 'POST':
        form = EleveForm(request.POST, request.FILES)
        form.fields['classe'].queryset = ecole.classes.all()
        if form.is_valid():
            eleve = form.save(commit=False)
            eleve.ecole = ecole
            password = secrets.token_urlsafe(8)
            username = f"{eleve.nom.lower()}.{eleve.prenom.lower()}.{secrets.token_hex(2)}"
            email = f"{username}@eleve.edufirst.com"
            user = EduUser.objects.create(
                username=username,
                email=email,
                first_name=eleve.nom,
                last_name=eleve.prenom,
                role='student',
            )
            user.set_password(password)
            user.save()
            eleve.user = user
            eleve.save()
            parent_mail = request.user.email
            send_mail(
                subject="Création du compte Eleve - EduFirst",
                message=f"""
Bonjour,

Un compte élève vient d’être créé pour votre enfant.

🔐 Identifiants de connexion :
Identifiant : {username}@eleve.edufirst.com
Mot de passe : {password}

🌐 Connexion :
http://127.0.0.1:8000/accounts/login/

Merci de changer le mot de passe dès la première connexion.

EduFirst😊
""",
            from_email = None,
            recipient_list = [parent_mail],
            fail_silently = False
        ),
        return redirect('view_school', id=ecole_id)
    else:
        form = EleveForm()
        form.fields['classe'].queryset = ecole.classes.all()
    return render(request, 'create_student.html', {'form': form, 'ecole': ecole})

def create_school(request):
    if request.method == 'POST':
        form = EcoleForm(request.POST, request.FILES)
        if form.is_valid():
            ecole = form.save(commit=False)
            ecole.admin = request.user
            ecole.save()
            return redirect('list_ecoles')
    else:
        form = EcoleForm()
    return render(request, 'forms.html', {'form': form})

def create_classe(request, ecole_id):
    ecole = get_object_or_404(Ecole, id=ecole_id)
    if request.method == 'POST':
        form = ClasseForm(request.POST)
        if form.is_valid():
            classe = form.save(commit=False)
            classe.ecole = ecole
            classe.save()
            return redirect('list_ecoles')
    else:
        form = ClasseForm()

        context = {
            'ecole': ecole,
            'form': form,
        }
        return render(request, 'forms.html', context=context)

def classe_view(request, id):
    classes = get_object_or_404(Classe, id=id)
    eleves = Eleve.objects.filter(classe=classes)
    context = {
        'eleves': eleves,
        'classes': classes,
    }
    return render(request, 'classe_view.html', context=context)

def eleve_view(request, id):
    eleve = get_object_or_404(Eleve, id=id)
    return render(request, 'eleve_view.html', {'eleve': eleve})





