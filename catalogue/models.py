from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.utils import timezone

class Employe(models.Model):
    # 1. CharField
    nom = models.CharField(max_length=50, verbose_name="Nom de famille")
    
    # 2. CharField avec choix
    GENRE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
        ('A', 'Autre'),
    ]
    genre = models.CharField(
        max_length=1, 
        choices=GENRE_CHOICES, 
        verbose_name="Genre"
    )
    
    # 3. EmailField
    email = models.EmailField(verbose_name="Adresse email")
    
    # 4. DateField
    date_naissance = models.DateField(verbose_name="Date de naissance")
    
    # 5. DateTimeField
    date_embauche = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date d'embauche"
    )
    
    # 6. DecimalField
    salaire = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Salaire annuel",
        validators=[MinValueValidator(0)]
    )
    
    # 7. BooleanField
    est_cadre = models.BooleanField(default=False, verbose_name="Est cadre")
    
    # 8. IntegerField avec validateurs
    heures_semaine = models.IntegerField(
        verbose_name="Heures de travail par semaine",
        validators=[MinValueValidator(10), MaxValueValidator(60)]
    )
    
    # 9. TextField
    competences = models.TextField(
        verbose_name="Compétences et expertise",
        blank=True
    )
    
    # 10. URLField
    linkedin = models.URLField(
        verbose_name="Profil LinkedIn",
        blank=True
    )
    
    # 11. FileField
    photo = models.ImageField(
        upload_to='employes/',
        verbose_name="Photo de profil",
        blank=True,
        null=True
    )
    
    # 12. PositiveIntegerField
    jours_conges = models.PositiveIntegerField(
        default=25,
        verbose_name="Jours de congés restants"
    )

    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom}"

    def age(self):
        today = timezone.now().date()
        return today.year - self.date_naissance.year - (
            (today.month, today.day) < (self.date_naissance.month, self.date_naissance.day)
        )