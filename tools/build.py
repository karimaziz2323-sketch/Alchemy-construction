#!/usr/bin/env python3
"""Generates the static HTML pages for the Alchemy Construction site."""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# =====================================================================
# PHOTOS: change pictures here.
# Each value is either an Unsplash photo id (e.g. "1785535573585-8f962fa3cda5")
# or a path to your own file, e.g. "assets/img/photos/kitchen-marble.jpg".
# Then run:  python tools/build.py
# =====================================================================
P = {
    "about-craftsman": "1505798577917-a65157d3320a",
    "bath-marble": "1771681278369-e2a5480b8c29",
    "bath-shower": "1584622650111-993a426fbf0a",
    "bath-spa": "1781344334947-60c704bafd51",
    "cta-dusk": "1786550860403-4a58f184643e",
    "great-room": "1758565811178-6341e9999f48",
    "hero-home": "1756435292384-1bf32eff7baf",
    "kitchen-family": "1774578342017-3885f7f52825",
    "kitchen-marble": "1785535573585-8f962fa3cda5",
    "kitchen-white": "1609347744403-2306e8a9ae27",
    "lanai-kitchen": "1762117361035-5cd4f9c24795",
    "living-refresh": "1583847268964-b28dc8f51f92",
    "outdoor-kitchen": "1762117360871-f11fbad00ee1",
    "pergola": "1769503236428-7773271074cf",
    "pool-deck": "1782203601219-c772fac676dc",
    "pool-family": "1786051385612-5fac26efaf88",
    "pool-garden": "1536745511564-a5fa6e596e7b",
    "pool-modern": "1783125126717-e9c855c86a63",
    "process-plans": "1772442198624-4fc4d7281e89",
    "renovation-progress": "1634586648651-f1fb9ec10d90",
    "whole-home": "1593696140826-c58b021acf8b",
}
PHONE = "(407) 731-7903"
TEL = "tel:+14077317903"
SITE = "https://alchemy-home.com/"
EMAIL = "info@alchemy-home.com"

# ---------- icons (Lucide-style, stroke) ----------
def icon(name, cls=""):
    p = {
        "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
        "arrow-ur": '<path d="M7 17 17 7"/><path d="M8 7h9v9"/>',
        "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
        "check": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
        "expand": '<path d="M15 3h6v6"/><path d="M9 21H3v-6"/><path d="m21 3-7 7"/><path d="m3 21 7-7"/>',
        "left": '<path d="m15 18-6-6 6-6"/>',
        "right": '<path d="m9 18 6-6-6-6"/>',
        "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
        "wind": '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/>',
        "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
        "drop": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7z"/>',
        "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
        "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m9 15 2 2 4-4"/>',
        "message": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
        "ruler": '<path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"/><path d="m14.5 12.5 2-2M11.5 9.5l2-2M8.5 6.5l2-2M17.5 15.5l2-2"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "pin": '<path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    }[name]
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

SPARK = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.2 7.8L22 12l-7.8 2.2L12 22l-2.2-7.8L2 12l7.8-2.2z"/></svg>'
MARK = ('<svg class="brand-mark" viewBox="0 0 48 48" fill="none" aria-hidden="true">'
        '<path d="M24 4.5 44.5 42H3.5Z" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>'
        '<path d="M12.5 27h23" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'
        '<path class="door" d="M20 42v-8.5a4 4 0 0 1 8 0V42"/></svg>')

# ---------- images (Unsplash CDN, responsive, auto WebP/AVIF) ----------
def is_local(src):
    return not src[0].isdigit()

def u(pid, w):
    if is_local(pid):
        return pid
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=72"

def img(pid, alt, sizes="100vw", eager=False, w=1600, h=1067, widths=(480, 800, 1200, 1600, 2200)):
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    if is_local(pid):
        return f'<img src="{pid}" alt="{alt}" width="{w}" height="{h}" {load} decoding="async">'
    srcset = ", ".join(f"{u(pid, x)} {x}w" for x in widths)
    return f'<img src="{u(pid, 1200)}" srcset="{srcset}" sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" {load} decoding="async">'

# ---------- services ----------
SERVICES = [
    ("whole-home", "Whole-Home Renovations", "Gut-to-studs transformations that rethink layout, light and flow.", P["whole-home"], "Bright open-concept living and dining room with neutral finishes"),
    ("kitchens", "Kitchen Remodels", "Islands, custom cabinetry and stone that make the kitchen the heart of home.", P["kitchen-marble"], "Modern kitchen with a large marble waterfall island and bar stools"),
    ("bathrooms", "Bathroom Remodels", "Spa-inspired primary baths, walk-in showers and freestanding tubs.", P["bath-spa"], "Remodeled bathroom with double vanity and freestanding soaking tub"),
    ("partial", "Additions &amp; Partial Remodels", "Room additions, garage conversions, flooring, built-ins and targeted updates.", P["living-refresh"], "Refreshed living room with large window and contemporary furniture"),
    ("pools", "Pools &amp; Spas", "New pools, spas and full pool remodels designed around how you live.", P["pool-family"], "Backyard swimming pool with paver deck behind a two-story home"),
    ("outdoor", "Outdoor Living", "Outdoor kitchens, lanais, pergolas and paver patios made for Florida evenings.", P["outdoor-kitchen"], "Covered outdoor kitchen and lounge area next to a pool"),
]

AREAS = ["Orlando", "Winter Park", "Windermere", "Dr. Phillips", "Lake Nona", "Oviedo", "Winter Springs", "Lake Mary",
         "Sanford", "Altamonte Springs", "Maitland", "Apopka", "Winter Garden", "Ocoee", "Clermont", "Kissimmee",
         "St. Cloud", "Celebration", "Davenport", "Lakeland"]

NAV = [("index.html", "Home"), ("services.html", "Services"), ("portfolio.html", "Portfolio"), ("about.html", "About"), ("contact.html", "Contact")]

def head(title, desc, page, preload=None):
    canonical = SITE + ("" if page == "index.html" else page)
    pre = f'\n  <link rel="preload" as="image" href="{u(preload, 1200)}" imagesrcset="{", ".join(f"{u(preload, x)} {x}w" for x in (480, 800, 1200, 1600, 2200))}" imagesizes="100vw" fetchpriority="high">' if preload else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#2B221C">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{u('1783125126717-e9c855c86a63', 1200)}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://images.unsplash.com" crossorigin>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{pre}
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,400&family=Schibsted+Grotesk:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="assets/css/styles.css">
  <script>document.documentElement.classList.add('js')</script>
  <script src="assets/js/main.js" defer></script>
