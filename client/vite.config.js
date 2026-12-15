import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// GitHub Pages serves the project site under /backstage_commercials/
export default defineConfig({
  base: process.env.VITE_BASE || '/backstage_commercials/',
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/render": "http://localhost:8000",
      "/renders": "http://localhost:8000",
      "/uploads": "http://localhost:8000",
      "/find-this-object": "http://localhost:8000",
      "/select-similar-products": "http://localhost:8000",
      "/add-it-to-shopping-cart": "http://localhost:8000",
      "/add-it-to-shopping-list": "http://localhost:8000",
    },
  },
});
