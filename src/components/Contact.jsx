import { ArrowUpRight } from 'lucide-react'
import { motion } from 'framer-motion'
import { useInView } from '../hooks/useInView'
import profile from '../profile.json'

export default function Contact() {
  const [ref, inView] = useInView({ threshold: 0.1 })

  return (
    <section className="contact-section" id="contact" ref={ref}>
      <motion.div
        className="section-header"
        initial={{ opacity: 0, y: 20 }}
        animate={inView ? { opacity: 1, y: 0 } : {}}
        transition={{ duration: .5 }}
      >
        <h2>Contact</h2>
        <span className="section-tag">// open to the right challenge</span>
      </motion.div>
      <div className="section-divider" />

      <motion.div
        className="contact-grid"
        initial={{ opacity: 0, y: 24 }}
        animate={inView ? { opacity: 1, y: 0 } : {}}
        transition={{ duration: .55, delay: .15 }}
      >
        <div className="contact-item">
          <label>Email</label>
          <a href={`mailto:${profile.email}`}>{profile.email}</a>
        </div>
        <div className="contact-item">
          <label>Phone</label>
          <a href={`tel:${profile.phone.replaceAll(' ', '')}`}>{profile.phone}</a>
        </div>
        <div className="contact-item">
          <label>Location</label>
          <span>{profile.location}</span>
        </div>
        <div className="contact-item">
          <label>Profiles</label>
          <div className="contact-links">
            <a
              className="contact-link-btn"
              href={profile.linkedin}
              target="_blank"
              rel="noreferrer"
            >
              LinkedIn <ArrowUpRight size={14} aria-hidden="true" />
            </a>
            <a
              className="contact-link-btn"
              href={profile.github}
              target="_blank"
              rel="noreferrer"
            >
              GitHub <ArrowUpRight size={14} aria-hidden="true" />
            </a>
          </div>
        </div>
      </motion.div>
    </section>
  )
}
