// Fichier : src/router/index.js

import { createRouter, createWebHistory } from "vue-router";
// Import du composant renommé
import Products from "../components/ShopProducts.vue";
import PanierComponent from "../components/Panier.vue";

const routes = [
  // Utilisation du composant renommé
  { path: "/", component: Products },
  { path: "/panier", component: PanierComponent },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
