from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import viewsets, generics, permissions
from ShopEasy.models import Produit, UserProfile
from ShopEasy.serializers import ProduitSerializer, UserProfileSerializer


# ===============================
# Interface admin produits
# ===============================
@login_required
def admin_interface(request):
    """Affiche l’interface admin personnalisée"""
    return render(request, 'admin.html')


# ===============================
# Profil utilisateur
# ===============================
@login_required
def profile_view(request):
    """Affiche et permet de modifier le profil utilisateur"""

    # Récupère ou crée le profil lié à l’utilisateur
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        # On met à jour les champs saisis (avec cohérence du modèle)
        profile.telephone = request.POST.get("telephone", profile.telephone)
        profile.adresse = request.POST.get("adresse", profile.adresse)
        profile.ville = request.POST.get("ville", profile.ville)
        profile.code_postal = request.POST.get("code_postal", profile.code_postal)
        profile.carte_numero = request.POST.get("carte_numero", profile.carte_numero)
        profile.carte_expiration = request.POST.get("carte_expiration", profile.carte_expiration)
        profile.carte_cvv = request.POST.get("carte_cvv", profile.carte_cvv)

        profile.save()
        messages.success(request, "Profil mis à jour avec succès !")
        return redirect("profile")

    return render(request, "profile/profile.html", {
        "profile": profile
    })


# ===============================
# API Produits
# ===============================
class ProduitViewSet(viewsets.ModelViewSet):
    """API endpoint pour gérer les produits"""
    queryset = Produit.objects.all().order_by('-date_creation')
    serializer_class = ProduitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# ===============================
# API Profil utilisateur
# ===============================
class UserProfileDetail(generics.RetrieveUpdateAPIView):
    """API pour voir ou modifier son profil"""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get_or_create(user=self.request.user)[0]
