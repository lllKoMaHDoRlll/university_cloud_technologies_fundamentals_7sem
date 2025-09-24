import ClientsTableView from '@/views/ClientsTable.view.vue'
import DepotsTableView from '@/views/DepotsTable.view.vue';
import { createRouter, createWebHistory } from 'vue-router'

const ClientsRouteItem = {
  path: '/clients',
  component: ClientsTableView,
};

const DepotsRouteItem = {
  path: '/depots',
  component: DepotsTableView,
};

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    ClientsRouteItem,
    DepotsRouteItem
  ],
})

export default router
