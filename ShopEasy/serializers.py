from rest_framework import serializers
from .models import Produit, UserProfile

# =====================
# PRODUIT
# =====================
class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produit
        fields = '__all__'


# =====================
# PROFIL UTILISATEUR
# =====================
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'
        read_only_fields = ['user']
