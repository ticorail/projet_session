from rest_framework import serializers
from ShopEasy.models import UserProfile

# =====================
# PROFIL UTILISATEUR
# =====================
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'
        read_only_fields = ['user']