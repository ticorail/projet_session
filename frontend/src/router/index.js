import { createRouter, createWebHistory } from "vue-router";
import Products from "../components/Products.vue";
import PanierComponent from "../components/Panier.vue";

const routes = [
  { path: "/", component: Products },
  { path: "/panier", component: PanierComponent },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
