import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import resumeHeaders from './vercel.json' with { type: 'json' }

function serveResumeHeaders(server) {
  const [rule] = resumeHeaders.headers
  const path = server.config.base.replace(/\/$/, '') + rule.source
  server.middlewares.use((request, response, next) => {
    if (request.url?.split('?')[0] === path) {
      for (const { key, value } of rule.headers) response.setHeader(key, value)
    }
    next()
  })
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), {
    name: 'resume-download-headers',
    configureServer: serveResumeHeaders,
    configurePreviewServer: serveResumeHeaders,
  }],
})
