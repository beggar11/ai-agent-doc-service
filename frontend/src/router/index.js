import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/HomePage.vue'),
  },
  {
    path: '/documents/:id',
    name: 'document',
    component: () => import('../views/DocumentPage.vue'),
  },
  {
    path: '/search',
    name: 'search',
    component: () => import('../views/SearchPage.vue'),
  },
  {
    path: '/qa',
    name: 'qa',
    component: () => import('../views/QAPage.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
