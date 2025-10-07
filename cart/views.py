from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import Panier, ArticlePanier
from ShopEasy.models import Produit
from .serializers import PanierSerializer


class PanierViewSet(viewsets.ViewSet):

    def _get_user_or_none(self, request):
        """Retourne l’utilisateur s’il est connecté, sinon None."""
        return request.user if request.user.is_authenticated else None

    def list(self, request):
        user = self._get_user_or_none(request)
        if user:
            panier, _ = Panier.objects.get_or_create(user=user)
        else:
            # Panier temporaire pour utilisateur anonyme
            panier = Panier(user=None)
            panier.save()

        serializer = PanierSerializer(panier)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def ajouter(self, request):
        user = self._get_user_or_none(request)
        if not user:
            return Response({"error": "Vous devez être connecté pour ajouter un produit."}, status=401)

        produit_id = request.data.get('produit_id')
        quantite = int(request.data.get('quantite', 1))
        produit = get_object_or_404(Produit, id=produit_id)

        panier, _ = Panier.objects.get_or_create(user=user)
        article, created = ArticlePanier.objects.get_or_create(panier=panier, produit=produit)
        article.quantite = article.quantite + quantite if not created else quantite
        article.save()

        return Response({"message": "Produit ajouté au panier."}, status=200)

    @action(detail=False, methods=['post'])
    def retirer(self, request):
        user = self._get_user_or_none(request)
        if not user:
            return Response({"error": "Vous devez être connecté."}, status=401)

        panier = get_object_or_404(Panier, user=user)
        produit_id = request.data.get('produit_id')
        panier.items.filter(produit_id=produit_id).delete()
        return Response({"message": "Produit retiré du panier."}, status=200)

    @action(detail=False, methods=['post'])
    def vider(self, request):
        user = self._get_user_or_none(request)
        if not user:
            return Response({"error": "Vous devez être connecté."}, status=401)

        panier = get_object_or_404(Panier, user=user)
        panier.items.all().delete()
        return Response({"message": "Panier vidé."}, status=200)
