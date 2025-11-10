from django.contrib import admin
from .models import Employe

@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'date_embauche', 'salaire', 'est_cadre')
    list_filter = ('est_cadre', 'genre', 'date_embauche')
    search_fields = ('nom', 'email')
    ordering = ('nom',)