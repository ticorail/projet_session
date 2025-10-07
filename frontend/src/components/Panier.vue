<template>
  <div class="panier-container">
    <h2>Mon Panier</h2>
    <div v-if="store.loading">Chargement...</div>
    <div v-else>
      <div v-if="store.items.length === 0">Votre panier est vide.</div>
      <ul>
        <li v-for="item in store.items" :key="item.id">
          <span>
            {{ item.nom }} - Quantité: {{ item.quantite }} - Prix:
            {{ item.prix }} $
          </span>
          <button @click="removeFromCart(item.id)">❌</button>
        </li>
      </ul>
      <p class="total">Total: {{ store.total }} $</p>
    </div>
  </div>
</template>

<script>
import { usePanierStore } from "../stores/panier";

export default {
  name: "PanierComponent",
  setup() {
    const store = usePanierStore();
    store.fetchPanier();

    const removeFromCart = async (id) => {
      await store.removeItem(id);
      await store.fetchPanier();
    };

    return { store, removeFromCart };
  },
};
</script>

<style>
.panier-container {
  max-width: 500px;
  margin: 30px auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background-color: #f9f9f9;
}

h2 {
  text-align: center;
  color: #2c3e50;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  margin: 10px 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #fff;
  padding: 8px 10px;
  border-radius: 4px;
  border: 1px solid #ddd;
}

button {
  padding: 4px 8px;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #369870;
}

.total {
  font-weight: bold;
  margin-top: 15px;
  text-align: right;
  color: #2c3e50;
}
</style>
