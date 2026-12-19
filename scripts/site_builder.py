#!/usr/bin/env python3
"""
site_builder.py — Starlake Multi-Site Web Builder, Live Lifecycle Manager,
SEO/Domain Generator (GitHub Pages, Cloudflare Pages, Vercel, .com/.app/www).
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
from pathlib import Path
from typing import Any

BASE_DIR = Path.home() / ".site-builder-ai"
SITES_DIR = BASE_DIR / "sites"
SAFE_NAME = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_-]{0,40}$")
COPYRIGHT = "© 2026 Starlake. All rights reserved."


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def ensure_dirs() -> None:
    SITES_DIR.mkdir(parents=True, exist_ok=True)


def validate_name(name: str) -> str:
    if not SAFE_NAME.match(name):
        raise ValueError("Site name must be 1-40 chars using letters, numbers, '-' or '_'.")
    return name


def site_dir(name: str) -> Path:
    return SITES_DIR / validate_name(name)


def render_template(title: str, tagline: str, template: str, domain: str, owner: str = "Starlake") -> dict[str, str]:
    safe_domain = domain.strip() or f"https://mrxmrx-gsheu3.github.io/{title.lower().replace(' ', '-')}"
    css = """:root {
  --bg: #09090b;
  --card: #12131a;
  --border: #252738;
  --accent: #8b5cf6;
  --accent2: #06b6d4;
  --text: #f4f4f5;
  --muted: #a1a1aa;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: radial-gradient(circle at top, rgba(139,92,246,.18), transparent 45%), var(--bg);
  color: var(--text);
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.65;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
header {
  max-width: 1040px; width: 100%; margin: 0 auto;
  padding: 24px 20px; display: flex; justify-content: space-between; align-items: center;
}
.brand { font-weight: 800; letter-spacing: -0.02em; font-size: 1.15rem; }
.badge {
  font-size: 0.75rem; padding: 4px 12px; border-radius: 999px;
  border: 1px solid var(--border); color: var(--accent2); background: rgba(6,182,212,.08);
}
main { max-width: 1040px; width: 100%; margin: 0 auto; padding: 56px 20px 80px; flex: 1; }
h1 { font-size: clamp(2.2rem, 5vw, 3.6rem); line-height: 1.12; letter-spacing: -0.03em; margin-bottom: 16px; }
.lead { font-size: 1.12rem; color: var(--muted); max-width: 640px; margin-bottom: 28px; }
.cta {
  display: inline-block; padding: 12px 24px; border-radius: 12px;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  color: #fff; text-decoration: none; font-weight: 700; border: none; cursor: pointer;
}
.grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 16px; margin-top: 52px;
}
.card {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 16px; padding: 20px;
}
.card h3 { margin-bottom: 8px; font-size: 1.05rem; }
.card p { color: var(--muted); font-size: 0.92rem; }
footer {
  border-top: 1px solid var(--border); text-align: center;
  padding: 22px 20px; color: var(--muted); font-size: 0.85rem;
}
"""
    js = """document.addEventListener('DOMContentLoaded', () => {
  const btn = document.getElementById('actionBtn');
  if (btn) {
    btn.addEventListener('click', () => {
      btn.textContent = 'Ready with Starlake ✨';
    });
  }
});
"""
    cards_map = {
        "landing": [
            ("Lightning Fast", "Clean HTML, CSS & JS with zero bloated frameworks."),
            ("SEO & OpenGraph Ready", "Includes meta tags, robots.txt, sitemap.xml & manifest.json."),
            ("Any Domain", "Deploy free on GitHub/Cloudflare Pages or connect .com / .app / www."),
        ],
        "saas": [
            ("Live Dashboard Ready", "Start, stop, edit & preview from Starlake Site Studio."),
            ("SSL & Edge CDN", "Automatic HTTPS across Cloudflare Pages, Vercel & Firebase."),
            ("Custom Branding", "Built-in Starlake copyright footer and responsive dark mode."),
        ],
        "portfolio": [
            ("Featured Projects", "Showcase apps, repos, design systems & live demos."),
            ("Mobile-First Design", "Sharp typography on phones, tablets & wide monitors."),
            ("Instant Updates", "Edit code in Studio and publish updates in seconds."),
        ],
        "links": [
            ("GitHub", "Explore open-source tools & AI agent skills."),
            ("Projects", "Live web apps deployed on custom domains."),
            ("Contact", "Built with pride by Starlake."),
        ],
    }
    cards_html = "\n    ".join(
        f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in cards_map.get(template, cards_map["landing"])
    )
    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {owner}</title>
  <meta name="description" content="{tagline}" />
  <meta property="og:title" content="{title} — {owner}" />
  <meta property="og:description" content="{tagline}" />
  <meta property="og:url" content="{safe_domain}" />
  <meta name="author" content="{owner}" />
  <link rel="manifest" href="./manifest.json" />
  <link rel="stylesheet" href="./style.css" />
</head>
<body>
  <header>
    <div class="brand">{owner} · {title}</div>
    <span class="badge">{template.upper()}</span>
  </header>
  <main>
    <h1>{title}</h1>
    <p class="lead">{tagline}</p>
    <button class="cta" id="actionBtn">Get Started</button>
    <section class="grid">
    {cards_html}
    </section>
  </main>
  <footer>
    © 2026 {owner}. All rights reserved. · Built with site-builder-ai
  </footer>
  <script src="./app.js"></script>
</body>
</html>
"""
    manifest = json.dumps(
        {
            "name": f"{title} — {owner}",
            "short_name": title[:12],
            "start_url": "/",
            "display": "standalone",
            "background_color": "#09090b",
            "theme_color": "#8b5cf6",
        },
        indent=2,
    )
    robots = f"User-agent: *\nAllow: /\nSitemap: {safe_domain.rstrip('/')}/sitemap.xml\n"
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{safe_domain.rstrip('/')}/</loc><lastmod>{dt.date.today().isoformat()}</lastmod></url>
</urlset>
"""
    return {
        "index.html": index_html,
        "style.css": css,
        "app.js": js,
        "manifest.json": manifest,
        "robots.txt": robots,
        "sitemap.xml": sitemap,
    }


def create_site(
    name: str,
    title: str = "",
    tagline: str = "Built, previewed & deployed with Starlake site-builder-ai.",
    template: str = "landing",
    domain: str = "",
    owner: str = "Starlake",
) -> dict[str, Any]:
    ensure_dirs()
    validate_name(name)
    sdir = site_dir(name)
    pub = sdir / "public"
    pub.mkdir(parents=True, exist_ok=True)
    title = title.strip() or name.replace("-", " ").title()
    files = render_template(title, tagline, template, domain, owner)
    for fname, content in files.items():
        (pub / fname).write_text(content, encoding="utf-8")
    if domain.strip():
        clean_dom = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        (pub / "CNAME").write_text(clean_dom + "\n", encoding="utf-8")
    meta = {
        "name": name,
        "title": title,
        "tagline": tagline,
        "template": template,
        "domain": domain.strip(),
        "owner": owner,
        "status": "live",
        "created_at": now_iso(),
        "updated_at": now_iso(),
        "timeline": [
            {"ts": now_iso(), "step": f"Created '{name}' ({template} template)"},
            {"ts": now_iso(), "step": f"Added SEO, manifest.json, sitemap.xml & © 2026 {owner} rights"},
            {"ts": now_iso(), "step": "Site set to LIVE on local Starlake Studio"},
        ],
    }
    (sdir / "site.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


def list_sites() -> list[dict[str, Any]]:
    ensure_dirs()
    out = []
    for p in sorted(SITES_DIR.iterdir()):
        mf = p / "site.json"
        if p.is_dir() and mf.exists():
            try:
                out.append(json.loads(mf.read_text(encoding="utf-8")))
            except Exception:
                pass
    return out


def get_site(name: str) -> dict[str, Any]:
    mf = site_dir(name) / "site.json"
    if not mf.exists():
        raise FileNotFoundError(f"Site '{name}' not found.")
    return json.loads(mf.read_text(encoding="utf-8"))


def save_site_meta(name: str, meta: dict[str, Any]) -> dict[str, Any]:
    meta["updated_at"] = now_iso()
    (site_dir(name) / "site.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


def set_status(name: str, status: str) -> dict[str, Any]:
    if status not in ("live", "stopped"):
        raise ValueError("Status must be 'live' or 'stopped'.")
    meta = get_site(name)
    meta["status"] = status
    meta.setdefault("timeline", []).append({"ts": now_iso(), "step": f"Status changed to {status.upper()}"})
    return save_site_meta(name, meta)


def update_domain(name: str, domain: str) -> dict[str, Any]:
    meta = get_site(name)
    clean = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
    meta["domain"] = clean
    pub = site_dir(name) / "public"
    if clean:
        (pub / "CNAME").write_text(clean + "\n", encoding="utf-8")
    elif (pub / "CNAME").exists():
        (pub / "CNAME").unlink()
    meta.setdefault("timeline", []).append({"ts": now_iso(), "step": f"Updated domain -> {clean or 'free default'}"})
    return save_site_meta(name, meta)


def read_site_file(name: str, filename: str) -> str:
    allowed = {"index.html", "style.css", "app.js", "manifest.json", "robots.txt", "sitemap.xml", "CNAME"}
    if filename not in allowed:
        raise ValueError(f"File '{filename}' is not editable.")
    p = site_dir(name) / "public" / filename
    return p.read_text(encoding="utf-8") if p.exists() else ""


def write_site_file(name: str, filename: str, content: str) -> dict[str, Any]:
    allowed = {"index.html", "style.css", "app.js", "manifest.json", "robots.txt", "sitemap.xml", "CNAME"}
    if filename not in allowed:
        raise ValueError(f"File '{filename}' is not editable.")
    p = site_dir(name) / "public" / filename
    p.write_text(content, encoding="utf-8")
    meta = get_site(name)
    meta.setdefault("timeline", []).append({"ts": now_iso(), "step": f"Saved update to {filename}"})
    return save_site_meta(name, meta)


def dns_guide(domain: str) -> dict[str, Any]:
    clean = domain.strip().replace("https://", "").replace("http://", "").split("/")[0] or "example.com"
    is_www = clean.startswith("www.")
    root = clean[4:] if is_www else clean
    return {
        "domain": clean,
        "free_hosting_note": "Free public URLs (*.github.io, *.pages.dev, *.vercel.app, *.web.app) need no purchase. Custom .com/.app domains must be registered at a domain registrar first.",
        "github_pages_dns": [
            {"type": "A", "host": "@", "value": "185.199.108.153"},
            {"type": "A", "host": "@", "value": "185.199.109.153"},
            {"type": "A", "host": "@", "value": "185.199.110.153"},
            {"type": "A", "host": "@", "value": "185.199.111.153"},
            {"type": "CNAME", "host": "www", "value": "<your-github-username>.github.io"},
        ],
        "cloudflare_pages": f"Connect your GitHub repo in Cloudflare Pages -> Custom domains -> Add '{root}' and 'www.{root}' (auto HTTPS).",
    }


def delete_site(name: str) -> None:
    sdir = site_dir(name)
    if sdir.exists():
        shutil.rmtree(sdir)


def main() -> int:
    parser = argparse.ArgumentParser(description="site-builder-ai (by Starlake) — Multi-Site Builder CLI")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("list", help="List all managed sites")

    p_new = sub.add_parser("create", help="Create a new website")
    p_new.add_argument("name")
    p_new.add_argument("--title", default="")
    p_new.add_argument("--tagline", default="Built with Starlake site-builder-ai.")
    p_new.add_argument("--template", choices=["landing", "saas", "portfolio", "links"], default="landing")
    p_new.add_argument("--domain", default="")
    p_new.add_argument("--owner", default="Starlake")

    p_st = sub.add_parser("status", help="Set site status (live/stopped)")
    p_st.add_argument("name")
    p_st.add_argument("state", choices=["live", "stopped"])

    p_dom = sub.add_parser("domain", help="Configure custom domain & print DNS records")
    p_dom.add_argument("name")
    p_dom.add_argument("domain")

    p_del = sub.add_parser("delete", help="Delete a site")
    p_del.add_argument("name")

    args = parser.parse_args()
    if args.cmd == "list" or not args.cmd:
        print(json.dumps(list_sites(), indent=2, ensure_ascii=False))
    elif args.cmd == "create":
        print(json.dumps(create_site(args.name, args.title, args.tagline, args.template, args.domain, args.owner), indent=2, ensure_ascii=False))
    elif args.cmd == "status":
        print(json.dumps(set_status(args.name, args.state), indent=2, ensure_ascii=False))
    elif args.cmd == "domain":
        meta = update_domain(args.name, args.domain)
        print(json.dumps({"site": meta, "dns": dns_guide(args.domain)}, indent=2, ensure_ascii=False))
    elif args.cmd == "delete":
        delete_site(args.name)
        print(json.dumps({"deleted": args.name}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
