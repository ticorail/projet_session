from django.urls import path
from .views import PanierViewSet

panier_liste = PanierViewSet.as_view({'get': 'list'})
panier_ajouter = PanierViewSet.as_view({'post': 'ajouter'})
panier_supprimer = PanierViewSet.as_view({'delete': 'supprimer'})
panier_modifier = PanierViewSet.as_view({'patch': 'modifier'})
panier_vider = PanierViewSet.as_view({'post': 'vider'})

urlpatterns = [
    path('', panier_liste, name='panier'),
    path('ajouter/', panier_ajouter, name='panier-ajouter'),
    path('supprimer/', panier_supprimer, name='panier-supprimer'),
    path('modifier/', panier_modifier, name='panier-modifier'),
    path('vider/', panier_vider, name='panier-vider'),
]
