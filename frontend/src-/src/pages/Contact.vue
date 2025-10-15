<template>
  <div class="contact-page">
    <section class="hero">
      <div class="container">
        <div class="hero-content">
          <h1 class="hero-title">Contactez-nous</h1>
          <p class="hero-subtitle">Nous sommes là pour vous aider</p>
        </div>
      </div>
    </section>
    
    <section class="contact-content section">
      <div class="container">
        <div class="contact-grid">
          <div class="contact-info">
            <h2>Nos coordonnées</h2>
            <p class="contact-description">N'hésitez pas à nous contacter pour toute question ou demande d'information.</p>
            
            <div class="contact-items">
              <div class="contact-item">
                <div class="contact-icon">
                  <i class="fas fa-map-marker-alt"></i>
                </div>
                <div class="contact-details">
                  <h3>Adresse</h3>
                  <p>123 Rue du Commerce<br>75001 Paris, France</p>
                </div>
              </div>
              
              <div class="contact-item">
                <div class="contact-icon">
                  <i class="fas fa-phone"></i>
                </div>
                <div class="contact-details">
                  <h3>Téléphone</h3>
                  <p>+33 1 23 45 67 89</p>
                </div>
              </div>
              
              <div class="contact-item">
                <div class="contact-icon">
                  <i class="fas fa-envelope"></i>
                </div>
                <div class="contact-details">
                  <h3>Email</h3>
                  <p>contact@shopeasy.com</p>
                </div>
              </div>
              
              <div class="contact-item">
                <div class="contact-icon">
                  <i class="fas fa-clock"></i>
                </div>
                <div class="contact-details">
                  <h3>Horaires</h3>
                  <p>Lun - Ven: 9h-18h<br>Sam: 10h-17h</p>
                </div>
              </div>
            </div>

            <div class="social-links">
              <h3>Suivez-nous</h3>
              <div class="social-icons">
                <a href="#" class="social-link">
                  <i class="fab fa-facebook-f"></i>
                </a>
                <a href="#" class="social-link">
                  <i class="fab fa-instagram"></i>
                </a>
                <a href="#" class="social-link">
                  <i class="fab fa-twitter"></i>
                </a>
                <a href="#" class="social-link">
                  <i class="fab fa-linkedin-in"></i>
                </a>
              </div>
            </div>
          </div>
          
          <div class="contact-form-container">
            <div class="contact-form">
              <h2>Envoyez-nous un message</h2>
              <form @submit.prevent="submitContact">
                <div class="form-group">
                  <label for="name">Nom complet *</label>
                  <input 
                    type="text" 
                    id="name"
                    v-model="contactForm.name" 
                    placeholder="Votre nom complet" 
                    required
                  >
                </div>

                <div class="form-group">
                  <label for="email">Adresse email *</label>
                  <input 
                    type="email" 
                    id="email"
                    v-model="contactForm.email" 
                    placeholder="votre@email.com" 
                    required
                  >
                </div>

                <div class="form-group">
                  <label for="subject">Sujet *</label>
                  <input 
                    type="text" 
                    id="subject"
                    v-model="contactForm.subject" 
                    placeholder="Sujet de votre message" 
                    required
                  >
                </div>

                <div class="form-group">
                  <label for="message">Message *</label>
                  <textarea 
                    id="message"
                    v-model="contactForm.message" 
                    placeholder="Décrivez votre demande..." 
                    rows="6" 
                    required
                  ></textarea>
                </div>

                <button 
                  type="submit" 
                  class="submit-btn"
                  :class="{ loading: loading }"
                  :disabled="loading"
                >
                  <span v-if="loading">
                    <i class="fas fa-spinner fa-spin"></i>
                    Envoi en cours...
                  </span>
                  <span v-else>
                    <i class="fas fa-paper-plane"></i>
                    Envoyer le message
                  </span>
                </button>
              </form>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="map-section">
      <div class="container">
        <h2 class="section-title">Nous trouver</h2>
        <div class="map-placeholder">
          <i class="fas fa-map-marked-alt"></i>
          <h3>Carte interactive</h3>
          <p>123 Rue du Commerce, 75001 Paris</p>
          <button class="btn btn-outline">
            <i class="fas fa-directions"></i>
            Voir l'itinéraire
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'Contact',
  setup() {
    const loading = ref(false)
    const contactForm = ref({
      name: '',
      email: '',
      subject: '',
      message: ''
    })

    const submitContact = async () => {
      loading.value = true
      
      // Simulation d'envoi
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      alert('Message envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.')
      contactForm.value = { name: '', email: '', subject: '', message: '' }
      loading.value = false
    }

    return {
      contactForm,
      loading,
      submitContact
    }
  }
}
</script>

<style scoped>
.contact-grid {
  display: grid;
  grid-template-columns: 1fr 1.5fr;
  gap: 4rem;
}

.contact-info h2 {
  font-size: 2.5rem;
  margin-bottom: 1rem;
  color: var(--dark);
}

.contact-description {
  font-size: 1.1rem;
  color: var(--gray);
  margin-bottom: 3rem;
}

.contact-items {
  margin-bottom: 3rem;
}

.contact-item {
  display: flex;
  align-items: flex-start;
  gap: 1.5rem;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: white;
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  transition: var(--transition);
}

.contact-item:hover {
  transform: translateX(5px);
  box-shadow: var(--shadow-lg);
}

.contact-icon {
  width: 50px;
  height: 50px;
  background: var(--primary);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 1.2rem;
}

.contact-details h3 {
  margin-bottom: 0.5rem;
  color: var(--dark);
}

.contact-details p {
  color: var(--gray);
  line-height: 1.5;
}

.social-links h3 {
  margin-bottom: 1rem;
  color: var(--dark);
}

.social-icons {
  display: flex;
  gap: 1rem;
}

.social-link {
  width: 45px;
  height: 45px;
  background: var(--primary);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  text-decoration: none;
  transition: var(--transition);
}

.social-link:hover {
  background: var(--primary-dark);
  transform: translateY(-3px);
}

.contact-form-container {
  background: white;
  padding: 3rem;
  border-radius: var(--radius);
  box-shadow: var(--shadow-lg);
}

.contact-form h2 {
  font-size: 2rem;
  margin-bottom: 2rem;
  color: var(--dark);
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: var(--dark);
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 1rem;
  border: 2px solid #e2e8f0;
  border-radius: var(--radius);
  font-size: 1rem;
  transition: var(--transition);
  background: #f8fafc;
}

.form-group input:focus,
.form-group textarea:focus {
  border-color: var(--primary);
  background: white;
  outline: none;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.submit-btn {
  width: 100%;
  padding: 1rem 2rem;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
  color: white;
  border: none;
  border-radius: var(--radius);
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.submit-btn.loading {
  opacity: 0.7;
  cursor: not-allowed;
}

.map-section {
  background: var(--light);
  padding: 5rem 0;
}

.map-placeholder {
  height: 400px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: var(--radius);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: white;
  text-align: center;
}

.map-placeholder i {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.map-placeholder h3 {
  font-size: 1.5rem;
  margin-bottom: 0.5rem;
}

.map-placeholder p {
  margin-bottom: 2rem;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .contact-grid {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .contact-form-container {
    padding: 2rem;
  }
  
  .contact-item {
    flex-direction: column;
    text-align: center;
  }
}
</style>