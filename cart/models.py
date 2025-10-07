from django.db import models

# Create your models here.
#from django.db import models
from django.contrib.auth.models import User
from ShopEasy.models import Produit


class Panier(models.Model):
    # Autoriser null=True et blank=True pour un panier anonyme
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='panier',
        null=True,
        blank=True
    )

    def __str__(self):
        if self.user:
            return f"Panier de {self.user.username}"
        return "Panier invité"

    def total_prix(self):
        return sum(item.sous_total() for item in self.items.all())


class ArticlePanier(models.Model):
    panier = models.ForeignKey(
        Panier,
        on_delete=models.CASCADE,
        related_name='items'
    )
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.produit.nom} × {self.quantite}"

    def sous_total(self):
        return self.produit.prix * self.quantite