</head>'''

def header(page):
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for h, t in NAV)
    mlinks = "".join(f'<li><a class="big" style="--i:{i}" href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for i, (h, t) in enumerate(NAV))
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="Alchemy Construction and Remodeling, home">
      {MARK}
      <span class="brand-text"><span class="brand-name">alchemy<i>.</i></span><span class="brand-sub">CONSTRUCTION &amp; REMODELING</span></span>
    </a>
    <nav class="nav" aria-label="Primary"><ul>{links}</ul></nav>
    <div class="header-actions">
      <a class="header-phone" href="{TEL}">{icon("phone")}{PHONE}</a>
      <a class="btn header-cta" href="contact.html"><span>Free consultation</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span class="bars"></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true">
  <nav aria-label="Mobile"><ul>{mlinks}</ul></nav>
  <div class="mm-foot">
    <a href="{TEL}">{PHONE}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <span class="muted" style="color:var(--on-dark-muted)">Orlando-based · Serving all of Central Florida</span>
  </div>
</div>'''

def cta_band(title="Let’s make your home<br><em>the one you imagined.</em>", text="Tell us what you’re dreaming about. We’ll meet you at your home, listen, and give you honest guidance on design, budget and timeline — no pressure."):
    return f'''<section class="cta-band" aria-labelledby="cta-title">
  <div class="bg" data-parallax="0.08">{img(P["cta-dusk"], "", sizes="100vw")}</div>
  <div class="container cta-inner">
    <p class="eyebrow" style="color:var(--gold)" data-reveal>Start your project</p>
    <h2 id="cta-title" class="split-lines">{title}</h2>
    <p class="lede" data-reveal style="--d:200">{text}</p>
    <div class="btn-row" data-reveal style="--d:300">
      <a class="btn btn--light" href="contact.html"><span>Book a free consultation</span>{icon("arrow")}</a>
      <a class="btn btn--outline-light" href="{TEL}">{icon("phone")}<span>{PHONE}</span></a>
    </div>
  </div>
</section>'''

def footer():
    svc = "".join(f'<li><a href="services.html#{a}">{t}</a></li>' for a, t, *_ in SERVICES)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="brand" href="index.html" aria-label="Alchemy Construction and Remodeling, home">{MARK}<span class="brand-text"><span class="brand-name">alchemy<i>.</i></span><span class="brand-sub">CONSTRUCTION &amp; REMODELING</span></span></a>
        <p>Residential construction, remodeling, pools and outdoor living. Based in Orlando, serving homeowners across Central Florida.</p>
      </div>
      <div><h2>Services</h2><ul>{svc}</ul></div>
      <div><h2>Company</h2><ul><li><a href="about.html">About us</a></li><li><a href="portfolio.html">Portfolio</a></li><li><a href="services.html#faq">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h2>Get in touch</h2><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="contact.html">Request a consultation</a></li><li><a href="about.html#areas">Orlando, FL &amp; Central Florida</a></li></ul></div>
    </div>
    <div class="footer-big" aria-hidden="true">alchemy<i>.</i></div>
  </div>
  <div class="container footer-bottom">
    <span>© <span data-year>2026</span> Alchemy Construction and Remodeling LLC. All rights reserved.</span>
    <!-- Florida law requires your contractor license number in advertising: replace the text below with e.g. "FL Lic. #CBC1234567" -->
    <span>Licensed &amp; insured in the State of Florida</span>
  </div>
</footer>
<div class="call-bar" aria-label="Quick contact">
  <a class="call" href="{TEL}">{icon("phone")}Call now</a>
  <a class="quote-link" href="contact.html">Free consultation</a>
