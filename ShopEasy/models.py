from django.db import models
from django.contrib.auth.models import User  # Import du modèle utilisateur

# =====================
# PRODUIT
# =====================
class Produit(models.Model):
    nom = models.CharField(max_length=200, verbose_name="Nom du produit")
    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Prix unitaire"
    )
    stock = models.PositiveIntegerField(default=0, verbose_name="Quantité en stock")
    description = models.TextField(blank=True, verbose_name="Description")
    actif = models.BooleanField(default=True, verbose_name="Produit actif")
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nom} - {self.prix}€"

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['nom']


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
