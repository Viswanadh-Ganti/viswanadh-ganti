import { ArrowDownRight, ArrowUpRight, Asterisk, Pause, Play } from 'lucide-react'
import { useInView } from '../hooks/useInView'
import profile from '../profile.json'

const technologies = ['Java', 'Spring Boot', 'OpenShift', 'AWS', 'CI/CD']
const cubeFaces = [
  ['front', 'Java'],
  ['right', 'AWS'],
  ['back', 'SQL'],
  ['left', 'Git'],
  ['top', 'CI/CD'],
  ['bottom', '{ }'],
]

function tiltArtwork(event) {
  if (event.pointerType !== 'mouse' ||
      !window.matchMedia('(hover: hover) and (prefers-reduced-motion: no-preference)').matches) return

  const artwork = event.currentTarget
  const bounds = artwork.getBoundingClientRect()
  const x = (event.clientX - bounds.left) / bounds.width - .5
  const y = (event.clientY - bounds.top) / bounds.height - .5
  artwork.style.setProperty('--tilt-x', `${-y * 22}deg`)
  artwork.style.setProperty('--tilt-y', `${x * 26}deg`)
}

function resetArtwork(event) {
  event.currentTarget.style.removeProperty('--tilt-x')
  event.currentTarget.style.removeProperty('--tilt-y')
}

export default function Hero({ motionPaused, onToggleMotion }) {
  const [artRef, artInView] = useInView({ threshold: 0, once: false })

  return (
    <section className="hero-section hero-poster" id="home">
      <div className="hero-copy">
        <p className="hero-eyebrow">{profile.experience.ibm.role} at {profile.experience.ibm.company} <span aria-hidden="true">/</span> Hyderabad, India</p>
        <h1>Viswanadh <span className="accent-word">Ganti<span aria-hidden="true">.</span></span></h1>
        <p className="hero-subtitle">Enterprise software,<br /> built to hold up.</p>
        <p className="hero-description">
          I build and support secure enterprise systems. Since {profile.professionalStartYear}, my work has spanned Java engineering,
          production support, and customer success in facilities management and logistics.
        </p>
        <div className="button-row">
          <a href="#projects" className="primary-btn">Explore my work <ArrowDownRight size={19} aria-hidden="true" /></a>
          <a href={profile.github} className="secondary-btn" target="_blank" rel="noreferrer">GitHub <ArrowUpRight size={17} aria-hidden="true" /></a>
        </div>
      </div>

      <div
        className="hero-art"
        ref={artRef}
        data-in-view={artInView}
        onPointerMove={motionPaused ? undefined : tiltArtwork}
        onPointerLeave={resetArtwork}
        onPointerCancel={resetArtwork}
      >
        <div className="hero-artwork">
          <div className="poster-orbits" aria-hidden="true" />
          <div className="portrait-frame">
            <figure className="hero-portrait">
              <picture>
                <source srcSet="/vswanadh.webp" type="image/webp" />
                <img src="/vswanadh.jpeg" alt="Viswanadh Ganti" fetchPriority="high" />
              </picture>
            </figure>
          </div>
          <div className="orbital-system" aria-hidden="true">
            <div className="orbit-plane">
              <span className="orbit-track" />
              <span className="orbit-track orbit-track-inner" />
              <span className="orbit-satellite" />
              <span className="orbit-satellite orbit-satellite-small" />
            </div>
          </div>
          <Asterisk className="poster-star" aria-hidden="true" strokeWidth={1.25} />
          <dl className="hero-credential">
            <dt>{profile.professionalStartYear}</dt>
            <dd>started in enterprise<br />engineering</dd>
          </dl>
          <div className="cube-scene" aria-hidden="true">
            <div className="tech-cube">
              {cubeFaces.map(([face, label]) => (
                <span key={face} className={`cube-face cube-${face}`}>{label}</span>
              ))}
            </div>
          </div>
        </div>
      </div>

      <div className="hero-rail">
        <ul className="hero-stack" aria-label="Core technologies">
          {technologies.map((technology) => (
            <li key={technology}><Asterisk size={17} aria-hidden="true" />{technology}</li>
          ))}
        </ul>
        <button className="motion-toggle" type="button" onClick={onToggleMotion}>
          {motionPaused ? <Play size={15} aria-hidden="true" /> : <Pause size={15} aria-hidden="true" />}
          {motionPaused ? 'Resume motion' : 'Pause motion'}
        </button>
      </div>
    </section>
  )
}