</div>'''

def page(file, title, desc, body, preload=None):
    html = head(title, desc, file, preload)
    if file == "404.html":  # GitHub Pages serves 404 at any depth: pin relative URLs to the site root
        html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  <base href="/">', 1)
    html += "\n<body>\n" + header(file) + '\n<main id="main">\n' + body + "\n</main>\n" + footer() + "\n</body>\n</html>\n"
    with open(os.path.join(OUT, file), "w") as f:
        f.write(html)

def process_steps():
    steps = [
        ("In-home consultation", "Week 1", "We walk your home with you, listen to how you live, measure, and talk candidly about budget ranges and what’s possible."),
        ("Design &amp; proposal", "Weeks 2–4", "Layouts, 3D concepts and material direction come together in a detailed, line-item proposal — so you know exactly what you’re getting."),
        ("Selections &amp; permits", "Weeks 4–8", "We guide you through finishes and fixtures while we handle engineering, HOA approvals and county permits."),
        ("Construction", "Project-dependent", "A dedicated project manager runs a clean, protected job site and sends you progress updates every week."),
        ("Walkthrough &amp; warranty", "Completion", "We walk every detail with you, finish the punch list, and stand behind our work long after the final cleanup."),
    ]
    out = []
    for i, (t, when, d) in enumerate(steps, 1):
        out.append(f'''<li class="step"><span class="step-num">{i}</span><div class="step-body" data-reveal><span class="when">{when}</span><h3>{t}</h3><p class="muted">{d}</p></div></li>''')
    return '<ol class="process" style="list-style:none;margin:0;padding:0"><span class="process-line" aria-hidden="true"><i></i></span>' + "".join(out) + "</ol>"

def florida_features(light=False):
    feats = [
        ("wind", "Hurricane-ready", "Impact-rated windows and doors, proper tie-downs and code-compliant details for Florida’s wind zones."),
        ("sun", "Built for the heat", "Smart insulation, efficient HVAC and shading choices that keep summer bills — and rooms — cooler."),
        ("drop", "Moisture-smart", "Waterproofing, ventilation and materials chosen to stand up to humidity, rain and pool splash."),
        ("file", "Permits handled", "We manage county permits, inspections and HOA approvals from start to finish."),
    ]
    cls = "features features--light" if light else "features"
    items = "".join(f'<div class="feature" data-reveal><span class="feature-icon">{icon(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for ic, t, d in feats)
    return f'<div class="{cls}" data-stagger="110">{items}</div>'

# =====================================================================
# HOME
# =====================================================================
hero_slides = [
    (P["hero-home"], "Stone and stucco Florida home glowing at sunset", "Whole-home renovations"),
    (P["pool-modern"], "Modern home with a swimming pool and outdoor lounge area", "Pools &amp; outdoor living"),
    (P["kitchen-marble"], "Remodeled kitchen with a marble waterfall island", "Kitchen remodels"),
    (P["outdoor-kitchen"], "Covered outdoor kitchen beside a pool", "Outdoor kitchens"),
]
slides_html = "".join(
    f'<div class="hero-slide{" is-active" if i == 0 else ""}" data-caption="{cap}">{img(pid, alt, eager=(i == 0))}</div>'
    for i, (pid, alt, cap) in enumerate(hero_slides))
dots_html = "".join(f'<button class="hero-dot{" is-active" if i == 0 else ""}" type="button" aria-label="Show slide {i+1}: {cap}"></button>' for i, (_, _, cap) in enumerate(hero_slides))

marquee_items = ["Kitchen remodels", "Pools &amp; spas", "Bathroom remodels", "Outdoor kitchens", "Whole-home renovations", "Lanais &amp; pergolas", "Room additions", "Paver patios"]
mgroup = "".join(f"<span>{m}</span>{SPARK}" for m in marquee_items)

svc_rows = "".join(f'''<a class="service-row" href="services.html#{a}" data-reveal>
      <span class="num">0{i}</span><h3>{t}</h3><p>{d}</p>
      <span class="arrow">{icon("arrow-ur")}</span>
      <span class="thumb" aria-hidden="true">{img(pid, "", sizes="260px", w=800, h=600, widths=(400, 600))}</span>
    </a>''' for i, (a, t, d, pid, alt) in enumerate(SERVICES, 1))

featured = [
    (P["lanai-kitchen"], "Covered outdoor kitchen with island seating", "Outdoor kitchen &amp; lanai", "Outdoor living"),
    (P["kitchen-white"], "Bright white kitchen with marble islands and woven stools", "Coastal white kitchen", "Kitchen"),
    (P["pool-deck"], "Swimming pool with paver patio and lounge chairs", "Pool &amp; paver deck", "Pools"),
    (P["bath-marble"], "Bathroom with marble walls and a large plant", "Marble primary bath", "Bathroom"),
]
feat_html = "".join(f'''<a class="project" href="portfolio.html">
      <div class="project-media" data-reveal="clip">{img(pid, alt, sizes="(min-width:1100px) 50vw, (min-width:700px) 50vw, 100vw", w=1200, h=1500)}<span class="tag">{cat}</span><span class="project-view">{icon("arrow-ur")}</span></div>
      <div class="project-meta" data-reveal><h3>{t}</h3><span>View project</span></div>
    </a>''' for pid, alt, t, cat in featured)

areas_html = "".join(f'<li{" class=\"hq\"" if a == "Orlando" else ""}>{a}{" · HQ" if a == "Orlando" else ""}</li>' for a in AREAS)

map_svg = '''<svg viewBox="0 0 400 400" role="img" aria-label="Map graphic showing Orlando at the center of our Central Florida service area">
  <circle class="ring" cx="200" cy="200" r="190" stroke-dasharray="2 6"/>
  <circle class="ring" cx="200" cy="200" r="130" stroke-dasharray="2 6"/>
  <circle class="ring" cx="200" cy="200" r="70" stroke-dasharray="2 6"/>
  <circle class="ring pulse" cx="200" cy="200" r="190" stroke-width="1.5"/>
  <circle class="ring pulse d2" cx="200" cy="200" r="190" stroke-width="1.5"/>
  <circle class="ring pulse d3" cx="200" cy="200" r="190" stroke-width="1.5"/>
  <g font-family="Schibsted Grotesk, Arial, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5" fill="#6B5F55">
    <circle cx="232" cy="150" r="4" fill="#A4472A"/><text x="242" y="154">WINTER PARK</text>
    <circle cx="290" cy="128" r="4" fill="#A4472A"/><text x="300" y="132">OVIEDO</text>
    <circle cx="250" cy="80" r="4" fill="#A4472A"/><text x="260" y="84">SANFORD</text>
    <circle cx="125" cy="215" r="4" fill="#A4472A"/><text x="115" y="219" text-anchor="end">WINDERMERE</text>
    <circle cx="70" cy="200" r="4" fill="#A4472A"/><text x="60" y="186" text-anchor="end" dx="20">CLERMONT</text>
    <circle cx="250" cy="270" r="4" fill="#A4472A"/><text x="260" y="274">LAKE NONA</text>
    <circle cx="190" cy="320" r="4" fill="#A4472A"/><text x="200" y="324">KISSIMMEE</text>
    <circle cx="110" cy="130" r="4" fill="#A4472A"/><text x="30" y="118">APOPKA</text>
  </g>
  <circle cx="200" cy="200" r="14" fill="#2B221C"/><circle cx="200" cy="200" r="5" fill="#E0B27A"/>
  <text x="200" y="240" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="26" font-style="italic" fill="#221B16">Orlando</text>
