import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'

const root = new URL('../', import.meta.url)
const files = [
  'scripts/generate_resume.py',
  'src/profile.json',
  'public/Viswanadh-Ganti-Resume.pdf',
  'public/Viswanadh-Ganti-Resume.docx',
]

try {
  const manifest = JSON.parse(readFileSync(new URL('scripts/resume-assets.json', root), 'utf8'))
  for (const file of files) {
    const checksum = createHash('sha256').update(readFileSync(new URL(file, root))).digest('hex')
    if (checksum !== manifest[file]) throw new Error(`${file} differs from the generated version.`)
  }
} catch (error) {
  console.error(`Résumé validation failed. ${error.message}`)
  console.error('Run python scripts/generate_resume.py to refresh both downloads.')
  process.exitCode = 1
}
