<template>
  <div class="panier-container">
    <h1>🛒 Votre Panier</h1>

    <div v-if="items.length === 0" class="empty">Votre panier est vide.</div>

    <div v-else>
      <div v-for="item in items" :key="item.id" class="cart-item">
        <span>
          {{ item.nom }} - Quantité: {{ item.quantite }} - Prix:
          {{ item.prix }}$
        </span>
        <div class="buttons">
          <button @click="diminuer(item)">-</button>
          <button @click="augmenter(item)">+</button>
        </div>
      </div>

      <p class="total">Total: {{ totalPrix }}$</p>
      <button class="vider-btn" @click="viderPanier">Vider le panier</button>
    </div>
  </div>
</template>

<script>
import { usePanierStore } from "@/stores/panier";
import { computed } from "vue";

export default {
  name: "PanierPage",
  setup() {
    const panierStore = usePanierStore();

    const items = computed(() => panierStore.items);
    const totalArticles = computed(() => panierStore.totalArticles);
    const totalPrix = computed(() => panierStore.totalPrix);

    const augmenter = (item) => panierStore.ajouterProduit(item);
    const diminuer = (item) => panierStore.diminuerProduit(item);
    const viderPanier = () => panierStore.viderPanier();

    return {
      items,
      totalArticles,
      totalPrix,
      augmenter,
      diminuer,
      viderPanier,
    };
  },
};
</script>

<style scoped>
.panier-container {
  max-width: 500px;
  margin: 20px auto;
  padding: 15px;
  background-color: #fefefe;
  border: 1px solid #ccc;
  border-radius: 8px;
}

.cart-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.buttons button {
  margin-left: 5px;
  padding: 3px 8px;
  font-size: 14px;
  cursor: pointer;
}

.total {
  font-weight: bold;
  margin-top: 15px;
}

.vider-btn {
  margin-top: 10px;
  padding: 5px 10px;
  cursor: pointer;
}

.empty {
  text-align: center;
  color: #888;
  padding: 20px 0;
}
</style>
