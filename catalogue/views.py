from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse
from .models import Employe
from .forms import EmployeForm

def liste_employes(request):
    employes = Employe.objects.all().order_by('nom')
    
    context = {
        'employes': employes,
        'total_employes': employes.count(),
    }
    
    return render(request, 'employes/liste_employes.html', context)

def detail_employe(request, employe_id):
    employe = get_object_or_404(Employe, id=employe_id)
    
    context = {
        'employe': employe,
    }
    
    return render(request, 'employes/detail_employe.html', context)

def ajouter_employe(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST, request.FILES)
        if form.is_valid():
            employe = form.save()
            messages.success(request, f"Employé {employe.nom} ajouté avec succès!")
            return redirect('employes:liste_employes')
    else:
        form = EmployeForm()
    
    context = {
        'form': form,
        'titre': 'Ajouter un employé',
        'bouton_submit': 'Ajouter',
    }
    
    return render(request, 'employes/form_employe.html', context)

def modifier_employe(request, employe_id):
    employe = get_object_or_404(Employe, id=employe_id)
    
    if request.method == 'POST':
        form = EmployeForm(request.POST, request.FILES, instance=employe)
        if form.is_valid():
            employe = form.save()
            messages.success(request, f"Employé {employe.nom} modifié avec succès!")
            return redirect('employes:detail_employe', employe_id=employe.id)
    else:
        form = EmployeForm(instance=employe)
    
    context = {
        'form': form,
        'employe': employe,
        'titre': f'Modifier {employe.nom}',
        'bouton_submit': 'Modifier',
    }
    
    return render(request, 'employes/form_employe.html', context)

def supprimer_employe(request, employe_id):
    employe = get_object_or_404(Employe, id=employe_id)
    
    if request.method == 'POST':
        nom_employe = employe.nom
        employe.delete()
        messages.success(request, f"Employé {nom_employe} supprimé avec succès!")
        return redirect('employes:liste_employes')
    
    context = {
        'employe': employe,
    }
    
    return render(request, 'employes/supprimer_employe.html', context)