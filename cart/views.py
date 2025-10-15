from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Panier, ArticlePanier
from ShopEasy.models import Produit
from .serializers import PanierSerializer
from django.contrib.auth.models import AnonymousUser # Import nécessaire


class PanierViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def _get_or_create_panier(self, request):
        # 1. Utilisateur CONNECTÉ
        if request.user.is_authenticated:
            return Panier.objects.get_or_create(user=request.user)

        # 2. Utilisateur ANONYME
        else:
            # S'assure qu'une clé de session existe pour stocker l'ID du panier
            if not request.session.session_key:
                request.session.create()

            panier_id = request.session.get('guest_panier_id')
            
            if panier_id:
                try:
                    # Tente de récupérer le panier lié à cet ID et vérifie qu'il est bien anonyme (user=None)
                    panier = Panier.objects.get(id=panier_id, user__isnull=True)
                    return panier, False
                except Panier.DoesNotExist:
                    # L'ID de session n'est plus valide (le panier a été supprimé)
                    pass
            
            # Si le panier n'est pas trouvé ou s'il n'y a pas d'ID en session valide, on en crée un nouveau
            panier = Panier.objects.create(user=None)
            
            # Stocke l'ID du nouveau panier anonyme dans la session
            request.session['guest_panier_id'] = panier.id
            request.session.modified = True

            return panier, True


    # ========== 1️⃣ LISTER LE PANIER ==========
    def list(self, request):
        panier, _ = self._get_or_create_panier(request)
        serializer = PanierSerializer(panier)
        return Response(serializer.data)

    # ========== 2️⃣ AJOUTER UN PRODUIT ==========
    def ajouter(self, request):
        panier, _ = self._get_or_create_panier(request)
        
        produit_id = request.data.get("produit_id")
        quantite = int(request.data.get("quantite", 1))

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            produit = Produit.objects.get(id=produit_id)
        except Produit.DoesNotExist:
            return Response({"error": "Produit introuvable"}, status=status.HTTP_404_NOT_FOUND)

        article, created = ArticlePanier.objects.get_or_create(panier=panier, produit=produit)

        if not created:
            article.quantite += quantite
        else:
            article.quantite = quantite
        article.save()

        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)
    
    # ========== 3️⃣ SUPPRIMER UN PRODUIT ==========
    def supprimer(self, request):
        panier, _ = self._get_or_create_panier(request)
        produit_id = request.data.get("produit_id")

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            article = ArticlePanier.objects.get(panier=panier, produit_id=produit_id)
            article.delete()
        except ArticlePanier.DoesNotExist:
            return Response({"error": "Article non trouvé"}, status=status.HTTP_404_NOT_FOUND)

        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)

    # ========== 4️⃣ MODIFIER LA QUANTITÉ ==========
    def modifier(self, request):
        panier, _ = self._get_or_create_panier(request)
        produit_id = request.data.get("produit_id")
        nouvelle_quantite = int(request.data.get("quantite", 1))

        if not produit_id:
            return Response({"error": "produit_id requis"}, status=status.HTTP_400_BAD_REQUEST)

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
        panier, _ = self._get_or_create_panier(request)
        panier.items.all().delete()
        return Response(PanierSerializer(panier).data, status=status.HTTP_200_OK)