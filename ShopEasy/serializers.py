from rest_framework import serializers
from .models import Produit

class ProduitSerializer(serializers.ModelSerializer):
    # Champs calculés pour l'interface
    statut = serializers.SerializerMethodField()
    
    class Meta:
        model = Produit
        fields = ['id', 'nom', 'prix', 'stock', 'description', 'actif', 'date_creation', 'statut']
    
    def get_statut(self, obj):
        if obj.stock == 0:
            return "Rupture de stock"
        elif obj.stock < 10:
            return "Stock faible"
        else:
            return "En stock"
    
    def validate_prix(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le prix doit être supérieur à 0")
        return value
    
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Le stock ne peut pas être négatif")
        return value