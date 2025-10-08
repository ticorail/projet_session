
# 🛒 Frontend – Guide d’installation et de configuration (Vue.js)

## 📦 1️⃣ Prérequis

Avant de commencer, assurez-vous d’avoir installé sur votre poste :

- **Node.js** (version 18 ou plus)  
  Vérifiez avec :
  ```bash
  node -v
````

* **npm** (inclus avec Node)

  ```bash
  npm -v
  ```
* **Vue CLI**

  ```bash
  npm install -g @vue/cli
  ```

---

## ⚙️ 2️⃣ Installation du projet frontend

Dans le dossier du projet (même niveau que le backend Django) :

```bash
cd frontend
npm install
```

Cela installe toutes les dépendances (axios, pinia, router, prettier, etc.).

---

## 🌍 3️⃣ Configuration de la connexion au backend

Le frontend communique avec le **backend Django** déjà créé par l’équipe.

### 🔧 Étapes :

1. Créez un fichier `.env` dans le dossier `frontend/` :

   ```bash
   touch .env
   ```

2. Ajoutez l’URL du backend :

   ```env
   VITE_API_URL=http://127.0.0.1:8000/api/
   ```

3. Si le backend tourne sur un autre ordinateur (en réseau local) :

   ```env
   VITE_API_URL=http://192.168.X.X:8000/api/
   ```

   > Remplace `192.168.X.X` par l’adresse IP du poste qui héberge le backend.

---

## 4️⃣ Lancer le serveur de développement

```bash
npm run serve
```

L’application s’ouvrira automatiquement à :
👉 [http://localhost:8080](http://localhost:8080)

Le site affichera :

* La liste des produits (si l’API `/api/produits/` fonctionne)
* Le panier connecté à votre backend Django

---

## 🧩 5️⃣ Structure du projet

```
frontend/
├── src/
│   ├── assets/             # Images, styles
│   ├── components/         # Composants Vue (ex : Panier.vue)
│   ├── store/              # Gestion des états (Pinia)
│   │   └── panier.js
│   ├── router/             # Configuration des routes
│   ├── App.vue             # Composant principal
│   └── main.js             # Point d’entrée
└── package.json
```

---

## 🧪 6️⃣ Tester la connexion avec le backend

Assurez-vous que le backend Django tourne :

```bash
cd ../projet-session
python manage.py runserver
```

Puis, dans le navigateur :

* [http://127.0.0.1:8000/api/produits/](http://127.0.0.1:8000/api/produits/) → devrait afficher la liste JSON des produits
* [http://localhost:8080](http://localhost:8080/) → affiche le frontend connecté au panier


### Crédits icônes
Add to cart icons created by [Freepik - Flaticon](https://www.flaticon.com/free-icons/add-to-cart)
