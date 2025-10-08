<template>
  <div class="panier-container">
    <h2>Mon Panier</h2>

    <div v-if="store.items.length === 0">Votre panier est vide.</div>

    <ul v-else>
      <li v-for="item in store.items" :key="item.id">
        <span>
          {{ item.produit ? item.produit.nom : item.nom }} - Quantité:
          {{ item.quantite }} - Prix:
          {{ item.produit ? item.produit.prix : item.prix }} $
        </span>

        <div class="buttons">
          <button @click="diminuer(item)">-</button>
          <button @click="augmenter(item)">+</button>
          <button @click="retirer(item)">Supprimer</button>
        </div>
      </li>
    </ul>

    <div v-if="store.items.length > 0" class="total">
      Total: {{ store.total }} $
    </div>

    <button v-if="store.items.length > 0" @click="vider">
      Vider le panier
    </button>
  </div>
</template>

<script>
import { usePanierStore } from "../stores/panier";

export default {
  name: "PanierComponent",
  setup() {
    const store = usePanierStore();

    const augmenter = (item) => {
      item.quantite += 1;
      calculerTotal();
    };

    const diminuer = (item) => {
      if (item.quantite > 1) {
        item.quantite -= 1;
      } else {
        retirer(item);
      }
      calculerTotal();
    };

    const retirer = (item) => {
      store.items = store.items.filter((i) => i.id !== item.id);
      calculerTotal();
    };

    const vider = () => {
      store.items = [];
      store.total = 0;
    };

    const calculerTotal = () => {
      store.total = store.items.reduce((acc, item) => {
        const prix = item.produit ? item.produit.prix : item.prix;
        return acc + prix * item.quantite;
      }, 0);
    };

    return { store, augmenter, diminuer, retirer, vider };
  },
};
</script>

<style>
.panier-container {
  max-width: 600px;
  margin: 30px auto;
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
  background-color: #f3f3f3;
  padding: 10px;
  border-radius: 4px;
}

.buttons button {
  margin-left: 5px;
  padding: 3px 8px;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.buttons button:hover {
  background-color: #369870;
}

.total {
  font-weight: bold;
  margin-top: 15px;
}

button {
  margin-top: 15px;
  padding: 5px 10px;
  background-color: #ff4d4f;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #cc0000;
}
</style>
