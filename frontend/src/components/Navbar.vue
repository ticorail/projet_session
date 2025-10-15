<template>
  <header>
    <div class="container">
      <nav class="navbar">
        <router-link to="/" class="logo">
          <i class="fas fa-shopping-bag"></i>
          ShopEasy
        </router-link>
        
        <ul class="nav-links">
          <li>
            <router-link to="/" class="nav-link" exact-active-class="active">
              Accueil
            </router-link>
          </li>
          <li>
            <router-link to="/shop" class="nav-link" active-class="active">
              Boutique
            </router-link>
          </li>
          <li>
            <router-link to="/about" class="nav-link" active-class="active">
              À propos
            </router-link>
          </li>
          <li>
            <router-link to="/services" class="nav-link" active-class="active">
              Services
            </router-link>
          </li>
          <li>
            <router-link to="/blog" class="nav-link" active-class="active">
              Blog
            </router-link>
          </li>
          <li>
            <router-link to="/faq" class="nav-link" active-class="active">
              FAQ
            </router-link>
          </li>
        </ul>
        
        <div class="nav-actions">
          <router-link to="/cart" class="nav-link cart-link" active-class="active">
            <i class="fas fa-shopping-cart"></i>
            Panier
          </router-link>
          <router-link to="/login" class="login-btn">
            Connexion
          </router-link>
        </div>
      </nav>
    </div>
  </header>
</template>

<script>
export default {
  name: 'Navbar'
}
</script>

<style scoped>
header {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  box-shadow: var(--shadow);
  position: sticky;
  top: 0;
  z-index: 100;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 0;
}

.logo {
  font-size: 2rem;
  font-weight: 800;
  color: var(--primary);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  text-decoration: none;
}

.logo i {
  color: var(--secondary);
  font-size: 2.2rem;
}

.nav-links {
  display: flex;
  gap: 2rem;
  list-style: none;
  margin: 0;
  padding: 0;
}

.nav-link {
  font-weight: 600;
  color: var(--dark);
  text-decoration: none;
  padding: 0.5rem 1rem;
  border-radius: var(--radius);
  transition: var(--transition);
  position: relative;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.nav-link:hover {
  color: var(--primary);
  background: rgba(59, 130, 246, 0.1);
}

.nav-link.active {
  color: var(--primary);
  background: rgba(59, 130, 246, 0.15);
}

.nav-actions {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.cart-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.login-btn {
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  color: white;
  padding: 0.6rem 1.5rem;
  border-radius: 25px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
  border: none;
  cursor: pointer;
}

.login-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

/* Responsive */
@media (max-width: 1024px) {
  .nav-links {
    gap: 1rem;
  }
}

@media (max-width: 768px) {
  .navbar {
    flex-direction: column;
    gap: 1.5rem;
    padding: 1rem 0;
  }
  
  .nav-links {
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.8rem;
  }
  
  .nav-actions {
    flex-direction: column;
    gap: 0.8rem;
  }
  
  .nav-link {
    padding: 0.4rem 0.8rem;
    font-size: 0.9rem;
  }
}

@media (max-width: 480px) {
  .nav-links {
    flex-direction: column;
    text-align: center;
    gap: 0.5rem;
  }
  
  .logo {
    font-size: 1.6rem;
  }
  
  .logo i {
    font-size: 1.8rem;
  }
}
</style>