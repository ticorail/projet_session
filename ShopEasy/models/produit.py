from django.db import models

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

