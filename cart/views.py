from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Panier, ArticlePanier
from ShopEasy.models import Produit
from .serializers import PanierSerializer


class PanierViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]

    # ========== 1️⃣ LISTER LE PANIER ==========
    def list(self, request):
        panier, _ = Panier.objects.get_or_create(user=request.user)
        serializer = PanierSerializer(panier)
        return Response(serializer.data)

    # ========== 2️⃣ AJOUTER UN PRODUIT ==========
    def ajouter(self, request):
        produit_id = request.data.get("produit_id")
        quantite = int(request.data.get("quantite", 1))

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            produit = Produit.objects.get(id=produit_id)
        except Produit.DoesNotExist:
            return Response({"error": "Produit introuvable"}, status=status.HTTP_404_NOT_FOUND)

        panier, _ = Panier.objects.get_or_create(user=request.user)
        article, created = ArticlePanier.objects.get_or_create(panier=panier, produit=produit)

        # Si l'article existe déjà, on incrémente la quantité
        if not created:
            article.quantite += quantite
        else:
            article.quantite = quantite
        article.save()

        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)

    # ========== 3️⃣ SUPPRIMER UN PRODUIT ==========
    def supprimer(self, request):
        produit_id = request.data.get("produit_id")

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

        panier, _ = Panier.objects.get_or_create(user=request.user)
        try:
            article = ArticlePanier.objects.get(panier=panier, produit_id=produit_id)
            article.delete()
        except ArticlePanier.DoesNotExist:
            return Response({"error": "Article non trouvé"}, status=status.HTTP_404_NOT_FOUND)

        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)

    # ========== 4️⃣ MODIFIER LA QUANTITÉ ==========
    def modifier(self, request):
        produit_id = request.data.get("produit_id")
        nouvelle_quantite = int(request.data.get("quantite", 1))

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

        panier, _ = Panier.objects.get_or_create(user=request.user)

        try:
            article = ArticlePanier.objects.get(panier=panier, produit_id=produit_id)
            if nouvelle_quantite <= 0:
                article.delete()
            else:
                article.quantite = nouvelle_quantite
                article.save()
        except ArticlePanier.DoesNotExist:
            return Response({"error": "Article non trouvé"}, status=status.HTTP_404_NOT_FOUND)

        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)

    # ========== 5️⃣ VIDER LE PANIER ==========
    def vider(self, request):
        panier, _ = Panier.objects.get_or_create(user=request.user)
        panier.items.all().delete()
        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)
