<template>
  <div class="products-container">
    <h2>Produits</h2>
    <ul>
      <li v-for="product in products" :key="product.id">
        <span> {{ product.nom }} - Prix: {{ product.prix }} $ </span>
        <button @click="addToCart(product.id)">Ajouter au panier</button>
      </li>
    </ul>
  </div>
</template>

<script>
import { usePanierStore } from "../stores/panier";

export default {
  name: "ProductsComponent", // <- nom multi-mots requis par ESLint
  data() {
    return {
      // Produits simulés pour la démo
      products: [
        { id: 1, nom: "Produit A", prix: 10 },
        { id: 2, nom: "Produit B", prix: 20 },
        { id: 3, nom: "Produit C", prix: 15 },
      ],
    };
  },
  setup() {
    const store = usePanierStore();

    const addToCart = (productId) => {
      // Vérifie si le produit existe déjà dans le panier
      const product = store.items.find((item) => item.id === productId);
      if (product) {
        product.quantite += 1;
      } else {
        const prod = {
          id: productId,
          nom: "Produit " + String.fromCharCode(64 + productId), // A, B, C
          quantite: 1,
          prix: store.items.find((i) => i.id === productId)?.prix || 10,
        };
        store.items.push(prod);
      }

      // Calcul du total
      store.total = store.items.reduce(
        (acc, item) => acc + item.prix * item.quantite,
        0
      );
    };

    return { addToCart, store };
  },
};
</script>

<style>
.products-container {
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

button {
  padding: 5px 10px;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #369870;
}
</style>
