<template>
  <div id="app">
    <div class="container">
      <!-- Loading Skeleton -->
      <LoadingSkeleton v-if="loading" />
      
      <!-- Main Movie Content -->
      <div v-else-if="movie" class="hero-section fade-in">
        <div class="poster-container">
          <img 
            :src="movie.Poster" 
            :alt="movie.Title" 
            class="poster" 
            v-if="movie.Poster !== 'N/A'"
          >
          <div v-else class="poster no-image">
            No Image Available
          </div>
        </div>
        
        <div class="movie-info">
          <h1 class="movie-title">{{ movie.Title }}</h1>
          <div class="movie-meta">
            {{ movie.Year }} • {{ movie.Genre }} • {{ movie.Runtime }}
          </div>
          <div class="movie-meta">
            Director: {{ movie.Director }}
          </div>
          <p class="movie-plot">{{ movie.Plot }}</p>
          
          <!-- Interactive Rating Component -->
          <StarRating 
            :imdb-rating="movie.imdbRating"
            @rating-changed="handleRatingChange"
          />
        </div>
      </div>
      
      <!-- Error State -->
      <div v-else-if="error" class="hero-section">
        <div class="movie-info">
          <h1 class="movie-title">Error Loading Movie</h1>
          <p class="movie-plot">{{ error }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import StarRating from './components/StarRating.vue'
import LoadingSkeleton from './components/LoadingSkeleton.vue'

export default {
  name: 'App',
  components: {
    StarRating,
    LoadingSkeleton
  },
  data() {
    return {
      movie: null,
      loading: true,
      error: null
    }
  },
  async mounted() {
    await this.fetchMovie()
  },
  methods: {
    async fetchMovie() {
      try {
        this.loading = true
        const response = await fetch('http://www.omdbapi.com/?i=tt3896198&apikey=d2132124')
        const data = await response.json()
        
        if (data.Response === 'True') {
          // Simulate loading time to show skeleton
          setTimeout(() => {
            this.movie = data
            // Update page title with movie data
            document.title = `${data.Title} (${data.Year})`
            this.loading = false
          }, 1500)
        } else {
          this.error = data.Error
          this.loading = false
        }
      } catch (err) {
        this.error = 'Failed to fetch movie data'
        this.loading = false
      }
    },
    handleRatingChange(rating) {
      console.log('User rated:', rating)
    }
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Arial', sans-serif;
  background: #0d253f;
  color: white;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.hero-section {
  display: flex;
  gap: 30px;
  margin: 40px 0;
}

.poster-container {
  flex-shrink: 0;
}

.poster {
  width: 300px;
  height: 450px;
  object-fit: cover;
  border-radius: 8px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

.no-image {
  background: #333;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #999;
}

.movie-info {
  flex: 1;
  padding: 20px 0;
}

.movie-title {
  font-size: 3rem;
  font-weight: bold;
  margin-bottom: 10px;
  color: #fff;
}

.movie-meta {
  font-size: 1.1rem;
  color: #b0b0b0;
  margin-bottom: 20px;
}

.movie-plot {
  font-size: 1.1rem;
  line-height: 1.6;
  margin: 20px 0;
  color: #e0e0e0;
}

.fade-in {
  animation: fadeIn 0.5s ease-in;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Mobile Responsive */
@media (max-width: 768px) {
  .hero-section {
    flex-direction: column;
    align-items: center;
    text-align: center;
  }
  
  .poster {
    width: 250px;
    height: 375px;
  }
  
  .movie-title {
    font-size: 2rem;
  }
  
  .container {
    padding: 10px;
  }
}
</style>
