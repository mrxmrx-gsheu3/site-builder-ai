<div align="center" dir="rtl">

<img src="./assets/banner.jpg" alt="site-builder-ai by Starlake banner" width="100%" />

# site-builder-ai

**من Starlake — ابني، عدّل، شغّل وأوقف، وعاين وانشر مواقع كثيرة بواجهة استوديو داكنة فخمة وحقوق `© 2026 Starlake` مع دعم النطاقات (`.com`, `.app`, `www`) والاستضافة المجانية.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/site-builder-ai?style=for-the-badge&color=8B5CF6&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/site-builder-ai/stargazers)
[![Brand](https://img.shields.io/badge/Brand-Starlake-06B6D4?style=for-the-badge&labelColor=09090B)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)

</div>

---

<div dir="rtl">

## أهم المميزات

- **استوديو إدارة المواقع المباشر (`scripts/site_studio.py`):** يفتح على `http://127.0.0.1:8788` ويسمح لك **بإنشاء مواقع كثيرة، تعديل الأكواد (`HTML/CSS/JS/CNAME`) مباشرة، تشغيل أو إيقاف أي موقع، ومعاينة فورية** مع خط زمني لكل تحديث.
- **حقوق `Starlake` مدمجة تلقائياً:** كل موقع يتولد فيه `© 2026 Starlake. All rights reserved.` مع ملفات SEO كاملة (`robots.txt`, `sitemap.xml`, `manifest.json`).
- **دعم النطاقات والاستضافة المجانية:** يولّد ملف `CNAME` وسجلات `A / CNAME DNS` لأي نطاق (`www`, `.com`, `.app`) — بالإضافة لروابط مجانية فورية عبر **GitHub Pages** و **Cloudflare Pages** و **Vercel** و **Firebase Hosting**.
- **توضيح مهم:** النطاقات المجانية (`*.github.io`, `*.pages.dev`, `*.vercel.app`) مجانية 100%، أما حجز نطاق `.com` أو `.app` مخصص فيحتاج شراء/ملكية النطاق من مسجّل نطاقات ثم ربط DNS.

</div>

---

<p align="center">
  <img src="./assets/architecture.jpg" alt="architecture" width="100%" />
</p>

<p align="center">
  <img src="./assets/preview.jpg" alt="studio preview" width="100%" />
</p>

---

<div dir="rtl">

## التشغيل على Termux
</div>

```bash
pkg update -y && pkg install -y python git && git clone https://github.com/mrxmrx-gsheu3/site-builder-ai.git && cd site-builder-ai && bash termux_run.sh
```

<div dir="rtl">

## تشغيل استوديو Starlake المباشر
</div>

```bash
python3 scripts/site_studio.py
```

<div dir="rtl">

ثم افتح **`http://127.0.0.1:8788`** في المتصفح.

© 2026 Starlake · لا تنسَ دعم المستودع بـ **نجمة ⭐**!
</div>