</svg>'''

quotes = [
    ("They turned our dated 1990s kitchen into the room everyone gathers in. Clean job site, clear communication, and they finished when they said they would.", "Homeowner", "Kitchen remodel · Winter Park"),
    ("From the first sketch to the final walkthrough, the pool and lanai project was organized and stress-free. Our backyard feels like a resort now.", "Homeowner", "Pool &amp; outdoor living · Windermere"),
    ("We were nervous about a full renovation while living in the house. Their project manager kept us informed every single week.", "Homeowner", "Whole-home renovation · Lake Nona"),
]
quotes_html = "".join(f'<figure class="quote{" is-active" if i == 0 else ""}"><blockquote>{q}</blockquote><figcaption><cite><strong>{n}</strong><span>{m}</span></cite></figcaption></figure>' for i, (q, n, m) in enumerate(quotes))

home = f'''
<section class="hero" aria-label="Introduction">
  <div class="hero-media">{slides_html}</div>
  <div class="container hero-inner">
    <div class="hero-top">
      <div style="display:grid;gap:1.25rem">
        <p class="eyebrow" data-intro style="--d:500">Orlando · Serving all of Central Florida</p>
        <h1 class="split-lines">Construction &amp;<br>remodeling that<br><em>feels like home.</em></h1>
      </div>
      <div style="display:grid;gap:1.5rem">
        <p class="lede" data-intro style="--d:900">Residential construction, additions, full and partial remodels, pools and outdoor rooms — designed and built by one dedicated team, from first sketch to final walkthrough.</p>
        <div class="btn-row" data-intro style="--d:1050">
          <a class="btn btn--light" href="contact.html"><span>Book a free consultation</span>{icon("arrow")}</a>
          <a class="btn btn--outline-light" href="portfolio.html"><span>See our work</span></a>
        </div>
      </div>
    </div>
    <div class="hero-word-wrap" aria-hidden="true"><p class="hero-word">{"".join(f'<span style="--i:{i}">{c}</span>' for i, c in enumerate("alchemy"))}<span class="dot" style="--i:7">.</span></p></div>
    <div class="hero-foot" data-intro style="--d:1300">
      <div style="display:flex;align-items:center;gap:1.25rem;flex-wrap:wrap"><div class="hero-dots">{dots_html}</div><span class="hero-caption" aria-live="polite">{hero_slides[0][2]}</span></div>
      <a class="scroll-cue" href="#intro"><i></i>Scroll to explore</a>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track"><div class="marquee-group">{mgroup}</div><div class="marquee-group">{mgroup}</div></div></div>

<section class="section" id="intro" aria-labelledby="intro-title">
  <div class="container">
    <div class="intro-center">
      <p class="eyebrow" data-reveal>Who we are</p>
      <h2 id="intro-title" class="statement statement--center scrub-words">We’re Alchemy, an Orlando construction and remodeling company that turns <em>raw plans, dated rooms and tired backyards</em> into spaces you’ll love coming home to.</h2>
      <div class="intro-copy" data-reveal>
        <p class="lede">For more than five years, Central Florida families have trusted us with the projects that matter most: the kitchen they cook in every night, the bath they start each day in, and the backyard where summers happen.</p>
        <a class="btn btn--ghost" href="about.html"><span>Our story</span>{icon("arrow")}</a>
      </div>
    </div>
    <div class="stats" data-stagger="120">
      <div class="stat" data-reveal><span class="stat-num"><span data-count="5">5</span><sup>+</sup></span><span class="stat-label">Years remodeling Central Florida homes</span></div>
      <div class="stat" data-reveal><span class="stat-num"><span data-count="6">6</span></span><span class="stat-label">Core specialties under one roof</span></div>
      <div class="stat" data-reveal><span class="stat-num"><span data-count="1">1</span></span><span class="stat-label">Dedicated team from design to walkthrough</span></div>
      <div class="stat" data-reveal><span class="stat-num"><span data-count="20">20</span><sup>+</sup></span><span class="stat-label">Central Florida communities served</span></div>
    </div>
  </div>
</section>

<section class="section bg-sand" aria-labelledby="services-title">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow" data-reveal>What we do</p><h2 id="services-title" class="h2 split-lines" style="margin-top:1.25rem">Construction &amp; remodeling,<br><em class="display-italic">inside and out.</em></h2></div>
      <p class="lede" data-reveal>Whether it’s one room or the whole house, the pool or the patio — we bring the same craftsmanship, clear communication and respect for your home.</p>
    </div>
    <div class="services-list" data-stagger="80">{svc_rows}</div>
  </div>
</section>

<section class="section on-dark" aria-labelledby="outdoor-title">
  <div class="container split">
    <div class="split-media">
      <div class="frame" data-reveal="clip"><div data-parallax="0.06" style="height:100%">{img(P["pool-modern"], "Modern backyard with swimming pool and outdoor lounge seating", sizes="(min-width:960px) 50vw, 100vw", w=1200, h=1500)}</div></div>
      <div class="inset" data-reveal="scale" style="--d:400">{img(P["pergola"], "Wooden pergola over an outdoor dining area", sizes="(min-width:960px) 24vw, 42vw", w=800, h=800, widths=(400, 600, 800))}</div>
    </div>
    <div class="split-copy">
      <p class="eyebrow" data-reveal>Pools &amp; outdoor living</p>
      <h2 id="outdoor-title" class="h2 split-lines">Your backyard,<br><em class="display-italic" style="color:var(--gold)">reimagined.</em></h2>
      <p class="lede" data-reveal>In Central Florida, the backyard is a second living room. We design pools, spas and outdoor living spaces that feel like a private resort — and hold up to sun, storms and humidity.</p>
      <ul class="checklist" data-stagger="90">
        <li data-reveal>{icon("check")}<span>New pools, spas and full pool remodels with resurfacing, tile and pavers</span></li>
        <li data-reveal>{icon("check")}<span>Outdoor kitchens, fire features and covered lanais</span></li>
        <li data-reveal>{icon("check")}<span>Pergolas, screen enclosures, lighting and landscaping coordination</span></li>
      </ul>
      <div data-reveal><a class="btn btn--light" href="services.html#pools"><span>Explore outdoor living</span>{icon("arrow")}</a></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="work-title">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow" data-reveal>Selected work</p><h2 id="work-title" class="h2 split-lines" style="margin-top:1.25rem">Spaces made<br><em class="display-italic">for living.</em></h2></div>
      <div data-reveal><p class="lede" style="margin-bottom:1.5rem">A look at the kitchens, baths, pools and outdoor rooms we love to build.</p><a class="link-arrow" href="portfolio.html"><span>View full portfolio</span>{icon("arrow")}</a></div>
    </div>
    <div class="projects-grid projects-grid--feature">{feat_html}</div>
  </div>
</section>

<section class="section on-dark" aria-labelledby="fl-title" style="background:var(--green-2)">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow" data-reveal>Built for Florida</p><h2 id="fl-title" class="h2 split-lines" style="margin-top:1.25rem">Beautiful is the start.<br><em class="display-italic" style="color:var(--gold)">Built to last is the standard.</em></h2></div>
      <p class="lede" data-reveal>Florida homes face heat, humidity and hurricane season. Every material we choose and every detail we build accounts for it.</p>
    </div>
    {florida_features()}
  </div>
</section>

