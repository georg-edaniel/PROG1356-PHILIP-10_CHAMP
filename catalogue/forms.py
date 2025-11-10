from django import forms
from .models import Employe

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = [
            'nom', 'genre', 'email', 'date_naissance', 'date_embauche',
            'salaire', 'est_cadre', 'heures_semaine', 'competences', 
            'linkedin', 'jours_conges'
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
            'date_embauche': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'competences': forms.Textarea(attrs={'rows': 4}),
            'nom': forms.TextInput(attrs={'placeholder': 'Entrez le nom de famille'}),
            'email': forms.EmailInput(attrs={'placeholder': 'exemple@entreprise.com'}),
        }
        labels = {
            'nom': 'Nom de famille',
            'est_cadre': 'Statut cadre',
        }
    
    def clean_salaire(self):
        salaire = self.cleaned_data.get('salaire')
        if salaire and salaire < 0:
            raise forms.ValidationError("Le salaire ne peut pas être négatif")
        return salaire
    
    def clean_heures_semaine(self):
        heures = self.cleaned_data.get('heures_semaine')
        if heures and (heures < 10 or heures > 60):
            raise forms.ValidationError("Les heures doivent être entre 10 et 60 par semaine")
        return heures