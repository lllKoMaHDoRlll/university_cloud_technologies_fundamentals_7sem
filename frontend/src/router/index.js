import ClientsTableView from '@/views/ClientsTable.view.vue'
import { createRouter, createWebHistory } from 'vue-router'

const ClientsRouteItem = {
  path: '/clients',
  component: ClientsTableView,
}

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    ClientsRouteItem,
  ],
})

export default router
