<template>
  <div class="blog-page">
    <section class="hero-section">
      <div class="container">
        <h1>Notre Blog</h1>
        <p>Découvrez nos conseils, actualités et tendances shopping</p>
      </div>
    </section>

    <section class="blog-section">
      <div class="container">
        <div class="blog-grid">
          <article class="blog-card" v-for="post in blogPosts" :key="post.id">
            <div class="blog-image">
              <img :src="post.image" :alt="post.title">
            </div>
            <div class="blog-content">
              <div class="blog-meta">
                <span class="date">{{ post.date }}</span>
                <span class="category">{{ post.category }}</span>
              </div>
              <h3>{{ post.title }}</h3>
              <p>{{ post.excerpt }}</p>
              <router-link to="/blog/single" class="read-more">
                Lire la suite <i class="fas fa-arrow-right"></i>
              </router-link>
            </div>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'BlogPage',
  data() {
    return {
      blogPosts: [
        {
          id: 1,
          title: "Les tendances mode de la saison",
          excerpt: "Découvrez les must-have de cette saison pour rester stylé toute l'année...",
          date: "15 Mars 2024",
          category: "Mode",
          image: "/images/blog-1.jpg"
        },
        {
          id: 2,
          title: "Comment bien choisir ses produits tech",
          excerpt: "Guide complet pour faire les bons choix dans l'univers de la technologie...",
          date: "12 Mars 2024",
          category: "Technologie",
          image: "/images/blog-2.jpg"
        },
        {
          id: 3,
          title: "Les avantages du shopping responsable",
          excerpt: "Comment consommer mieux tout en préservant notre planète...",
          date: "8 Mars 2024",
          category: "Écologie",
          image: "/images/blog-3.jpg"
        }
      ]
    }
  }
}
</script>

<style scoped>
.blog-page {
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

.blog-section {
  padding: 4rem 0;
}

.blog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2.5rem;
}

.blog-card {
  background: white;
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: transform 0.3s ease;
}

.blog-card:hover {
  transform: translateY(-5px);
}

.blog-image {
  height: 200px;
  background: var(--light);
  overflow: hidden;
}

.blog-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.blog-card:hover .blog-image img {
  transform: scale(1.05);
}

.blog-content {
  padding: 1.5rem;
}

.blog-meta {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1rem;
  font-size: 0.9rem;
}

.date {
  color: var(--gray);
}

.category {
  color: var(--primary);
  font-weight: 600;
}

.blog-content h3 {
  color: var(--dark);
  margin-bottom: 1rem;
  font-size: 1.2rem;
  line-height: 1.4;
}

.blog-content p {
  color: var(--gray);
  line-height: 1.6;
  margin-bottom: 1.5rem;
}

.read-more {
  color: var(--primary);
  text-decoration: none;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: gap 0.3s ease;
}

.read-more:hover {
  gap: 1rem;
}

@media (max-width: 768px) {
  .blog-grid {
    grid-template-columns: 1fr;
  }
  
  .hero-section h1 {
    font-size: 2rem;
  }
}
</style>