from rest_framework import serializers
from ShopEasy.models import Produit

# =====================
# PRODUIT
# =====================
class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produit
        fields = '__all__'
