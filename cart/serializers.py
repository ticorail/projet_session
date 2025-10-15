# Fichier : cart/serializers.py

from rest_framework import serializers
from .models import Panier, ArticlePanier
from ShopEasy.models import Produit


# =====================
# PRODUIT (lecture seule)
# =====================
class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produit
        fields = ['id', 'nom', 'prix']


# =====================
# ARTICLE DU PANIER
# =====================
class ArticlePanierSerializer(serializers.ModelSerializer):
    # L'objet produit complet est inclus
    produit = ProduitSerializer(read_only=True)
    sous_total = serializers.SerializerMethodField()

    class Meta:
        model = ArticlePanier
        fields = ['id', 'produit', 'quantite', 'sous_total']

    def get_sous_total(self, obj):
        return obj.sous_total()


# =====================
# PANIER COMPLET
# =====================
class PanierSerializer(serializers.ModelSerializer):
    items = ArticlePanierSerializer(many=True, read_only=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Panier
        fields = ['id', 'items', 'total']

    def get_total(self, obj):
        return obj.total_prix()