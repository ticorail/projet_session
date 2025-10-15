<template>
  <div class="login-page">
    <!-- Main Login Section seulement - PAS de navbar -->
    <main class="login-main">
      <div class="login-container">
        <!-- Glassmorphism Card -->
        <div class="login-card">
          <!-- Header avec onglets -->
          <div class="login-header">
            <div class="tab-buttons">
              <button 
                @click="showSignup = false" 
                :class="['tab-btn', { active: !showSignup }]"
              >
                <i class="fas fa-sign-in-alt"></i>
                Connexion
              </button>
              <button 
                @click="showSignup = true" 
                :class="['tab-btn', { active: showSignup }]"
              >
                <i class="fas fa-user-plus"></i>
                Inscription
              </button>
            </div>
          </div>

          <!-- Login Form -->
          <form v-if="!showSignup" @submit.prevent="handleLogin" class="login-form">
            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-user"></i>
                <input 
                  v-model="loginForm.username" 
                  type="text" 
                  placeholder="Nom d'utilisateur ou email" 
                  class="form-input"
                  required 
                />
              </div>
            </div>

            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-lock"></i>
                <input 
                  v-model="loginForm.password" 
                  :type="showPassword ? 'text' : 'password'" 
                  placeholder="Mot de passe" 
                  class="form-input"
                  required 
                />
                <button 
                  type="button" 
                  @click="showPassword = !showPassword" 
                  class="password-toggle"
                >
                  <i :class="showPassword ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                </button>
              </div>
            </div>

            <div class="form-options">
              <label class="remember-me">
                <input type="checkbox" v-model="rememberMe" />
                <span class="checkmark"></span>
                Se souvenir de moi
              </label>
              <a href="#" class="forgot-password">Mot de passe oublié ?</a>
            </div>

            <button 
              type="submit" 
              class="submit-btn"
              :class="{ loading: loading }"
              :disabled="loading"
            >
              <span v-if="loading">
                <i class="fas fa-spinner fa-spin"></i>
                Connexion...
              </span>
              <span v-else>
                <i class="fas fa-sign-in-alt"></i>
                Se connecter
              </span>
            </button>

            <!-- Social Login -->
            <div class="social-login">
              <p class="divider">ou continuer avec</p>
              <div class="social-buttons">
                <button type="button" class="social-btn google">
                  <i class="fab fa-google"></i>
                  Google
                </button>
                <button type="button" class="social-btn facebook">
                  <i class="fab fa-facebook-f"></i>
                  Facebook
                </button>
              </div>
            </div>
          </form>

          <!-- Signup Form -->
          <form v-else @submit.prevent="handleSignup" class="login-form">
            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-user"></i>
                <input 
                  v-model="signupForm.username" 
                  type="text" 
                  placeholder="Nom d'utilisateur" 
                  class="form-input"
                  required 
                />
              </div>
            </div>

            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-envelope"></i>
                <input 
                  v-model="signupForm.email" 
                  type="email" 
                  placeholder="Adresse email" 
                  class="form-input"
                  required 
                />
              </div>
            </div>

            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-lock"></i>
                <input 
                  v-model="signupForm.password" 
                  :type="showPassword ? 'text' : 'password'" 
                  placeholder="Mot de passe" 
                  class="form-input"
                  required 
                />
                <button 
                  type="button" 
                  @click="showPassword = !showPassword" 
                  class="password-toggle"
                >
                  <i :class="showPassword ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                </button>
              </div>
            </div>

            <div class="form-group">
              <div class="input-with-icon">
                <i class="fas fa-lock"></i>
                <input 
                  v-model="signupForm.password2" 
                  type="password" 
                  placeholder="Confirmer le mot de passe" 
                  class="form-input"
                  required 
                />
              </div>
            </div>

            <div class="form-checkbox">
              <label>
                <input type="checkbox" v-model="acceptTerms" required />
                <span class="checkmark"></span>
                J'accepte les <a href="#" class="terms-link">conditions d'utilisation</a>
              </label>
            </div>

            <button 
              type="submit" 
              class="submit-btn"
              :class="{ loading: loading }"
              :disabled="loading"
            >
              <span v-if="loading">
                <i class="fas fa-spinner fa-spin"></i>
                Création du compte...
              </span>
              <span v-else>
                <i class="fas fa-user-plus"></i>
                Créer un compte
              </span>
            </button>
          </form>

          <!-- Error Message -->
          <div v-if="error" class="error-message">
            <i class="fas fa-exclamation-circle"></i>
            {{ error }}
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'Login',
  setup() {
    const router = useRouter()
    const showSignup = ref(false)
    const showPassword = ref(false)
    const loading = ref(false)
    const error = ref('')
    const rememberMe = ref(false)
    const acceptTerms = ref(false)

    const loginForm = ref({ 
      username: '', 
      password: '' 
    })

    const signupForm = ref({ 
      username: '', 
      email: '', 
      password: '', 
      password2: '' 
    })

    const handleLogin = async () => {
      error.value = ''
      loading.value = true

      // Simulation d'appel API
      await new Promise(resolve => setTimeout(resolve, 1500))

      if (loginForm.value.username && loginForm.value.password) {
        // Redirection après connexion réussie
        router.push('/')
      } else {
        error.value = 'Veuillez remplir tous les champs.'
      }

      loading.value = false
    }

    const handleSignup = async () => {
      error.value = ''

      if (signupForm.value.password !== signupForm.value.password2) {
        error.value = 'Les mots de passe ne correspondent pas.'
        return
      }

      if (signupForm.value.password.length < 6) {
        error.value = 'Le mot de passe doit contenir au moins 6 caractères.'
        return
      }

      loading.value = true
      await new Promise(resolve => setTimeout(resolve, 1500))

      if (signupForm.value.username && signupForm.value.email && signupForm.value.password) {
        showSignup.value = false
        error.value = ''
        signupForm.value = { username: '', email: '', password: '', password2: '' }
        // Redirection ou message de succès
        router.push('/')
      } else {
        error.value = 'Veuillez remplir tous les champs.'
      }

      loading.value = false
    }

    return {
      showSignup,
      showPassword,
      loading,
      error,
      rememberMe,
      acceptTerms,
      loginForm,
      signupForm,
      handleLogin,
      handleSignup
    }
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-main {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh; /* Prend toute la hauteur de l'écran */
  padding: 2rem;
}

.login-container {
  width: 100%;
  max-width: 450px;
}

.login-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 2.5rem;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.login-header {
  margin-bottom: 2rem;
}

.tab-buttons {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  background: #f8fafc;
  border-radius: 12px;
  padding: 4px;
}

.tab-btn {
  padding: 0.75rem 1rem;
  border: none;
  background: transparent;
  border-radius: 8px;
  font-weight: 600;
  color: #64748b;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.tab-btn.active {
  background: white;
  color: var(--primary);
  box-shadow: var(--shadow);
}

.login-form {
  space-y: 1.5rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

.input-with-icon {
  position: relative;
  display: flex;
  align-items: center;
}

.input-with-icon i:first-child {
  position: absolute;
  left: 1rem;
  color: #64748b;
  z-index: 1;
}

.form-input {
  width: 100%;
  padding: 1rem 1rem 1rem 3rem;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  font-size: 1rem;
  background: white;
  transition: all 0.3s ease;
}

.form-input:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  outline: none;
}

.password-toggle {
  position: absolute;
  right: 1rem;
  background: none;
  border: none;
  color: #64748b;
  cursor: pointer;
  transition: color 0.3s ease;
}

.password-toggle:hover {
  color: var(--primary);
}

.form-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
  font-size: 0.9rem;
}

