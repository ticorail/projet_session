<template>
  <div class="mini-cart" @click="goToPanier">
    <img src="@/assets/cart-icon.png" alt="Panier" class="cart-icon" />
    <span v-if="totalArticles > 0" class="badge">{{ totalArticles }}</span>
  </div>
</template>

<script>
import { usePanierStore } from "@/stores/panier";
import { computed } from "vue";
import { useRouter } from "vue-router";

export default {
  name: "MiniCartIcon",
  setup() {
    const panierStore = usePanierStore();
    const router = useRouter();

    const totalArticles = computed(() => panierStore.totalArticles);

    const goToPanier = () => {
      router.push("/panier");
    };

    return {
      totalArticles,
      goToPanier,
    };
  },
};
</script>

<style scoped>
.mini-cart {
  position: relative;
  cursor: pointer;
}
.cart-icon {
  width: 30px;
  height: 30px;
}
.badge {
  position: absolute;
  top: -5px;
  right: -5px;
  background-color: red;
  color: white;
  border-radius: 50%;
  padding: 2px 6px;
  font-size: 12px;
}
</style>
