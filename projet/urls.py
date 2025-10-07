from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Administration Ecommerce"
admin.site.site_title = "Panel d'administration" 
admin.site.index_title = "Tableau de bord"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('ShopEasy.urls')),  # ← ton app principale
     path('api/panier/', include('cart.urls')), 

    #  Ajoute cette ligne pour activer les pages de login/logout par défaut
    path('accounts/', include('django.contrib.auth.urls')),
]
