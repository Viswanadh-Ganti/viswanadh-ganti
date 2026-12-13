import './App.css'
import './Portfolio.css'
import { Analytics } from '@vercel/analytics/react'
import { MotionConfig } from 'framer-motion'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import About from './components/About'
import Skills from './components/Skills'
import CICDPipeline from './components/CICDPipeline'
import Experience from './components/Experience'
import Recognition from './components/Recognition'
import Projects from './components/Project'
import Contact from './components/Contact'
import Resume from './components/Resume'

function App() {
  return (
    <MotionConfig reducedMotion="user">
      <div className="app-shell">
        <a className="skip-link" href="#main-content">Skip to content</a>
        <Navbar />
        <main className="page-content" id="main-content" tabIndex={-1}>
          <Hero />
          <About />
          <Skills />
          <CICDPipeline />
          <Experience />
          <Recognition />
          <Projects />
          <Contact />
          <Resume />
        </main>
        <footer className="site-footer">
          <span className="footer-brand">Viswanadh Ganti</span>
          <a href="#home">Back to top <span aria-hidden="true">↑</span></a>
        </footer>
      </div>
      <Analytics />
    </MotionConfig>
  )
}

export default App
