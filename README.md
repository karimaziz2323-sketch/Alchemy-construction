# Alchemy Construction website

This is the marketing site for Alchemy Construction (alchemy-home.com). The company is an Orlando-based residential remodeling, pool and outdoor living contractor serving Central Florida.

It's plain HTML, CSS and JavaScript with no frameworks and nothing to install, so it loads fast on any device. It's hosted on **Hostinger** and deployed from this GitHub repository.

## Pages
- `index.html`: home page with a hero slideshow, services, pools and outdoor living, featured work, the Florida-built section, process, reviews and service area
- `services.html`: the six services in detail, plus an FAQ
- `portfolio.html`: filterable gallery with a full-screen viewer (swipe on phones)
- `about.html`: story, values, process and service area
- `contact.html`: consultation request form, phone and email
- `404.html`: page-not-found screen
- `.htaccess`: Hostinger settings (404 page, forced HTTPS, compression, caching)
- `robots.txt` and `sitemap.xml`: for search engines

## Deploying on Hostinger
1. Open hPanel, go to **Websites → Manage → Advanced → Git**.
2. Add this repository (`main` branch) with the install path left empty so it deploys to `public_html`.
3. Turn on **Auto deployment** and add the webhook URL Hostinger shows you to GitHub (repo **Settings → Webhooks**). After that, every push updates the live site.
4. In hPanel, make sure SSL is active for alchemy-home.com.

## Changing photos
The site uses free stock photos from Unsplash for now. Every photo is listed in **one place**, the `P = { ... }` list at the top of `tools/build.py`. Each slot has a name such as `kitchen-marble`, `pool-family` or `hero-home`.

To use your own photo:
1. Save it in `assets/img/photos/`, for example `assets/img/photos/kitchen-marble.jpg`. JPG or WebP about 1600–2000px wide works best. Keep each file under about 400 KB; a free tool like squoosh.app can shrink it.
2. In `tools/build.py`, change that slot's value from the Unsplash id to the file path:
   `"kitchen-marble": "assets/img/photos/kitchen-marble.jpg",`
3. Run `python tools/build.py`. It rewrites all the pages. Then commit and push.

You can also use a different Unsplash photo. Open it on unsplash.com and copy the id from its image address: the part after `photo-` in `images.unsplash.com/photo-XXXXXXXXXX-XXXXXXXXXXXX`.

**Edit text in `tools/build.py`, not in the .html files.** The HTML files are generated, so running the build would overwrite any direct edits.

## Before launch: replace these
| What | Where (in `tools/build.py`) |
| --- | --- |
| **Florida contractor license number** (Florida law requires it in advertising) | footer, search for `Licensed &amp; insured in the State of Florida` |
| **Sample reviews**: replace with real client reviews, then delete the "Sample reviews" note | `quotes = [...]` |
| Project photos (currently stock) | `P = {...}` |
| Home page stats ("6 specialties", "20+ communities") | `index.html` section, search `stat-num` |
| Business hours | contact section, search `Mon–Fri` |

## Contact form
The site has no server, so the form can't send email on its own yet. Until a form service is connected, it checks the visitor's answers and then lets them text, email (info@alchemy-home.com) or call the details in one tap.
To have requests land straight in your inbox, create a free form at formspree.io. Then put its URL in `data-endpoint=""` on the form in `tools/build.py` and rebuild.

## Brand
- Logo: `assets/img/logo.svg` (for light backgrounds), `logo-light.svg` (for dark backgrounds), `mark.svg` (symbol only), `favicon.svg`
- Colors: linen `#F4EEE6`, espresso `#221B16`, walnut `#2B221C`, terracotta `#A4472A`, warm sand `#E0B27A`, olive `#3B3A2C`
- Type: Schibsted Grotesk for headings and body, with Fraunces Italic for accent words. Both come from Google Fonts.

## Motion
The site uses a hero slideshow, the large "alchemy." wordmark rising letter by letter, image wipes, headline reveals, a statement that lights up as you scroll, counters, light parallax, a process timeline that fills in, and page transitions. All of it animates only position and opacity, so it stays smooth on phones. It switches off for visitors who turn on "reduce motion" on their device.