<section class="section" aria-labelledby="process-title">
  <div class="container process-wrap">
    <div class="sticky">
      <p class="eyebrow" data-reveal>How we work</p>
      <h2 id="process-title" class="h2 split-lines" style="margin-top:1.25rem">A clear process,<br><em class="display-italic">no surprises.</em></h2>
      <p class="lede" data-reveal style="margin-top:1.5rem">Remodeling should feel exciting, not stressful. Here’s exactly what working with us looks like.</p>
      <div class="process-img" data-reveal="clip">{img(P["process-plans"], "Project manager reviewing plans at a renovation site", sizes="40vw", w=1200, h=900)}</div>
    </div>
    {process_steps()}
  </div>
</section>

<section class="section on-dark" aria-labelledby="reviews-title">
  <div class="container">
    <p class="eyebrow" data-reveal>Client stories</p>
    <h2 id="reviews-title" class="sr-only">What our clients say</h2>
    <div class="quotes" style="margin-top:2.5rem" data-reveal>
      <div class="quote-track" aria-live="polite">{quotes_html}</div>
      <div class="quote-controls">
        <button class="round-btn q-prev" type="button" aria-label="Previous review">{icon("left")}</button>
        <span class="quote-count">01 / 03</span>
        <button class="round-btn q-next" type="button" aria-label="Next review">{icon("right")}</button>
      </div>
      <!-- SAMPLE REVIEWS: replace with real client reviews (e.g. from Google) before launch, then delete the note below. -->
      <span class="sample-note">Sample reviews · replace before launch</span>
    </div>
  </div>
</section>

<section class="section bg-sand" id="areas" aria-labelledby="areas-title">
  <div class="container areas">
    <div>
      <p class="eyebrow" data-reveal>Where we work</p>
      <h2 id="areas-title" class="h2 split-lines" style="margin-top:1.25rem">Based in Orlando.<br><em class="display-italic">Serving Central Florida.</em></h2>
      <p class="lede" data-reveal style="margin:1.5rem 0 2rem">Our crews work throughout Orange, Seminole, Osceola, Lake and Polk counties. Don’t see your city? Give us a call — we likely serve it.</p>
      <ul class="area-list" data-reveal>{areas_html}</ul>
    </div>
    <div class="map-art" data-reveal="scale">{map_svg}</div>
  </div>
</section>

{cta_band()}
'''
home += f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"Alchemy Construction and Remodeling LLC","url":"{SITE}","telephone":"+1-407-731-7903","email":"{EMAIL}","logo":"{SITE}assets/img/logo.svg","image":"{u(P["hero-home"], 1200)}","address":{{"@type":"PostalAddress","addressLocality":"Orlando","addressRegion":"FL","addressCountry":"US"}},"areaServed":[{",".join('{"@type":"City","name":"%s, FL"}' % a for a in AREAS)}],"description":"Residential construction, remodeling, renovations, pools and outdoor living in Orlando and Central Florida."}}</script>'''
page("index.html", "Alchemy Construction and Remodeling | Construction, Remodeling, Pools & Outdoor Living in Orlando, FL",
     "Orlando-based residential construction and remodeling company for kitchens, bathrooms, whole-home renovations, pools and outdoor living across Central Florida. Book a free consultation.",
     home, preload=hero_slides[0][0])

# =====================================================================
# SERVICES
# =====================================================================
svc_detail = {
    "whole-home": ("Some homes need more than a refresh. We reimagine layouts, open up walls, update systems and finishes, and coordinate every trade so your home feels brand new — without the move.",
                   ["Open-concept layouts", "Structural changes", "Electrical &amp; plumbing updates", "Flooring throughout", "Lighting design", "Impact windows &amp; doors"]),
    "kitchens": ("The kitchen is where life happens. We design around how you cook and gather, then build it with quality cabinetry, stone and fixtures that will look as good in ten years as they do on day one.",
                 ["Custom &amp; semi-custom cabinetry", "Quartz &amp; natural stone", "Islands &amp; layout changes", "Appliance packages", "Tile backsplashes", "Pantry &amp; storage solutions"]),
    "bathrooms": ("Turn an everyday bathroom into a personal retreat. Curbless walk-in showers, freestanding tubs, double vanities and waterproofing done right — because in Florida, moisture always finds a way.",
                  ["Primary suite remodels", "Walk-in &amp; curbless showers", "Tub-to-shower conversions", "Custom vanities", "Full waterproofing systems", "Aging-in-place upgrades"]),
    "partial": ("Not every project is a full gut. We’re just as happy updating a single room, replacing floors throughout, adding built-ins, converting a garage, or adding the extra space your family needs.",
                ["Flooring replacement", "Interior updates &amp; trim", "Built-ins &amp; closets", "Garage conversions", "Room additions", "Laundry &amp; mudrooms"]),
    "pools": ("A pool is the centerpiece of a Florida backyard. We build new pools and spas and remodel tired ones with fresh finishes, tile, decking and modern equipment — designed to match your home.",
              ["New pool &amp; spa construction", "Pool remodels &amp; resurfacing", "Waterline tile &amp; coping", "Paver &amp; travertine decks", "Water &amp; fire features", "Energy-efficient equipment"]),
    "outdoor": ("Enjoy the Florida lifestyle year-round with outdoor rooms built for real use: kitchens you’ll actually cook in, covered lanais that beat the afternoon storms, and patios made for entertaining.",
                ["Outdoor kitchens", "Covered lanais &amp; patios", "Pergolas", "Screen enclosures", "Paver patios &amp; walkways", "Outdoor lighting"]),
}
svc_nav = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t, *_ in SERVICES) + '<li><a href="#faq">FAQ</a></li>'
svc_sections = ""
for i, (a, t, d, pid, alt) in enumerate(SERVICES, 1):
    txt, pills = svc_detail[a]
    pill_html = "".join(f"<li>{p}</li>" for p in pills)
    svc_sections += f'''<article class="svc" id="{a}" aria-labelledby="{a}-t">
      <div class="svc-media" data-reveal="clip"><div data-parallax="0.05" style="height:100%">{img(pid, alt, sizes="(min-width:960px) 50vw, 100vw", w=1200, h=960)}</div></div>
      <div class="svc-copy">
        <span class="num" data-reveal>— 0{i}</span>
        <h2 id="{a}-t" class="split-lines">{t}</h2>
        <p class="lede" data-reveal>{txt}</p>
        <ul class="pill-list" data-reveal>{pill_html}</ul>
        <div data-reveal><a class="link-arrow" href="contact.html"><span>Plan my {t.split(" ")[0].lower().replace("&amp;", "")} project</span>{icon("arrow")}</a></div>
      </div>
    </article>'''

