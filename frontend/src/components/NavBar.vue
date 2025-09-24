<script setup>
import navbarItems from '@/navbarItems';
import { RouterLink } from 'vue-router';

</script>

<template>
  <div class="w-full flex gap-3 py-2 px-4 navbar">
    <RouterLink
      :to="item.route"
      v-for="item in navbarItems"
      :key="item.route"
      class="router-link px-4 py-2"
    >
      {{ item.label }}
    </RouterLink>
  </div>
</template>

<style scoped>
.navbar {
  border-bottom: 1px solid #27272a;
}

.router-link {
  text-decoration: none;
  color: inherit;
  border-radius: 0.5em;
  background-color: #323236;
}
</style>
