from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from .models import Projecten
from .decorators import groep_required
from .decorators import not_logged_in
from django.http import HttpResponse, FileResponse

# Create your views here.
def home(request):
    return render(request, './pages/home.html')

@not_logged_in
def aanmeldenJury(request):
    if request.method == 'GET':
        return render(request, 'pages/aanmeldenJury.html', {'login_form':AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None:
            return render(request, 'pages/aanmeldenJury.html', {'login_form':AuthenticationForm(),'error':'Combination of username and password is incorrect.'})
        else:
            login(request, user)
            return redirect('account')

@not_logged_in
def aanmeldenLeerling(request):
    if request.method == 'GET':
        return render(request, 'pages/aanmeldenLeerling.html', {'login_form':AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None:
            return render(request, 'pages/aanmeldenLeerling.html', {'login_form':AuthenticationForm(),'error':'Combination of username and password is incorrect.'})
        else:
            login(request, user)
            return redirect('account')
        
def logout_user(request):
    logout(request)
    return redirect('home')

@not_logged_in 
def registreerLeerling(request):
    if request.method == 'GET':
        return render(request, 'pages/registratieLeerling.html')
    else:
        # user aanmaken
        # 1. check if password and confirm are the same
        if request.POST['inputPassword'] == request.POST['confirmPassword']:
            # 2. check if user already exists
            try:
                # 3. create a new user
                user = User.objects.create_user(
                    request.POST['inputUsername'],
                    password = request.POST['inputPassword'],
                    first_name = request.POST['inputFirstName'],
                    last_name = request.POST['inputLastName'],
                    email = request.POST['inputEmail']
                )
                leerling_group = Group.objects.get(name='Leerlingen')
                user.groups.add(leerling_group)
                # 4. Save and add user to db + login user
                user.save()
                login(request, user)
                return redirect('home')    
            except IntegrityError:
                # username already exists
                return render(request, 'pages/registratieLeerling.html',{'error':'Username already exists'})

        else:
            return render(request, 'pages/registratieLeerling.html',{'error':'Passwords do not match!'})

@login_required(login_url='aanmeldenLeerling')
@groep_required('Leerlingen')
def uploadzone(request):
    klassen = Projecten.objects.values_list('Klas', flat=True).distinct()
    projecten = None

    geselecteerde_klas = request.GET.get('klas')

    # 📌 Filter projecten op klas
    if geselecteerde_klas:
        projecten = Projecten.objects.filter(Klas=geselecteerde_klas)

    # 📤 Upload verwerken
    if request.method == 'POST':
        project_id = request.POST.get('project')
        bestand = request.FILES.get('document')

        project = get_object_or_404(Projecten, id=project_id)

        #  Geen bestand
        if not bestand:
            return render(request, './pages/uploadzone.html', {
                'klassen': klassen,
                'projecten': projecten,
                'error': 'Geen bestand geselecteerd.'
        })

        #  Geen PDF (bestandsnaam check)
        if not bestand.name.endswith('.pdf'):
            return render(request, './pages/uploadzone.html', {
                'klassen': klassen,
                'projecten': projecten,
                'error': 'Alleen PDF bestanden zijn toegestaan.'
        })

        # Extra check
        if bestand.content_type != 'application/pdf':
            return render(request, './pages/uploadzone.html', {
                'klassen': klassen,
                'projecten': projecten,
                'error': 'Dit bestand is geen geldige PDF.'
        })

        #  Al ingediend
        if project.Ingediend:
            return render(request, './pages/uploadzone.html', {
                'klassen': klassen,
                'projecten': projecten,
                'error': 'Dit project is al ingediend.'
        })

        # Opslaan
        project.Document = bestand
        project.Ingediend = True
        if not project.leerling:
            project.leerling = request.user
        project.save()

        return redirect('account')

    return render(request, './pages/uploadzone.html', {
        'klassen': klassen,
        'projecten': projecten
    })

@login_required(login_url='aanmeldenLeerling')
@groep_required('Leerlingen')
def accountLeerling(request):
    return render(request, './pages/accountLeerling.html')

@login_required(login_url='aanmeldenJury')
@groep_required('Jury')
def accountJury(request):
    projecten = Projecten.objects.filter(jury=request.user).order_by('Volgnummer')

    return render(request, 'pages/accountJury.html', {
        'projecten': projecten
    })

def account_redirect(request):
    user = request.user

    if user.groups.filter(name='Leerlingen').exists():
        return redirect('accountLeerling')

    elif user.groups.filter(name='Jury').exists():
        return redirect('accountJury')

    else:
        return redirect('home') 
    
def open_pdf(request):
    # Pak de eerste project van de ingelogde gebruiker
    project = request.user.projecten.first()
    
    if project and project.Document:
        return FileResponse(project.Document.open(), content_type='application/pdf')
    else:
        return HttpResponse("Geen PDF gevonden.", status=404)
    
def download_pdf(request):
    project = request.user.projecten.first()
    
    if project and project.Document:
        response = FileResponse(project.Document.open(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{project.Document.name.split("/")[-1]}"'
        return response
    else:
        return HttpResponse("Geen PDF gevonden.", status=404)
