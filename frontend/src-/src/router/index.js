import { createRouter, createWebHistory } from 'vue-router'
import Home from '@/pages/Home.vue'
import Shop from '@/pages/Shop.vue'
import Cart from '@/pages/Cart.vue'
import Login from '@/pages/Login.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/shop',
    name: 'Shop',
    component: Shop
  },
  {
    path: '/cart',
    name: 'Cart',
    component: Cart
  },
  {
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('@/pages/About.vue')
  },
  {
    path: '/services',
    name: 'Services',
    component: () => import('@/pages/Services.vue')
  },
  {
    path: '/blog',
    name: 'Blog',
    component: () => import('@/pages/Blog.vue')
  },
  {
    path: '/faq',
    name: 'Faq',
    component: () => import('@/pages/Faq.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router