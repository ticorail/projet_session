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

    async ajouter(produit_id, quantite = 1) {
      await axios.post("http://127.0.0.1:8000/api/panier/ajouter/", {
        produit_id,
        quantite,
      });
      await this.fetchPanier();
    },

    async modifier(produit_id, quantite) {
      await axios.patch("http://127.0.0.1:8000/api/panier/modifier/", {
        produit_id,
        quantite,
      });
      await this.fetchPanier();
    },

    async retirer(produit_id) {
      await axios.post("http://127.0.0.1:8000/api/panier/supprimer/", {
        produit_id,
      });
      await this.fetchPanier();
    },

    async vider() {
      await axios.post("http://127.0.0.1:8000/api/panier/vider/");
      await this.fetchPanier();
    },
  },
});
