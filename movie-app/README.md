# 🎬 Movie Character Hub

A modern Vue.js application that displays movie information with interactive features, built with Vue 3 and Vite.

## ✨ Features

- **Movie Information Display**: Fetches and displays detailed movie data from OMDB API
- **Interactive Star Rating**: Users can rate movies with a custom star rating component
- **Loading Skeleton**: Smooth loading experience with skeleton screens
- **Responsive Design**: Mobile-friendly interface that works on all devices
- **Modern UI**: Clean, dark theme with smooth animations

## 🚀 Tech Stack

- **Frontend**: Vue.js 3
- **Build Tool**: Vite
- **API**: OMDB API
- **Styling**: CSS3 with animations
- **Node.js**: ^20.19.0 || >=22.12.0

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/character-hub.git
cd character-hub/movie-app
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser and navigate to `http://localhost:5173`

## 🛠️ Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## 🎯 Components

### StarRating.vue
Interactive star rating component that allows users to rate movies and displays IMDB ratings.

### LoadingSkeleton.vue
Provides a smooth loading experience while movie data is being fetched.

## 🌐 API Integration

The app uses the OMDB API to fetch movie data. Currently configured to display "Guardians of the Galaxy Vol. 2" as a demo.

## 📱 Responsive Design

The application is fully responsive and optimized for:
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (< 768px)

## 🎨 Features Showcase

- **Smooth Animations**: Fade-in effects and hover transitions
- **Error Handling**: Graceful error states for API failures
- **Loading States**: Skeleton screens for better perceived performance
- **Interactive Elements**: Clickable star ratings with visual feedback

## 🚀 Deployment

To build for production:

```bash
npm run build
```

The built files will be in the `dist/` directory, ready for deployment to any static hosting service.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🔗 Live Demo

[Add your deployed app link here]

---

Built with ❤️ using Vue.js and Vite