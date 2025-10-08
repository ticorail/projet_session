<template>
  <div>
    <h1>Nos Produits</h1>

    <div class="products">
      <div v-for="produit in produits" :key="produit.id" class="product-card">
        <h3>{{ produit.nom }}</h3>
        <p>Prix: {{ produit.prix }}$</p>
        <button @click="ajouter(produit)">Ajouter au panier</button>
      </div>
    </div>
  </div>
</template>

<script>
import { usePanierStore } from "@/stores/panier";

export default {
  name: "ProductsPage",
  setup() {
    const panierStore = usePanierStore();

    const produits = [
      { id: 1, nom: "Produit A", prix: 10 },
      { id: 2, nom: "Produit B", prix: 20 },
      { id: 3, nom: "Produit C", prix: 30 },
    ];

    const ajouter = (produit) => {
      panierStore.ajouterProduit(produit);
    };

    return { produits, ajouter };
  },
};
</script>

<style scoped>
.products {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}
.product-card {
  border: 1px solid #ccc;
  padding: 10px;
  width: 150px;
  border-radius: 5px;
  text-align: center;
}
button {
  margin-top: 5px;
  padding: 5px 10px;
  cursor: pointer;
}
</style>
