import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './theme.css'
import './brand.css'
import '../public/ux.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
