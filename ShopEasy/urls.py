from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProduitViewSet,
    admin_interface,
    profile_view,
    UserProfileDetail,
)

# Router DRF pour l’API Produits
router = DefaultRouter()
router.register(r'produits', ProduitViewSet)

urlpatterns = [
    # Interface admin produits (ton admin.html custom)
    path('', admin_interface, name='admin_interface'),

    # Profil utilisateur (page web avec formulaire)
    path('profile/', profile_view, name='profile'),

    # API Produits
    path('api/', include(router.urls)),

    # API Profil utilisateur
    path('api/profile/', UserProfileDetail.as_view(), name='api-profile'),

    # Auth API (login/logout DRF)
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
