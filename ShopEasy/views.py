from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import viewsets, generics, permissions
from .models import Produit, UserProfile
from .serializers import ProduitSerializer, UserProfileSerializer


# Interface admin produits
@login_required
def admin_interface(request):
    """Affiche l’interface admin personnalisée"""
    return render(request, 'admin.html')


# Profil utilisateur (page web)
@login_required
def profile_view(request):
    """Affiche et permet de modifier le profil utilisateur"""

    # Récupérer ou créer le profil lié à l’utilisateur
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile.telephone = request.POST.get("telephone", profile.telephone)
        profile.adresse = request.POST.get("adresse", profile.adresse)
        profile.ville = request.POST.get("ville", profile.ville)
        profile.code_postal = request.POST.get("code_postal", profile.code_postal)
        profile.save()
        messages.success(request, "Profil mis à jour avec succès ✅")
        return redirect("profile")

    return render(request, "profile/profile.html", {
        "profile": profile
    })


# API Produits
class ProduitViewSet(viewsets.ModelViewSet):
    """API endpoint pour gérer les produits"""
    queryset = Produit.objects.all().order_by('-date_creation')
    serializer_class = ProduitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# API Profil utilisateur
class UserProfileDetail(generics.RetrieveUpdateAPIView):
    """API pour voir ou modifier son profil"""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get_or_create(user=self.request.user)[0]