faqs = [
    ("How much does a remodel cost in Central Florida?", "Every home is different, so we give real numbers after an in-home consultation. As a rough guide, a single-room update can start in the tens of thousands, while kitchens, primary baths, pools and whole-home renovations scale with size, layout changes and finishes. Our line-item proposals show exactly where every dollar goes."),
    ("How long will my project take?", "Bathrooms and partial remodels often take a few weeks of construction; kitchens, pools and outdoor kitchens typically take one to three months; whole-home renovations take longer. Design and permitting usually add several weeks up front. You’ll get a written schedule before we start."),
    ("Do you handle permits and HOA approvals?", "Yes. We prepare drawings, pull permits with the county or city, schedule inspections and submit HOA applications when needed."),
    ("Can we live at home during the renovation?", "Usually, yes. We protect floors and furniture, contain dust, keep a clean job site and plan work so you keep access to the essentials. For whole-home projects we’ll talk through phasing options."),
    ("Are you licensed and insured?", "Yes. Alchemy Construction and Remodeling LLC is a licensed and insured Florida contractor. We’re happy to provide our license and insurance certificates during your consultation."),
    ("What areas do you serve?", "We’re based in Orlando and work throughout Central Florida, including Winter Park, Windermere, Lake Nona, Oviedo, Lake Mary, Clermont, Kissimmee and surrounding communities."),
]
faq_html = "".join(f'<details data-reveal><summary>{q}<span class="plus" aria-hidden="true"></span></summary><div class="answer"><p>{a}</p></div></details>' for q, a in faqs)
faq_ld = ",".join('{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}' % (q, a.replace("’", "'")) for q, a in faqs)

services = f'''
<section class="page-hero" aria-labelledby="page-title">
  <div class="hero-media" aria-hidden="true"><div data-parallax="0.12" style="height:110%;margin-top:-5%">{img(P["kitchen-white"], "", eager=True)}</div></div>
  <div class="container hero-inner">
    <nav class="breadcrumbs" aria-label="Breadcrumb" data-intro><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Services</span></nav>
    <h1 id="page-title" class="split-lines">Construction, remodeling<br>&amp; <em>outdoor living.</em></h1>
    <p class="lede" data-intro style="--d:600">Residential construction, additions and full or partial remodels for Central Florida homes, all built by one accountable team.</p>
  </div>
</section>
<nav class="svc-nav" aria-label="Services"><div class="container"><ul>{svc_nav}</ul></div></nav>
<div class="container">{svc_sections}</div>

<section class="section on-dark" style="background:var(--green-2)" aria-labelledby="fl2-title">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow" data-reveal>Every project</p><h2 id="fl2-title" class="h2 split-lines" style="margin-top:1.25rem">Built for life<br><em class="display-italic" style="color:var(--gold)">in Florida.</em></h2></div>
      <p class="lede" data-reveal>No matter the size of the job, the same standards apply.</p>
    </div>
    {florida_features()}
  </div>
</section>

<section class="section" id="faq" aria-labelledby="faq-title">
  <div class="container process-wrap">
    <div class="sticky">
      <p class="eyebrow" data-reveal>FAQ</p>
      <h2 id="faq-title" class="h2 split-lines" style="margin-top:1.25rem">Questions<br><em class="display-italic">we hear often.</em></h2>
      <p class="lede" data-reveal style="margin-top:1.5rem">Have one that isn’t here? Call us at <a href="{TEL}">{PHONE}</a>.</p>
    </div>
    <div class="faq">{faq_html}</div>
  </div>
</section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_ld}]}}</script>
{cta_band()}
'''
page("services.html", "Services | Kitchen, Bath, Whole-Home Remodels, Pools & Outdoor Living | Alchemy Construction and Remodeling",
     "Whole-home renovations, kitchen and bathroom remodels, partial remodels, pools, spas and outdoor living in Orlando and Central Florida.", services)

# =====================================================================
# PORTFOLIO
# =====================================================================
gallery = [
    (P["kitchen-marble"], "kitchen", "Marble waterfall kitchen", "Kitchen", "Modern kitchen with marble waterfall island"),
    (P["pool-family"], "pool", "Family backyard pool", "Pool", "Backyard swimming pool with paver deck"),
    (P["bath-spa"], "bath", "Spa primary bath", "Bathroom", "Bathroom with freestanding tub and double vanity"),
    (P["outdoor-kitchen"], "outdoor", "Poolside outdoor kitchen", "Outdoor living", "Covered outdoor kitchen next to the pool"),
    (P["whole-home"], "whole", "Open-concept living", "Whole home", "Open-plan dining and living area"),
    (P["kitchen-white"], "kitchen", "Coastal white kitchen", "Kitchen", "White kitchen with marble islands and woven stools"),
    (P["pool-deck"], "pool", "Pool &amp; travertine deck", "Pool", "Swimming pool with stone deck and lounge chairs"),
    (P["pergola"], "outdoor", "Pergola dining terrace", "Outdoor living", "Wooden pergola over an outdoor dining area"),
    (P["bath-marble"], "bath", "Marble guest bath", "Bathroom", "Bathroom with marble accents"),
    (P["living-refresh"], "whole", "Living room refresh", "Partial remodel", "Living room with large window and modern furniture"),
    (P["lanai-kitchen"], "outdoor", "Covered lanai kitchen", "Outdoor living", "Outdoor kitchen island with bar stools"),
    (P["pool-garden"], "pool", "Garden pool retreat", "Pool", "Pool with lounge chairs surrounded by trees"),
    (P["kitchen-family"], "kitchen", "Modern family kitchen", "Kitchen", "Kitchen island with bar stools and artwork"),
    (P["bath-shower"], "bath", "Walk-in glass shower", "Bathroom", "Modern bathroom with glass walk-in shower and vanity"),
    (P["great-room"], "whole", "Light-filled great room", "Whole home", "Living room with floor-to-ceiling windows"),
]
gal_html = "".join(f'''<button class="project" type="button" data-cat="{cat}" data-full="{u(pid, 2000)}" aria-label="Open {t.replace("&amp;", "and")} in full screen" data-reveal>
      <div class="project-media">{img(pid, alt, sizes="(min-width:1100px) 33vw, (min-width:640px) 50vw, 100vw", w=1200, h=1000, widths=(480, 800, 1200))}<span class="tag">{label}</span><span class="project-view">{icon("expand")}</span></div>
      <div class="project-meta"><h3>{t}</h3><span>{label}</span></div>
    </button>''' for pid, cat, t, label, alt in gallery)
