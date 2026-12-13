import { ArrowDownRight, ArrowUpRight, Asterisk } from 'lucide-react'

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

export default function Hero() {
  return (
    <section className="hero-section hero-poster" id="home">
      <div className="hero-copy">
        <p className="hero-eyebrow">Software Engineer at IBM <span aria-hidden="true">/</span> Hyderabad, India</p>
        <h1>Viswanadh <span className="accent-word">Ganti<span aria-hidden="true">.</span></span></h1>
        <p className="hero-subtitle">Enterprise software,<br /> built to hold up.</p>
        <p className="hero-description">
          I build and support secure enterprise systems, with 7+ years across Java engineering,
          production support, and customer success in facilities management and logistics.
        </p>
        <div className="button-row">
          <a href="#experience" className="primary-btn">View experience <ArrowDownRight size={19} aria-hidden="true" /></a>
          <a href="#contact" className="secondary-btn">Get in touch <ArrowUpRight size={17} aria-hidden="true" /></a>
        </div>
      </div>

      <div className="hero-art" onPointerMove={tiltArtwork} onPointerLeave={resetArtwork} onPointerCancel={resetArtwork}>
        <div className="hero-artwork">
          <div className="poster-orbits" aria-hidden="true" />
          <Asterisk className="poster-star" aria-hidden="true" strokeWidth={1.25} />
          <figure className="hero-portrait">
            <picture>
              <source srcSet="/vswanadh.webp" type="image/webp" />
              <img src="/vswanadh.jpeg" alt="Viswanadh Ganti" fetchPriority="high" />
            </picture>
          </figure>
          <dl className="hero-credential">
            <dt>7+</dt>
            <dd>years in enterprise<br />engineering</dd>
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

      <ul className="hero-stack" aria-label="Core technologies">
        {technologies.map((technology) => (
          <li key={technology}><Asterisk size={17} aria-hidden="true" />{technology}</li>
        ))}
      </ul>
    </section>
  )
}
