<template>
  <div class="faq-page">
    <section class="hero-section">
      <div class="container">
        <h1>FAQ</h1>
        <p>Questions fréquemment posées</p>
      </div>
    </section>

    <section class="faq-section">
      <div class="container">
        <div class="faq-container">
          <div class="faq-item" v-for="(faq, index) in faqs" :key="index">
            <div class="faq-question" @click="toggleFaq(index)">
              <h3>{{ faq.question }}</h3>
              <i class="fas" :class="faq.open ? 'fa-chevron-up' : 'fa-chevron-down'"></i>
            </div>
            <div class="faq-answer" v-show="faq.open">
              <p>{{ faq.answer }}</p>
            </div>
          </div>
        </div>

        <div class="contact-cta">
          <h2>Vous ne trouvez pas la réponse ?</h2>
          <p>Notre équipe de support est là pour vous aider</p>
          <router-link to="/contact" class="cta-button">
            Contactez-nous
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'FaqPage',
  data() {
    return {
      faqs: [
        {
          question: "Quels sont les délais de livraison ?",
          answer: "Nos délais de livraison standard sont de 2 à 5 jours ouvrés. Pour la livraison express, comptez 24h. Les délais peuvent varier selon votre localisation et la période de l'année.",
          open: false
        },
        {
          question: "Quels moyens de paiement acceptez-vous ?",
          answer: "Nous acceptons les cartes bancaires (Visa, MasterCard, CB), PayPal, Apple Pay, Google Pay et les virements bancaires. Tous nos paiements sont sécurisés.",
          open: false
        },
        {
          question: "Comment puis-je retourner un article ?",
          answer: "Vous avez 30 jours pour retourner un article non utilisé et dans son emballage d'origine. Connectez-vous à votre compte, allez dans 'Mes commandes' et suivez le processus de retour.",
          open: false
        },
        {
          question: "Proposez-vous la livraison internationale ?",
          answer: "Oui, nous livrons dans plus de 50 pays. Les frais et délais de livraison varient selon la destination. Vous pouvez vérifier la disponibilité lors de la commande.",
          open: false
        },
        {
          question: "Comment créer un compte ?",
          answer: "Cliquez sur 'Connexion' en haut à droite, puis sur 'Créer un compte'. Remplissez le formulaire avec vos informations et validez votre email. C'est gratuit et rapide !",
          open: false
        },
        {
          question: "Que faire si mon colis est endommagé ?",
          answer: "Si vous recevez un colis endommagé, contactez-nous dans les 48h avec des photos du colis et des articles endommagés. Nous vous enverrons un remplacement immédiatement.",
          open: false
        }
      ]
    }
  },
  methods: {
    toggleFaq(index) {
      this.faqs[index].open = !this.faqs[index].open;
    }
  }
}
</script>

<style scoped>
.faq-page {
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

.faq-section {
  padding: 4rem 0;
}

.faq-container {
  max-width: 800px;
  margin: 0 auto 4rem;
}

.faq-item {
  background: white;
  border-radius: var(--radius);
  margin-bottom: 1rem;
  box-shadow: var(--shadow);
  overflow: hidden;
}

.faq-question {
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.faq-question:hover {
  background-color: var(--light);
}

.faq-question h3 {
  color: var(--dark);
  margin: 0;
  font-size: 1.1rem;
}

.faq-question i {
  color: var(--primary);
  transition: transform 0.3s ease;
}

.faq-answer {
  padding: 0 2rem 1.5rem;
}

.faq-answer p {
  color: var(--gray);
  line-height: 1.6;
  margin: 0;
}

.contact-cta {
  text-align: center;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 3rem 2rem;
  border-radius: var(--radius);
}

.contact-cta h2 {
  color: var(--dark);
  margin-bottom: 1rem;
}

.contact-cta p {
  color: var(--gray);
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.cta-button {
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  color: white;
  padding: 1rem 2rem;
  border-radius: 25px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
  display: inline-block;
}

.cta-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

@media (max-width: 768px) {
  .faq-question {
    padding: 1.5rem;
  }
  
  .faq-answer {
    padding: 0 1.5rem 1.5rem;
  }
  
  .hero-section h1 {
    font-size: 2rem;
  }
}
</style>