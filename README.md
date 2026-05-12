# reap-link

Static redirect site for `reap.zapier.app` with Open-Graph tags.

## Why this exists

Zapier Interfaces (which hosts `reap.zapier.app`) does not expose any
way to set custom Open-Graph meta tags, so LinkedIn / Facebook /
Twitter / Slack previews of `reap.zapier.app` show no title, no
description, no thumbnail.

`reap-link.vercel.app` solves this with a one-file static site: a
single `index.html` that ships the OG tags + redirects normal
browsers to `reap.zapier.app` in <50ms via JavaScript (with a
`<meta refresh>` fallback for JS-disabled clients).

Crawlers like LinkedInBot don't execute JS or follow the
meta-refresh — they just read the OG tags and produce a proper
share card.

## Files

- `index.html` — the entry point with OG tags + redirect
- `og-image.png` — 1200x630 OG image (1.91:1 aspect ratio)
- `scripts/make-og-image.py` — regenerates the OG image with Python + Pillow
- `vercel.json` — Vercel static-site config

## Regenerate the OG image

```bash
py scripts/make-og-image.py
```

## Deploy

Vercel auto-deploys on push to `main`.