filters = [("all", "All work"), ("kitchen", "Kitchens"), ("bath", "Bathrooms"), ("whole", "Whole &amp; partial"), ("pool", "Pools"), ("outdoor", "Outdoor living")]
filt_html = "".join(f'<button class="filter-btn" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in filters)

portfolio = f'''
<section class="page-hero" aria-labelledby="page-title">
  <div class="hero-media" aria-hidden="true"><div data-parallax="0.12" style="height:110%;margin-top:-5%">{img(P["pool-deck"], "", eager=True)}</div></div>
  <div class="container hero-inner">
    <nav class="breadcrumbs" aria-label="Breadcrumb" data-intro><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Portfolio</span></nav>
    <h1 id="page-title" class="split-lines">The work<br><em>speaks for itself.</em></h1>
    <p class="lede" data-intro style="--d:600">Kitchens, baths, whole-home renovations, pools and outdoor rooms across Central Florida.</p>
  </div>
</section>
<section class="section" aria-labelledby="gal-title">
  <div class="container">
    <h2 id="gal-title" class="sr-only">Project gallery</h2>
    <div class="filters" role="group" aria-label="Filter projects" data-reveal>{filt_html}</div>
    <p id="filter-status" class="sr-only" aria-live="polite"></p>
    <!-- Gallery images are stock photography placeholders. Replace with your own project photos (see README). -->
    <div class="gallery" data-stagger="60">{gal_html}</div>
  </div>
</section>
<dialog class="lightbox" aria-label="Project image viewer">
  <figure><img src="" alt=""><figcaption><strong class="lb-title"></strong><span class="lb-meta"></span></figcaption></figure>
  <button class="lb-btn lb-close" type="button" aria-label="Close">{icon("x")}</button>
  <button class="lb-btn lb-prev" type="button" aria-label="Previous image">{icon("left")}</button>
  <button class="lb-btn lb-next" type="button" aria-label="Next image">{icon("right")}</button>
</dialog>
{cta_band("Picture your home<br><em>in this gallery.</em>")}
'''
page("portfolio.html", "Portfolio | Remodels, Pools & Outdoor Living | Alchemy Construction and Remodeling",
     "Browse kitchen and bathroom remodels, whole-home renovations, pools and outdoor living projects by Alchemy Construction in Central Florida.", portfolio)

# =====================================================================
# ABOUT
# =====================================================================
values = [
    ("Honesty first", "Clear, line-item proposals and straight answers about cost and schedule — before we ever pick up a hammer."),
    ("Craft that lasts", "We choose materials and methods suited to Florida’s climate and build every detail to stand up to daily life."),
    ("Respect for your home", "Protected floors, contained dust, tidy sites and crews who treat your home like their own."),
    ("Always in touch", "One project manager, weekly updates, and calls returned. You’ll never wonder what’s happening."),
]
val_html = "".join(f'<div class="value-card" data-reveal><span class="vnum">0{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(values, 1))
about = f'''
<section class="page-hero" aria-labelledby="page-title">
  <div class="hero-media" aria-hidden="true"><div data-parallax="0.12" style="height:110%;margin-top:-5%">{img(P["whole-home"], "", eager=True)}</div></div>
  <div class="container hero-inner">
    <nav class="breadcrumbs" aria-label="Breadcrumb" data-intro><a href="index.html">Home</a><span aria-hidden="true">/</span><span>About</span></nav>
    <h1 id="page-title" class="split-lines">Turning the ordinary<br><em>into something rare.</em></h1>
    <p class="lede" data-intro style="--d:600">That’s the alchemy. It’s also how we approach every home we work on.</p>
  </div>
</section>
<section class="section" aria-labelledby="story-title">
  <div class="container intro-grid">
    <div>
      <p class="eyebrow" data-reveal>Our story</p>
      <h2 id="story-title" class="statement scrub-words" style="margin-top:1.5rem">Alchemy Construction and Remodeling was founded in Orlando with a simple belief: building or remodeling your home should feel <em>exciting, not stressful.</em></h2>
    </div>
    <div class="intro-copy" data-reveal>
      <p class="lede">For more than five years we’ve helped Central Florida homeowners update kitchens and baths, reimagine whole homes and build the backyards they’d always wanted.</p>
      <p class="muted">We’re big enough to handle full renovations, pools and outdoor living, and small enough that you’ll always know who’s responsible for your project. Every job is run by a dedicated project manager and built by experienced craftspeople and trusted trade partners.</p>
    </div>
  </div>
  <div class="container" style="margin-top:clamp(3rem,2rem + 4vw,6rem)">
    <div class="story-img" data-reveal="clip"><div data-parallax="0.06" style="height:100%">{img(P["about-craftsman"], "Carpenter cutting trim with a miter saw during a home renovation", sizes="100vw", w=1600, h=900)}</div></div>
  </div>
</section>
<section class="section bg-sand" aria-labelledby="values-title">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow" data-reveal>What we stand for</p><h2 id="values-title" class="h2 split-lines" style="margin-top:1.25rem">The way<br><em class="display-italic">we work.</em></h2></div>
      <p class="lede" data-reveal>Four promises we make to every homeowner, on every project.</p>
    </div>
    <div class="values" data-stagger="110">{val_html}</div>
  </div>
</section>
<section class="section" aria-labelledby="process-title">
  <div class="container process-wrap">
    <div class="sticky">
      <p class="eyebrow" data-reveal>Our process</p>
      <h2 id="process-title" class="h2 split-lines" style="margin-top:1.25rem">From first call<br><em class="display-italic">to final walkthrough.</em></h2>
      <div class="process-img" data-reveal="clip">{img(P["renovation-progress"], "Interior room mid-renovation with temporary supports", sizes="40vw", w=1200, h=900)}</div>
    </div>
    {process_steps()}
  </div>
</section>
<section class="section bg-sand" id="areas" aria-labelledby="areas-title">
  <div class="container areas">
    <div>
      <p class="eyebrow" data-reveal>Service area</p>
      <h2 id="areas-title" class="h2 split-lines" style="margin-top:1.25rem">Proudly Orlando.<br><em class="display-italic">All of Central Florida.</em></h2>
      <p class="lede" data-reveal style="margin:1.5rem 0 2rem">From Lake Mary to Kissimmee and Clermont to Oviedo, we’re close by.</p>
      <ul class="area-list" data-reveal>{areas_html}</ul>
    </div>
    <div class="map-art" data-reveal="scale">{map_svg}</div>
  </div>
</section>
{cta_band()}
'''
page("about.html", "About Us | Orlando Remodeling Contractor | Alchemy Construction and Remodeling",
     "Alchemy Construction and Remodeling is an Orlando-based residential construction and remodeling company with 5+ years transforming kitchens, baths, whole homes, pools and outdoor spaces across Central Florida.", about)

# =====================================================================
# CONTACT
# =====================================================================
svc_chips = "".join(f'<label class="chip"><input type="checkbox" name="service" value="{t.replace("&amp;", "&")}"><span>{t}</span></label>' for a, t, *_ in SERVICES)
contact = f'''
<section class="page-hero" aria-labelledby="page-title" style="min-height:58vh;min-height:58svh">
  <div class="hero-media" aria-hidden="true"><div data-parallax="0.12" style="height:110%;margin-top:-5%">{img(P["lanai-kitchen"], "", eager=True)}</div></div>
  <div class="container hero-inner">
    <nav class="breadcrumbs" aria-label="Breadcrumb" data-intro><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Contact</span></nav>
    <h1 id="page-title" class="split-lines">Let’s talk about<br><em>your home.</em></h1>
  </div>
</section>
<section class="section" aria-labelledby="form-title">
  <div class="container contact-grid">
    <div class="contact-card">
      <div data-reveal>
        <p class="eyebrow">Free in-home consultation</p>
        <p class="lede" style="margin-top:1.25rem">Share a few details and we’ll reach out within one business day to schedule a visit. No pressure, no obligation.</p>
      </div>
      <div class="contact-item" data-reveal><span class="label">Call or text</span><a href="{TEL}">{PHONE}</a></div>
      <div class="contact-item" data-reveal><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="contact-item" data-reveal><span class="label">Based in</span><p>Orlando, Florida</p></div>
      <div class="contact-item" data-reveal><span class="label">Serving</span><p>All of Central Florida</p></div>
      <div class="contact-item" data-reveal><span class="label">Hours</span><p>Mon–Fri 8am–6pm<br>Sat by appointment</p></div>
    </div>
    <div data-reveal>
      <h2 id="form-title" class="h3" style="margin-bottom:1.5rem">Tell us about your project</h2>
      <!-- To receive submissions by email, create a free form at formspree.io and set data-endpoint="https://formspree.io/f/XXXX" below. -->
      <form class="form" id="quote-form" data-endpoint="" novalidate>
        <div class="form-row">
          <div class="field"><label for="f-name">Full name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><span class="error" id="e-name">Please enter your name.</span></div>
          <div class="field"><label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="e-phone"><span class="error" id="e-phone">Please enter a 10-digit phone number.</span></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-email">Email <span class="hint">(optional)</span></label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-city">City <span class="req" aria-hidden="true">*</span></label><input id="f-city" name="city" type="text" autocomplete="address-level2" required aria-describedby="e-city" placeholder="e.g. Winter Park"><span class="error" id="e-city">Please tell us where the project is.</span></div>
        </div>
        <fieldset class="field"><legend>What are you planning? <span class="hint">Select all that apply</span></legend><div class="chips">{svc_chips}</div></fieldset>
        <div class="form-row">
          <div class="field"><label for="f-budget">Estimated budget</label><select id="f-budget" name="budget"><option value="">Select a range</option><option>Under $25,000</option><option>$25,000 – $50,000</option><option>$50,000 – $100,000</option><option>$100,000 – $200,000</option><option>$200,000+</option><option>Not sure yet</option></select></div>
          <div class="field"><label for="f-timeline">Ideal start</label><select id="f-timeline" name="timeline"><option value="">Select a timeframe</option><option>As soon as possible</option><option>1–3 months</option><option>3–6 months</option><option>6+ months</option><option>Just exploring</option></select></div>
        </div>
        <div class="field"><label for="f-msg">Project details <span class="hint">(optional)</span></label><textarea id="f-msg" name="message" placeholder="Tell us about your home and what you’d like to change."></textarea></div>
        <div style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave blank<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="form-foot">
          <small>We’ll only use your details to contact you about your project.</small>
          <button class="btn" type="submit"><span>Request my consultation</span>{icon("arrow")}</button>
        </div>
      </form>
      <div class="form-status" role="status" aria-live="polite" style="margin-top:1.5rem"></div>
    </div>
  </div>
</section>
'''
page("contact.html", "Contact | Free Remodeling Consultation in Orlando | Alchemy Construction and Remodeling",
     "Request a free in-home consultation for your remodel, pool or outdoor living project in Orlando and Central Florida. Call (407) 731-7903 or email info@alchemy-home.com.", contact)

# =====================================================================
# 404
# =====================================================================
nf = f'''
<section class="page-hero" aria-labelledby="page-title" style="min-height:100vh;min-height:100svh">
  <div class="hero-media" aria-hidden="true">{img(P["renovation-progress"], "", eager=True)}</div>
  <div class="container hero-inner">
    <p class="eyebrow" style="color:var(--gold)" data-intro>Error 404</p>
    <h1 id="page-title" class="split-lines">This room is<br><em>still under construction.</em></h1>
    <p class="lede" data-intro style="--d:600">The page you’re looking for doesn’t exist or has moved.</p>
    <div class="btn-row" data-intro style="--d:800"><a class="btn btn--light" href="index.html"><span>Back to home</span>{icon("arrow")}</a></div>
  </div>
</section>
'''
page("404.html", "Page not found | Alchemy Construction and Remodeling", "The page you’re looking for could not be found.", nf)

print("ok")
