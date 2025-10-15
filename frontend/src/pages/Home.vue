<template>
  <div>
    <!-- Hero Section -->
    <section class="hero fade-in">
      <div class="container">
        <div class="hero-content">
          <!-- Texte avec défilement animé -->
          <div class="animated-text">
            <h1 class="hero-title">
              <span class="text-wrapper">
                <span class="letters">Bienvenue sur ShopEasy</span>
              </span>
            </h1>
          </div>
          
          <p class="hero-subtitle">
            <span class="typing-text">Découvrez nos produits exclusifs et profitez de nos offres spéciales !</span>
          </p>
          
          <div class="hero-actions">
            <router-link to="/shop" class="btn btn-primary">Voir la boutique</router-link>
          </div>
        </div>
      </div>
    </section>

    <!-- Featured Products -->
    <section class="featured-products fade-in">
      <h2 class="section-title">Produits vedettes</h2>
      <div class="products-grid">
        <ProductCard 
          v-for="product in featuredProducts" 
          :key="product.id"
          :product="product"
          @add-to-cart="handleAddToCart"
        />
      </div>
    </section>
  </div>
</template>

<script>
import ProductCard from '../components/ProductCard.vue'

export default {
  name: 'Home',
  components: {
    ProductCard
  },
  data() {
    return {
      featuredProducts: [
        { id: 1, name: 'Produit 1', price: 25.00, icon: 'fas fa-cube' },
        { id: 2, name: 'Produit 2', price: 50.00, icon: 'fas fa-gem' },
        { id: 3, name: 'Produit 3', price: 75.00, icon: 'fas fa-star' },
        { id: 4, name: 'Produit 4', price: 100.00, icon: 'fas fa-crown' },
        { id: 5, name: 'Produit 5', price: 125.00, icon: 'fas fa-rocket' },
        { id: 6, name: 'Produit 6', price: 150.00, icon: 'fas fa-bolt' }
      ]
    }
  },
  mounted() {
    this.animateText()
    
    // Animation des cartes produits
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = '1'
          entry.target.style.transform = 'translateY(0)'
        }
      })
    }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' })

    this.$nextTick(() => {
      document.querySelectorAll('.product-card').forEach(card => {
        card.style.opacity = '0'
        card.style.transform = 'translateY(20px)'
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease'
        observer.observe(card)
      })
    })
  },
  methods: {
    handleAddToCart(product) {
      console.log('Ajouter au panier:', product)
    },
    animateText() {
      // Animation pour le titre principal
      const titleElement = document.querySelector('.letters')
      if (titleElement) {
        titleElement.style.opacity = '0'
        titleElement.style.transform = 'translateY(30px)'
        titleElement.style.transition = 'all 0.8s ease'
        
        setTimeout(() => {
          titleElement.style.opacity = '1'
          titleElement.style.transform = 'translateY(0)'
        }, 300)
      }

      // Animation typing pour le sous-titre
      const subtitleElement = document.querySelector('.typing-text')
      if (subtitleElement) {
        const text = subtitleElement.textContent
        subtitleElement.textContent = ''
        subtitleElement.style.opacity = '1'
        
        let i = 0
        const typeWriter = () => {
          if (i < text.length) {
            subtitleElement.textContent += text.charAt(i)
            i++
            setTimeout(typeWriter, 50)
          }
        }
        
        setTimeout(typeWriter, 800)
      }
    }
  }
}
</script>

<style scoped>
.hero {
  padding: 6rem 0;
  text-align: center;
  color: white;
  position: relative;
  overflow: hidden;
}

.hero-content {
  max-width: 800px;
  margin: 0 auto;
  position: relative;
  z-index: 2;
}

.animated-text {
  margin-bottom: 1.5rem;
}

.hero-title {
  font-size: 3.5rem;
  font-weight: 800;
  margin-bottom: 1.5rem;
  line-height: 1.2;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  min-height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.text-wrapper {
  display: inline-block;
  overflow: hidden;
}

.letters {
  display: inline-block;
  opacity: 0;
  transform: translateY(30px);
}

.hero-subtitle {
  font-size: 1.3rem;
  margin-bottom: 2.5rem;
  opacity: 0.95;
  font-weight: 500;
  min-height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.typing-text {
  opacity: 0;
}

.typing-text::after {
  content: '|';
  animation: blink 1s infinite;
}

@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}

.hero-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

/* Effet de particules flottantes */
.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3) 0%, transparent 50%),
    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.3) 0%, transparent 50%);
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0px) rotate(0deg);
  }
  50% {
    transform: translateY(-20px) rotate(180deg);
  }
}

.featured-products {
  padding: 5rem 0;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: var(--radius);
  margin: 2rem;
  box-shadow: var(--shadow-lg);
}

.section-title {
  text-align: center;
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 3rem;
  color: var(--dark);
  position: relative;
}

.section-title::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 4px;
  background: var(--secondary);
  border-radius: 2px;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2.5rem;
  padding: 0 2rem;
}

/* Animation supplémentaire pour le bouton */
.btn-primary {
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0% {
    transform: scale(1);
    box-shadow: 0 0 0 0 rgba(249, 115, 22, 0.7);
  }
  70% {
    transform: scale(1.05);
    box-shadow: 0 0 0 10px rgba(249, 115, 22, 0);
  }
  100% {
    transform: scale(1);
    box-shadow: 0 0 0 0 rgba(249, 115, 22, 0);
  }
}

/* Responsive */
@media (max-width: 768px) {
  .hero-title {
    font-size: 2.5rem;
    min-height: 100px;
  }
  
  .hero-subtitle {
    font-size: 1.1rem;
    min-height: 50px;
  }
  
  .featured-products {
    margin: 1rem;
  }
  
  .products-grid {
    grid-template-columns: 1fr;
    padding: 0 1rem;
  }
  
  .section-title {
    font-size: 2rem;
  }
}

@media (max-width: 480px) {
  .hero-title {
    font-size: 2rem;
    min-height: 80px;
  }
  
  .hero-subtitle {
    font-size: 1rem;
    min-height: 40px;
  }
}
</style>