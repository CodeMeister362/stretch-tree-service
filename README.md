# Stretch Tree Service

Website for Stretch Tree Service — tree removal, trimming, stump grinding, lot clearing and storm cleanup across the Columbia River Gorge.

- `build.py` generates every page into `site/` (what Netlify publishes). Edit content in `build.py`, then run `python3 build.py site` and commit.
- `static/` holds shared assets copied into `site/`: `styles.css`, `site.js`, images, icons.
- Quote form on `/contact/` uses Netlify Forms (`name="quote"`). Service pages link to `/contact/?service=<slug>` to pre-check the service.
- Security headers (CSP etc.) in `netlify.toml`.
- OR CCB #263245 · WA L&I #STRETTS745L6
