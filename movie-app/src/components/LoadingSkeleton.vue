<template>
  <div class="hero-section">
    <div class="poster-container">
      <div class="skeleton skeleton-poster"></div>
    </div>
    <div class="movie-info">
      <div class="skeleton skeleton-title"></div>
      <div class="skeleton skeleton-text" style="width: 40%;"></div>
      <div class="skeleton skeleton-text"></div>
      <div class="skeleton skeleton-text"></div>
      <div class="skeleton skeleton-text" style="width: 80%;"></div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'LoadingSkeleton'
}
</script>

<style scoped>
.skeleton {
  background: linear-gradient(90deg, #1e3a5f 25%, #2a4a6b 50%, #1e3a5f 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
}

@keyframes loading {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.skeleton-poster {
  width: 300px;
  height: 450px;
  border-radius: 8px;
}

.skeleton-text {
  height: 20px;
  margin: 10px 0;
}

.skeleton-title {
  height: 40px;
  width: 60%;
  margin: 20px 0;
}

@media (max-width: 768px) {
  .skeleton-poster {
    width: 250px;
    height: 375px;
  }
}
</style>
