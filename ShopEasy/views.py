from rest_framework import viewsets, permissions
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Produit
from .serializers import ProduitSerializer

# Vue pour l'interface d'administration
@login_required
def admin_interface(request):
    """Interface d'administration moderne"""
    return render(request, 'admin.html')

# ViewSet pour l'API
class ProduitViewSet(viewsets.ModelViewSet):
    """
    API endpoint qui permet de voir et modifier les produits
    """
    queryset = Produit.objects.all().order_by('-date_creation')
    serializer_class = ProduitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]