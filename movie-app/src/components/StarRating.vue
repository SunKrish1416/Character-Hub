<template>
  <div class="rating-section">
    <h3 class="rating-title">Rate this movie:</h3>
    <div class="rating-container">
      <div class="stars">
        <span 
          v-for="star in 5" 
          :key="star"
          class="star"
          :class="{ active: star <= userRating }"
          @click="setRating(star)"
          @mouseover="hoverRating = star"
          @mouseleave="hoverRating = 0"
        >
          {{ (hoverRating >= star || userRating >= star) ? '★' : '☆' }}
        </span>
      </div>
      <div class="rating-display">
        <div v-if="userRating > 0">Your rating: {{ userRating }}/5</div>
        <div>IMDB: {{ imdbRating }}/10</div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StarRating',
  props: {
    imdbRating: {
      type: String,
      default: 'N/A'
    }
  },
  data() {
    return {
      userRating: 0,
      hoverRating: 0
    }
  },
  mounted() {
    // Load saved rating from localStorage
    const savedRating = localStorage.getItem('movie-rating-tt3896198')
    if (savedRating) {
      this.userRating = parseInt(savedRating)
    }
  },
  methods: {
    setRating(rating) {
      this.userRating = rating
      // Save to localStorage
      localStorage.setItem('movie-rating-tt3896198', rating.toString())
      // Emit event to parent
      this.$emit('rating-changed', rating)
    }
  }
}
</script>

<style scoped>
.rating-section {
  margin: 30px 0;
  padding: 20px;
  background: rgba(255,255,255,0.1);
  border-radius: 8px;
}

.rating-title {
  font-size: 1.2rem;
  margin-bottom: 15px;
}

.rating-container {
  display: flex;
  align-items: center;
  gap: 20px;
}

.stars {
  display: flex;
  gap: 5px;
}

.star {
  font-size: 2rem;
  cursor: pointer;
  transition: all 0.2s ease;
  color: #666;
}

.star:hover,
.star.active {
  color: #ffd700;
  transform: scale(1.1);
}

.rating-display {
  font-size: 1.1rem;
  color: #b0b0b0;
}

@media (max-width: 768px) {
  .rating-container {
    flex-direction: column;
    gap: 10px;
  }
}
</style>
