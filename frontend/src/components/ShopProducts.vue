<template>
  <div>
    <h1>Nos Produits</h1>

    <div v-if="loading" class="loading">Chargement des produits...</div>
    <div v-else-if="produits.length === 0" class="empty">
      Aucun produit trouvé. (Vérifiez l'Admin Django)
    </div>

    <div v-else class="products">
      <div v-for="produit in produits" :key="produit.id" class="product-card">
        <h3>{{ produit.nom }}</h3>
        <p>Prix: {{ produit.prix }}$</p>
        <button @click="ajouter(produit.id)">Ajouter au panier</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { usePanierStore } from "@/stores/panier";
import { ref, onMounted } from "vue";
import axios from "axios";

const panierStore = usePanierStore();
const produits = ref([]);
const loading = ref(true);

const loadProduits = async () => {
  try {
    const response = await axios.get("http://127.0.0.1:8000/api/produits/");
    produits.value = response.data;
    loading.value = false;
  } catch (error) {
    console.error("Erreur lors du chargement des produits:", error);
    loading.value = false;
  }
};

const ajouter = (produitId) => {
  panierStore.ajouterProduit(produitId, 1);
};

onMounted(() => {
  loadProduits();
  panierStore.fetchPanier();
});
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
.loading,
.empty {
  text-align: center;
  padding: 20px;
}
</style>
