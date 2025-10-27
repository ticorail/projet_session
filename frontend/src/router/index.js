import { createRouter, createWebHistory } from 'vue-router'

// Utiliser des imports relatifs au lieu de l'alias @
const Home = () => import('../pages/Home.vue')
const Shop = () => import('../pages/Shop.vue')
const Cart = () => import('../pages/Cart.vue')
const Login = () => import('../pages/login.vue')
const About = () => import('../pages/About.vue')
const Services = () => import('../pages/Services.vue')
const Blog = () => import('../pages/Blog.vue')
const Faq = () => import('../pages/FAQ.vue')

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
    component: About
  },
  {
    path: '/services',
    name: 'Services',
    component: Services
  },
  {
    path: '/blog',
    name: 'Blog',
    component: Blog
  },
  {
    path: '/faq',
    name: 'Faq',
    component: Faq
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router