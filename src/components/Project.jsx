import { ArrowUpRight, Building2, Code2, PanelsTopLeft, ShieldCheck, Truck } from 'lucide-react'
import { motion } from 'framer-motion'
import { useInView } from '../hooks/useInView'

const projects = [
  {
    Icon: Building2,
    title: 'IBM MREF / TRIRIGA',
    description:
      'Enterprise backend services for a large facilities and real-estate platform, covering feature development, security hardening, defect remediation, and deployment support in OpenShift and AWS environments. 340+ commits, 50+ work items.',
    tech: ['Java', 'Spring Boot', 'Hibernate', 'OpenShift', 'AWS'],
  },
  {
    Icon: ShieldCheck,
    title: 'Security & Platform Hardening',
    description:
      'Remediated reflected XSS issues across high-traffic UI surfaces, upgraded vulnerable dependencies, improved static-analysis pipeline quality, and strengthened email and versioning behavior across customer-critical workflows.',
    tech: ['OWASP', 'XSS', 'CI/CD', 'Git', 'Jenkins'],
  },
  {
    Icon: Truck,
    title: 'FedEx Integrated Sortation System',
    description:
      'High-throughput package-sorting platform modules using multithreading, JDBC, and SQL optimization for production-critical code-upgrade patches and reliability fixes across distributed logistics infrastructure.',
    tech: ['Java', 'JDBC', 'SQL', 'Multithreading'],
  },
]

const repositories = [
  {
    Icon: Code2,
    title: 'Restaurant Management',
    description: 'A Java Collections practice project with modules for customers, administrators, tables, and orders.',
    url: 'https://github.com/Viswanadh-Ganti/RestaurantManagement',
  },
  {
    Icon: PanelsTopLeft,
    title: 'Portfolio source',
    description: 'A responsive React and Vite portfolio with experience, skills, and project sections.',
    url: 'https://github.com/Viswanadh-Ganti/viswanadh-ganti',
  },
]

export default function Projects() {
  const [ref, inView] = useInView({ threshold: 0.1 })
  const [artRef, artInView] = useInView({ threshold: 0, once: false })

  return (
    <section className="projects-section" id="projects" ref={ref}>
      <motion.div
        className="section-header"
        initial={{ opacity: 0, y: 20 }}
        animate={inView ? { opacity: 1, y: 0 } : {}}
        transition={{ duration: .5 }}
      >
        <h2>Selected work</h2>
      </motion.div>
      <div className="section-divider" />

      <div className="projects-grid" ref={artRef} data-in-view={artInView}>
        {projects.map((project, idx) => (
          <motion.article
            key={project.title}
            className="project-card"
            initial={{ opacity: 0, y: 28 }}
            animate={inView ? { opacity: 1, y: 0 } : {}}
            transition={{ duration: .5, delay: idx * .12 }}
          >
            <div className="project-art" aria-hidden="true">
              <div className="project-emblem">
                <span className="project-emblem-layer" />
                <span className="project-emblem-layer" />
                <span className="project-icon"><project.Icon /></span>
              </div>
            </div>
            <h3>{project.title}</h3>
            <p>{project.description}</p>
            <div className="project-tech">
              {project.tech.map((item) => (
                <span key={item}>{item}</span>
              ))}
            </div>
          </motion.article>
        ))}
      </div>

      <div className="repositories">
        <div className="repositories-heading">
          <h3>Public code</h3>
          <a href="https://github.com/Viswanadh-Ganti" target="_blank" rel="noreferrer">
            GitHub profile <ArrowUpRight size={17} aria-hidden="true" />
          </a>
        </div>
        <ul className="repository-grid">
          {repositories.map(({ Icon, title, description, url }) => (
            <li key={url}>
              <a className="repository-card" href={url} target="_blank" rel="noreferrer">
                <Icon size={24} aria-hidden="true" />
                <span>
                  <strong>{title}</strong>
                  <span>{description}</span>
                </span>
                <ArrowUpRight size={19} aria-hidden="true" />
              </a>
            </li>
          ))}
        </ul>
      </div>
    </section>
  )
}