.remember-me {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
}

.forgot-password {
  color: var(--primary);
  text-decoration: none;
  font-weight: 500;
}

.forgot-password:hover {
  text-decoration: underline;
}

.submit-btn {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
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

.social-login {
  margin-top: 2rem;
  padding-top: 2rem;
  border-top: 1px solid #e2e8f0;
}

.divider {
  text-align: center;
  color: #64748b;
  font-size: 0.9rem;
  margin-bottom: 1rem;
  position: relative;
}

.divider::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  width: 30%;
  height: 1px;
  background: #e2e8f0;
}

.divider::after {
  content: '';
  position: absolute;
  right: 0;
  top: 50%;
  width: 30%;
  height: 1px;
  background: #e2e8f0;
}

.social-buttons {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.social-btn {
  padding: 0.75rem;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  font-weight: 500;
}

.social-btn.google:hover {
  border-color: #db4437;
  color: #db4437;
}

.social-btn.facebook:hover {
  border-color: #4267B2;
  color: #4267B2;
}

.form-checkbox {
  margin-bottom: 1.5rem;
}

.form-checkbox label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
  font-size: 0.9rem;
}

.terms-link {
  color: var(--primary);
  text-decoration: none;
}

.terms-link:hover {
  text-decoration: underline;
}

.error-message {
  margin-top: 1rem;
  padding: 1rem;
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 10px;
  color: #dc2626;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
}

/* Responsive */
@media (max-width: 768px) {
  .login-main {
    padding: 1rem;
  }
  
  .login-card {
    padding: 2rem;
  }
  
  .social-buttons {
    grid-template-columns: 1fr;
  }
  
  .form-options {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
}
</style>