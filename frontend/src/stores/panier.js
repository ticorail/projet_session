// Fichier : src/stores/panier.js

import { defineStore } from "pinia";
import axios from "axios";

axios.defaults.withCredentials = true;
const API_URL = "http://127.0.0.1:8000/api/panier/";

export const usePanierStore = defineStore("panier", {
  state: () => ({
    items: [],
  }),
  getters: {
    totalArticles: (state) =>
      state.items.reduce((acc, item) => acc + item.quantite, 0),
    totalPrix: (state) =>
      state.items
        .reduce((acc, item) => acc + item.produit.prix * item.quantite, 0)
        .toFixed(2),
  },
  actions: {
    async fetchPanier() {
      try {
        const response = await axios.get(API_URL);
        this.items = response.data.items;
      } catch (err) {
        console.error("Erreur API fetch panier:", err);
      }
    },

    async ajouterProduit(produitId, quantite = 1) {
      try {
        const response = await axios.post(API_URL + "ajouter/", {
          produit_id: produitId,
          quantite: quantite,
        });
        this.items = response.data.items; // Utilisation de response.data
      } catch (err) {
        console.error("Erreur API ajouter produit:", err);
      }
    },

    async diminuerProduit(produitId) {
      try {
        const item = this.items.find((i) => i.produit.id === produitId);

        if (item && item.quantite > 1) {
          const response = await axios.patch(API_URL + "modifier/", {
            produit_id: produitId,
            quantite: item.quantite - 1,
          });
          this.items = response.data.items;
        } else if (item && item.quantite === 1) {
          await this.supprimerProduit(produitId);
        }
      } catch (err) {
        console.error("Erreur API diminuer produit:", err);
      }
    },

    async supprimerProduit(produitId) {
      try {
        const response = await axios.delete(API_URL + "supprimer/", {
          data: { produit_id: produitId },
          headers: { "Content-Type": "application/json" },
        });
        this.items = response.data.items; // Utilisation de response.data
      } catch (err) {
        console.error("Erreur API supprimer produit:", err);
      }
    },

    async viderPanier() {
      try {
        const response = await axios.post(API_URL + "vider/");
        this.items = response.data.items;
      } catch (err) {
        console.error("Erreur API vider panier:", err);
      }
    },
  },
});
