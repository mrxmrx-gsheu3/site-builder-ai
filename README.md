<div align="center">

<img src="./assets/banner.jpg" alt="site-builder-ai by Starlake banner" width="100%" />

# site-builder-ai

**By Starlake — Build, edit, start/stop, preview & deploy multiple responsive websites with SEO, custom domain DNS (`.com`, `.app`, `www`) & `© 2026 Starlake` branding. Zero mandatory dependencies.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/site-builder-ai?style=for-the-badge&color=8B5CF6&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/site-builder-ai/stargazers)
[![Brand](https://img.shields.io/badge/Brand-Starlake-06B6D4?style=for-the-badge&labelColor=09090B)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero_stdlib-8B5CF6?style=for-the-badge&labelColor=09090B)](#-quick-install)

</div>

---

## Features

- **Multi-Site Studio UI (`scripts/site_studio.py`)**: dark-mode web dashboard at `http://127.0.0.1:8788` to create sites, edit `index.html` / `style.css` / `app.js` / `CNAME` live, preview instantly, and view update history.
- **Start / Stop Live Control**: pause any site with one click (shows a clean `Site Currently Paused — © 2026 Starlake` page) or bring it back `LIVE`.
- **Custom Domain & Free Hosting Ready**: auto-generates `CNAME`, `robots.txt`, `sitemap.xml`, `manifest.json`, and exact `A` / `CNAME` DNS records for **`.com`**, **`.app`**, and **`www`** — plus free public deployments on **GitHub Pages**, **Cloudflare Pages**, **Vercel**, and **Firebase Hosting**.
- **Built-in Starlake Rights**: every generated site includes `© 2026 Starlake. All rights reserved.` in the footer and metadata (customizable via `--owner`).
- **4 Ready Templates**: `landing`, `saas`, `portfolio`, and `links`.

> **Domain note:** Public URLs on `*.github.io`, `*.pages.dev`, `*.vercel.app`, and `*.web.app` are **free**. Custom `.com` or `.app` domains must be registered at a domain registrar before pointing DNS records.

---

## Architecture

<p align="center">
  <img src="./assets/architecture.jpg" alt="Starlake architecture" width="100%" />
</p>

## Live Studio Preview

<p align="center">
  <img src="./assets/preview.jpg" alt="Starlake Site Studio preview" width="100%" />
</p>

---

## Quick Install

### Termux (Android — Easiest)
```bash
pkg update -y && pkg install -y python git && git clone https://github.com/mrxmrx-gsheu3/site-builder-ai.git && cd site-builder-ai && bash termux_run.sh
```

### Universal — All AI Agents (`install.sh`)
```bash
git clone https://github.com/mrxmrx-gsheu3/site-builder-ai.git && cd site-builder-ai && bash install.sh --all
```

### Launch Starlake Site Studio UI
```bash
python3 scripts/site_studio.py
```
Open **`http://127.0.0.1:8788`** in your browser.

---

## CLI Examples

```bash
# Create a new site with Starlake rights
python3 scripts/site_builder.py create starlake-app --title "Starlake App" --template saas --domain www.starlake.com

# Pause or resume a site
python3 scripts/site_builder.py status starlake-app stopped
python3 scripts/site_builder.py status starlake-app live

# Generate DNS records for .com / .app / www
python3 scripts/site_builder.py domain starlake-app starlake.app
```

<div align="center">
  <sub>© 2026 Starlake (mrxmrx-gsheu3) · MIT License · Star ⭐ to support the project!</sub>
</div>
