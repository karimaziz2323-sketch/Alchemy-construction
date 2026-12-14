# Alchemy Construction — website

Static marketing site for Alchemy Construction, an Orlando-based residential remodeling, pool and outdoor living company serving Central Florida.

Plain HTML, CSS and JavaScript. No build step and no dependencies, so it is fast on any device and hosts free on GitHub Pages.

## Pages
- `index.html` — home (hero slideshow, services, pools & outdoor living, featured work, Florida-built standards, process, reviews, service area)
- `services.html` — the six services in detail, plus FAQ
- `portfolio.html` — filterable gallery with full-screen viewer
- `about.html` — story, values, process, service area
- `contact.html` — consultation request form
- `404.html` — not-found page

## Hosting on GitHub Pages
Settings → Pages → Source: **Deploy from a branch** → Branch: `main`, folder `/ (root)`.
The site will be at `https://karimaziz2323-sketch.github.io/Alchemy-construction/`.
When you buy a domain, add it under Settings → Pages → Custom domain, then update the `canonical`/`og:url` links and the `<base href>` in `404.html` (change it to `/`).

## Before launch: replace these
| What | Where |
| --- | --- |
| **Florida contractor license number** (required in advertising by Florida law) | Footer in every page: search for `Licensed &amp; insured in the State of Florida` |
| Email address (after the domain is set up) | `contact.html` (commented placeholder), footer |
| **Sample reviews** — replace with real client reviews, then delete the "Sample reviews" note | `index.html`, section "Client stories" |
| Project photos — the current images are free stock photos from Unsplash, not your projects | All pages; swap the `photo-…` URLs or add your own files under `assets/img/` |
| Stats on the home page ("6 specialties", "20+ communities") | `index.html`, `.stats` |
| Business hours | `contact.html` |

## Contact form
GitHub Pages has no server. Until a form service is connected, the form validates the request and lets the visitor text or call the details to (407) 731-7903.
To receive submissions by email: create a free form at formspree.io, then set `data-endpoint="https://formspree.io/f/XXXX"` on `<form id="quote-form">` in `contact.html`.

## Brand
- Logo: `assets/img/logo.svg` (dark), `assets/img/logo-light.svg` (on dark), `assets/img/mark.svg`, `assets/img/favicon.svg`
- Colors: ivory `#F7F3EC`, palm green `#1B2A24`, bronze `#8A5A22`, gold `#C9A26A`, ink `#1B1F1D`
- Type: Cormorant Garamond (headings) and Manrope (body), from Google Fonts

## Motion
Scroll reveals, image wipes, split-line headings, a scroll-lit statement, counters, light parallax, a hero slideshow and page transitions. Everything uses transform/opacity only and is switched off for visitors who set "reduce motion" on their device.
