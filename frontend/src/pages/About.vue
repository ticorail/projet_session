<template>
  <div class="about-page">
    <section class="hero-section">
      <div class="container">
        <h1>À propos de Shoplaxy</h1>
        <p>Votre partenaire de confiance pour une expérience d'achat exceptionnelle</p>
      </div>
    </section>

    <section class="content-section">
      <div class="container">
        <div class="grid-layout">
          <div class="text-content">
            <h2>Notre Histoire</h2>
            <p>
              Fondé en 2020, Shoplaxy est né d'une vision simple : révolutionner 
              l'expérience d'achat en ligne en offrant une plateforme intuitive, 
              sécurisée et centrée sur l'utilisateur.
            </p>
            <p>
              Aujourd'hui, nous sommes fiers de servir des milliers de clients 
              à travers le monde avec notre engagement indéfectible envers 
              la qualité et le service client.
            </p>
            
            <h2>Notre Mission</h2>
            <p>
              Rendre le commerce en ligne accessible à tous, en proposant 
              des produits de qualité avec une expérience utilisateur fluide 
              et sécurisée.
            </p>
          </div>
          
          <div class="image-content">
            <div class="stats-card">
              <div class="stat-item">
                <h3>50K+</h3>
                <p>Clients satisfaits</p>
              </div>
              <div class="stat-item">
                <h3>10K+</h3>
                <p>Produits disponibles</p>
              </div>
              <div class="stat-item">
                <h3>95%</h3>
                <p>Clients fidèles</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'AboutPage'
}
</script>

<style scoped>
.about-page {
  min-height: 100vh;
}

.hero-section {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 4rem 0;
  text-align: center;
}

.hero-section h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.hero-section p {
  font-size: 1.2rem;
  opacity: 0.9;
}

.content-section {
  padding: 4rem 0;
}

.grid-layout {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 4rem;
  align-items: start;
}

.text-content h2 {
  color: var(--primary);
  margin: 2rem 0 1rem 0;
}

.text-content h2:first-child {
  margin-top: 0;
}

.text-content p {
  line-height: 1.6;
  margin-bottom: 1rem;
  color: var(--dark);
}

.stats-card {
  background: white;
  padding: 2rem;
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  text-align: center;
}

.stat-item {
  margin: 2rem 0;
}

.stat-item h3 {
  font-size: 2.5rem;
  color: var(--primary);
  margin-bottom: 0.5rem;
}

.stat-item p {
  color: var(--gray);
  font-weight: 500;
}

@media (max-width: 768px) {
  .grid-layout {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .hero-section h1 {
    font-size: 2rem;
  }
}
</style>