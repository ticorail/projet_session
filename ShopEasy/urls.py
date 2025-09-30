from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProduitViewSet, admin_interface

# Création du router pour l'API
router = DefaultRouter()
router.register(r'produits', ProduitViewSet)

urlpatterns = [
    # Interface d'administration moderne
    path('', admin_interface, name='admin_interface'),
    
    # API REST
    path('api/', include(router.urls)),
    
    # Authentification API
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework'))
]