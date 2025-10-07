from django.urls import path
from .views import PanierViewSet

panier_liste = PanierViewSet.as_view({'get': 'list'})
panier_ajouter = PanierViewSet.as_view({'post': 'ajouter'})
panier_retirer = PanierViewSet.as_view({'post': 'retirer'})
panier_vider = PanierViewSet.as_view({'post': 'vider'})

urlpatterns = [
    path('', panier_liste, name='panier'),
    path('ajouter/', panier_ajouter, name='panier-ajouter'),
    path('retirer/', panier_retirer, name='panier-retirer'),
    path('vider/', panier_vider, name='panier-vider'),
]
