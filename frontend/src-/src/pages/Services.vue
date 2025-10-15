<template>
  <div class="services-page">
    <section class="hero-section">
      <div class="container">
        <h1>Nos Services</h1>
        <p>Des solutions complètes pour répondre à tous vos besoins d'achat</p>
      </div>
    </section>

    <section class="services-section">
      <div class="container">
        <div class="services-grid">
          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-shipping-fast"></i>
            </div>
            <h3>Livraison Rapide</h3>
            <p>Livraison express sous 24h dans toute la France. Suivi en temps réel de votre commande.</p>
          </div>

          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-shield-alt"></i>
            </div>
            <h3>Paiement Sécurisé</h3>
            <p>Transactions cryptées et protégées. Multiple moyens de paiement acceptés.</p>
          </div>

          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-headset"></i>
            </div>
            <h3>Support 24/7</h3>
            <p>Notre équipe est disponible 24h/24 et 7j/7 pour vous accompagner.</p>
          </div>

          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-undo-alt"></i>
            </div>
            <h3>Retour Facile</h3>
            <p>Retours gratuits sous 30 jours. Processus simplifié et rapide.</p>
          </div>

          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-tags"></i>
            </div>
            <h3>Promotions</h3>
            <p>Offres spéciales et réductions exclusives pour nos membres fidèles.</p>
          </div>

          <div class="service-card">
            <div class="service-icon">
              <i class="fas fa-mobile-alt"></i>
            </div>
            <h3>App Mobile</h3>
            <p>Application mobile disponible sur iOS et Android pour shopper partout.</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'ServicesPage'
}
</script>

<style scoped>
.services-page {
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

.services-section {
  padding: 4rem 0;
}

.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.service-card {
  background: white;
  padding: 2.5rem 2rem;
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  text-align: center;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.service-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

.service-icon {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.service-icon i {
  font-size: 2rem;
  color: white;
}

.service-card h3 {
  color: var(--dark);
  margin-bottom: 1rem;
  font-size: 1.3rem;
}

.service-card p {
  color: var(--gray);
  line-height: 1.6;
}

@media (max-width: 768px) {
  .services-grid {
    grid-template-columns: 1fr;
  }
  
  .hero-section h1 {
    font-size: 2rem;
  }
}
</style>