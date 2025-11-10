from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from catalogue import views  # Importez vos vues depuis votre app

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLs pour les employés
    path('liste_employes/', views.liste_employes, name='liste_employes'),
    path('employe/ajouter/', views.ajouter_employe, name='ajouter_employe'),
    path('employe/<int:employe_id>/', views.detail_employe, name='detail_employe'),
    path('employe/<int:employe_id>/modifier/', views.modifier_employe, name='modifier_employe'),
    path('employe/<int:employe_id>/supprimer/', views.supprimer_employe, name='supprimer_employe'),
    
    # Optionnel: Page d'accueil qui redirige vers la liste des employés
    path('', views.liste_employes, name='accueil'),
]