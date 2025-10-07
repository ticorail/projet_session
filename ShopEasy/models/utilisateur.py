from django.db import models
from django.contrib.auth.models import User  # Import du modèle utilisateur

# =====================
# PROFIL UTILISATEUR
# =====================
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    telephone = models.CharField(max_length=20, blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    ville = models.CharField(max_length=100, blank=True, null=True)
    code_postal = models.CharField(max_length=10, blank=True, null=True)

    carte_numero = models.CharField(max_length=16, blank=True, null=True)
    carte_expiration = models.CharField(max_length=5, blank=True, null=True)
    carte_cvv = models.CharField(max_length=4, blank=True, null=True)

    def __str__(self):
        return f"Profil de {self.user.username}"