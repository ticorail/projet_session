import { defineStore } from "pinia";
import axios from "axios";

export const usePanierStore = defineStore("panier", {
  state: () => ({
    items: [],
  }),
  getters: {
    totalArticles: (state) =>
      state.items.reduce((acc, item) => acc + item.quantite, 0),
    totalPrix: (state) =>
      state.items.reduce((acc, item) => acc + item.prix * item.quantite, 0),
  },
  actions: {
    async fetchPanier() {
      try {
        const response = await axios.get("http://127.0.0.1:8000/api/panier/");
        this.items = response.data.items;
      } catch (err) {
        console.error("Erreur API:", err);
      }
    },
    async ajouterProduit(produit) {
      const index = this.items.findIndex((i) => i.id === produit.id);
      if (index !== -1) {
        this.items[index].quantite += 1;
      } else {
        this.items.push({ ...produit, quantite: 1 });
      }

      try {
        await axios.post("http://127.0.0.1:8000/api/panier/", {
          produit_id: produit.id,
          quantite: 1,
        });
      } catch (err) {
        console.error("Erreur API:", err);
      }
    },
    async supprimerProduit(item) {
      this.items = this.items.filter((i) => i.id !== item.id);

      try {
        await axios.delete(`http://127.0.0.1:8000/api/panier/${item.id}/`);
      } catch (err) {
        console.error("Erreur API:", err);
      }
    },
    async viderPanier() {
      this.items = [];

      try {
        await axios.delete("http://127.0.0.1:8000/api/panier/vider/");
      } catch (err) {
        console.error("Erreur API:", err);
      }
    },
  },
});
