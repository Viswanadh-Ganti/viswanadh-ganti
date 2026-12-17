# Viswanadh Ganti | Portfolio

🔗 **[View Live Portfolio](https://viswanadh-ganti.vercel.app/)**

A responsive single-page portfolio for Viswanadh Ganti, a Full Stack Java Developer focused on reliable, scalable web applications and polished user experiences.

## Built With

- React 19
- Vite
- JavaScript (ES modules)
- CSS

The portfolio includes sections for:

- Introduction and profile
- About and technical skills
- Professional experience
- Selected projects
- Contact details

## Getting Started

### Prerequisites

- Node.js 18 or newer
- npm

### Installation

```bash
npm install
```

### Run Locally

```bash
npm run dev
```

Open the local URL shown by Vite in your browser.

## Available Scripts

| Command | Description |
| --- | --- |
| `npm run dev` | Start the development server |
| `npm run build` | Create a production build |
| `npm run preview` | Preview the production build locally |
| `npm run lint` | Run ESLint |

## Update the résumé download

Edit shared contact and employment details in `src/profile.json` and résumé copy in `scripts/generate_resume.py`. Regenerate the PDF, DOCX and their checksum manifest together.

```bash
python -m pip install -r scripts/resume-requirements.txt
python scripts/generate_resume.py
npm run check:resume
```

Vite serves both files directly. The production build checks that both downloads match the generated manifest. Include `scripts/resume-assets.json` and both files under `public/` when committing résumé updates.

## Project Structure

```text
src/
├── components/       # Portfolio sections and navigation
├── App.jsx           # Page composition
├── App.css           # Application styles
├── index.css         # Global styles
└── main.jsx          # React entry point
```

## Production Build

Create the optimized build with:

```bash
npm run build
```

The output is generated in the `dist/` directory and can be deployed to any static hosting provider, such as GitHub Pages, Netlify, or Vercel.

## Contact

- Email: viswanadh.ganti@gmail.com
- Location: Hyderabad, Telangana, India
