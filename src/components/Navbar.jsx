import { useEffect, useRef, useState } from 'react'
import { ArrowDownToLine, ArrowUpRight, Menu, X } from 'lucide-react'
import profile from '../profile.json'

const navItems = [
  { label: 'Home', href: '#home' },
  { label: 'About', href: '#about' },
  { label: 'Skills', href: '#skills' },
  { label: 'Experience', href: '#experience' },
  { label: 'Recognition', href: '#recognition' },
  { label: 'Projects', href: '#projects' },
  { label: 'Contact', href: '#contact' },
]

export default function Navbar() {
  const [active, setActive] = useState('#home')
  const [isOpen, setIsOpen] = useState(false)
  const menuButton = useRef(null)

  function closeMenu() {
    if (isOpen) menuButton.current?.focus()
    setIsOpen(false)
  }

  useEffect(() => {
    const observer = new IntersectionObserver((entries) => {
      const visible = entries.find((entry) => entry.isIntersecting)
      if (visible) setActive('#' + visible.target.id)
    }, { rootMargin: '-25% 0px -65% 0px' })

    navItems.forEach(({ href }) => {
      const section = document.querySelector(href)
      if (section) observer.observe(section)
    })
    return () => observer.disconnect()
  }, [])

  return (
    <header className="site-header">
      <nav className="navbar" aria-label="Main navigation" onKeyDown={(event) => {
        if (event.key === 'Escape' && isOpen) {
          closeMenu()
        }
      }}>
        <a href="#home" className="brand" aria-label="Viswanadh Ganti home" onClick={() => setIsOpen(false)}>
          <span className="brand-monogram" aria-hidden="true">VG</span>
          <span>Viswanadh Ganti</span>
        </a>
        <button ref={menuButton} className="nav-toggle" type="button" aria-expanded={isOpen} aria-controls="portfolio-navigation" onClick={() => setIsOpen(!isOpen)}>
          {isOpen ? <X size={19} aria-hidden="true" /> : <Menu size={19} aria-hidden="true" />} Menu
        </button>
        <div className={`nav-links${isOpen ? ' is-open' : ''}`} id="portfolio-navigation">
          {navItems.map(({ label, href }) => (
            <a key={href} href={href} aria-current={active === href ? 'location' : undefined} onClick={() => setIsOpen(false)}>
              {label}
            </a>
          ))}
          <a href={profile.linkedin} target="_blank" rel="noreferrer" onClick={() => setIsOpen(false)}>
            LinkedIn <ArrowUpRight size={13} aria-hidden="true" />
          </a>
          {['PDF', 'DOCX'].map((format) => (
            <a key={format} href={`${import.meta.env.BASE_URL}Viswanadh-Ganti-Resume.${format.toLowerCase()}`} className="nav-resume-btn" download aria-label={`Download résumé ${format}`} onClick={closeMenu}>
              Résumé {format} <ArrowDownToLine size={14} aria-hidden="true" />
            </a>
          ))}
        </div>
      </nav>
    </header>
  )
}
