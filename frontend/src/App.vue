<template>
  <div id="app">
    <nav>
      <router-link to="/">Produits</router-link>
      <MiniCartIcon />
    </nav>
    <router-view />
  </div>
</template>

<script>
import MiniCartIcon from "./components/MiniCart.vue";

export default {
  name: "App",
  components: { MiniCartIcon },
};
</script>

<style>
nav {
  display: flex;
  justify-content: space-between;
  padding: 10px;
  background: #f7f7f7;
  align-items: center;
}
</style>
