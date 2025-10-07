import { defineStore } from "pinia";
import axios from "axios";

export const usePanierStore = defineStore("panier", {
  state: () => ({
    items: [],
    total: 0,
    loading: false,
  }),
  actions: {
    async fetchPanier() {
      this.loading = true;
      try {
        const res = await axios.get("http://127.0.0.1:8000/api/panier/");
        this.items = res.data.items;
        this.total = res.data.total;
      } catch (err) {
        console.error("Erreur API:", err);
      } finally {
        this.loading = false;
      }
    },

    async addItem(productId, quantity) {
      try {
        await axios.post("http://127.0.0.1:8000/api/panier/ajouter/", {
          product_id: productId,
          quantity: quantity,
        });
      } catch (err) {
        console.error("Erreur ajout au panier:", err);
      }
    },

    async removeItem(productId) {
      try {
        await axios.post("http://127.0.0.1:8000/api/panier/supprimer/", {
          product_id: productId,
        });
      } catch (err) {
        console.error("Erreur suppression du panier:", err);
      }
    },
  },
});
