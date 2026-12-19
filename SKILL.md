---
name: site-builder-ai
description: Starlake multi-site web builder & Live Studio UI to create, edit, start/stop, preview, add SEO/copyright (© 2026 Starlake), and deploy websites to GitHub Pages, Cloudflare Pages, Vercel, Firebase Hosting, or custom .com/.app/www domains.
---

# site-builder-ai (by Starlake)

Use this skill to design, build, update, pause/resume, preview, and deploy multiple websites with clean dark-mode design, SEO metadata, `manifest.json`, `robots.txt`, `sitemap.xml`, `CNAME`, and `© 2026 Starlake. All rights reserved.` branding.

## Mode 1 — Local / CLI / Termux
1. **Launch Starlake Site Studio UI** (`http://127.0.0.1:8788`):
   `python3 scripts/site_studio.py`
   (Create sites, edit HTML/CSS/JS live, Start/Stop sites, preview instantly, view update timeline, generate DNS records.)
2. **CLI Site Management**:
   - Create site: `python3 scripts/site_builder.py create my-app --title "Starlake App" --template saas --domain www.example.com`
   - List sites: `python3 scripts/site_builder.py list`
   - Pause/Resume: `python3 scripts/site_builder.py status my-app stopped` / `live`
   - Configure domain & DNS: `python3 scripts/site_builder.py domain my-app mytool.app`

## Mode 2 — Cloud Chat Fallback
When running in a chat app without local execution:
- Generate complete, clean HTML/CSS/JS code ready to save into `index.html`, `style.css`, and `app.js` with `© 2026 Starlake. All rights reserved.`
- Include exact deployment instructions for free public URLs (`github.io`, `pages.dev`, `vercel.app`, `web.app`) and note honestly that custom `.com` / `.app` domains must be registered at a registrar before connecting DNS.
