#!/usr/bin/env python3
"""Builds the Stretch Tree Service site.

  python3 build.py site               -> production build (clean URLs), what Netlify publishes
  python3 build.py /tmp/out --preview -> relative links to .../index.html, for viewing as plain files

Edit the content below, run the build, commit the `site/` folder.
"""
import html, json, shutil, sys, datetime
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
PREVIEW = "--preview" in sys.argv
BASE = "https://stretchtreeservice.com"
TODAY = datetime.date.today().isoformat()
PHONE, TEL = "(541) 399-4222", "+15413994222"
CCB, LNI = "263245", "STRETTS745L6"
MAPS = "https://www.google.com/maps/place/Stretch+Tree+Service/data=!4m2!3m1!1s0x54960f0c55377389:0x6833c8d494a33bf3"
REVIEW_URL = "https://www.google.com/search?q=Stretch+Tree+Service+Hood+River+reviews#lrd=0x54960f0c55377389:0x6833c8d494a33bf3,3,,,,"
TOWNS_OR = ["Hood River", "Odell", "Parkdale", "Mosier", "The Dalles", "Cascade Locks"]
TOWNS_WA = ["White Salmon", "Bingen", "Underwood", "Trout Lake", "Lyle", "Carson", "Stevenson"]
FORM_TOWNS = ["Hood River", "White Salmon", "The Dalles", "Underwood", "Trout Lake", "Odell", "Parkdale",
              "Bingen", "Lyle", "Mosier", "Carson", "Stevenson", "Cascade Locks"]
e = html.escape

ICONS = {
 "removal": '<path d="M16 3 6 17h5l-3 6h16l-3-6h5Z" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="M16 23v6M4 29h24" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/>',
 "hazard": '<path d="M16 4 29 27H3Z" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="M16 12v7M16 22.5v1" stroke="#d69a63" stroke-width="2.4" stroke-linecap="round"/>',
 "trim": '<circle cx="9" cy="23" r="4" fill="none" stroke="#d69a63" stroke-width="2"/><circle cx="23" cy="23" r="4" fill="none" stroke="#d69a63" stroke-width="2"/><path d="M11.5 20 24 4M20.5 20 8 4" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/>',
 "stump": '<ellipse cx="16" cy="12" rx="11" ry="5" fill="none" stroke="#d69a63" stroke-width="2"/><ellipse cx="16" cy="12" rx="5" ry="2" fill="none" stroke="#d69a63" stroke-width="1.5"/><path d="M5 12v10c0 3 5 5 11 5s11-2 11-5V12" fill="none" stroke="#d69a63" stroke-width="2"/>',
 "lot": '<path d="M3 27h26" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/><path d="M8 5 3 15h10Z M8 15v6" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="M16 21h12v6H16z M19 21l2-6h5l2 6" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/>',
 "storm": '<path d="M8 14a6 6 0 0 1 11-5 5 5 0 1 1 3 9H9a4 4 0 0 1-1-4Z" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="m16 19-3 6h5l-3 5" fill="none" stroke="#d69a63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
}
def icon(k): return f'<svg viewBox="0 0 32 32" aria-hidden="true">{ICONS[k]}</svg>'

# ---------------------------------------------------------------- reviews (real, from Google)
REVIEWS = [
 ("I used Stretch tree service earlier this year when a storm brought large tree limbs down on my car and around my house. Nick, the owner, was professional in responding and in removing the limbs from my car and property. We also decided to take the tree down, as it was dying, to ensure this did not happen again. He did all of this in the same day for a very fair price. I will be recommending to all of my friends that need tree removal.",
  "Zachary W.", "Storm cleanup & removal", {"storm", "removal", "hazard"}),
 ("Just had Nick cut down 4 trees for us. He & his crew are very efficient, safe & professional! They left the area very clean too! His prices are very reasonable! I highly recommend him! Thank you Nick!",
  "Susan H.", "Tree removal", {"removal"}),
 ("Nick is very professional and diligent. He fell a few trees for me that were potentially going to fall on my house. He limbed them, then topped them in several pieces. He cleaned up after himself and left me with a great appreciation of his trade.",
  "Sharon C.", "Hazard tree removal", {"hazard", "removal", "storm"}),
 ("Nick is an energetic and talented arborist. He took out a large difficult Walnut tree that was sick and needed to go. He did a professional job from the bid through to the completion of the work. I recommend him for your tree felling requirements and his prices are competitive.",
  "Lester A.", "Tree removal", {"removal", "hazard"}),
 ("Nick and the team were always on time, tackled some really big trees and kept in great communication. will hire them again",
  "Dennis C.", "Trimming & removal", {"trim", "removal"}),
 ("On time, clean work site, cost indicative of a safe and professional team.",
  "Kathryn T.", "Trimming & removal", {"trim", "removal"}),
]

# ---------------------------------------------------------------- services
SERVICES = [
 dict(slug="tree-removal", k="removal", name="Tree Removal", form="Tree Removal", img="removal",
  short="Safe takedown of dead, leaning, or crowding trees — big or small.",
  title="Tree Removal in Hood River & the Columbia River Gorge | Stretch Tree Service",
  desc="Safe tree removal in Hood River, White Salmon, The Dalles and across the Columbia River Gorge. Sectional takedowns, crane picks and full cleanup. Licensed & insured in OR & WA. Free estimates.",
  h1="Tree removal in Hood River & the Gorge",
  lead="Big firs over the roof, dead pines, a walnut crowding the house — we take trees down safely, even where there's no room to drop them.",
  body=[("Built for tight spots",
         ["Most trees in town can't just be felled. We climb and rig each tree down in controlled sections, lowering wood with ropes so nothing lands on the roof, fence, or garden. When a job calls for it, we bring in a crane to pick big sections straight out of the yard.",
          "Every removal starts with a free, on-site estimate. You get a firm price before any work starts — and a straight answer if a tree can be saved with trimming instead."])],
  ticks=["Climbing and rigged sectional removal near homes and outbuildings", "Crane-assisted removals for big trees in tight yards",
         "Dead, dying, diseased and beetle-killed trees", "Brush chipped and hauled, or left as mulch", "Firewood rounds left on request", "Stump grinding to finish the job"],
  faqs=[("How much does tree removal cost?", "It depends on the tree's size, lean, what's underneath it, and how we can get equipment in. That's why estimates are free and on-site — you get a firm price before we start."),
        ("Do you clean up afterward?", "Yes. Brush is chipped and hauled or left as mulch, the area is raked, and wood can be hauled off or cut to firewood length — your call."),
        ("Can you grind the stump too?", "Yes — we can grind it the same day or come back. See stump grinding.")]),
 dict(slug="hazard-tree-removal", k="hazard", name="Hazard Tree Removal", form="Hazard Tree Removal", img="sectional",
  short="Leaning, cracked, or dead trees threatening your home — handled before they fall.",
  title="Hazard Tree Removal in Hood River & the Gorge | Stretch Tree Service",
  desc="Leaning, dead or cracked tree near your house? Stretch Tree Service assesses and safely removes hazard trees in Hood River, White Salmon and the Columbia River Gorge. Free estimates.",
  h1="Hazard tree removal",
  lead="A tree leaning toward the house or dead at the top is a problem waiting for the next windstorm. We'll look it over for free and take it down safely before it comes down on its own.",
  body=[("Warning signs to watch for", None),
        ("How we take them down",
         ["Hazard trees are often the ones you can't just drop — they lean the wrong way, or the wood is too weak to trust. We limb the tree, then take the top down in pieces and lower them on ropes, working down to a stump you can grind out later.",
          "If a tree isn't actually a hazard, we'll tell you. Sometimes removing a few dead limbs is all it needs."])],
  signs=["A lean that's getting worse, or soil heaving up on one side", "Dead or bare branches at the top of the tree",
         "Cracks, splits, or a hollow sound in the trunk", "Mushrooms, rot, or loose bark at the base",
         "Big dead limbs over the roof, driveway, or play area", "Trees newly exposed to wind after neighbors came down"],
  ticks=["Free on-site hazard assessment", "Climbing, limbing and topping in sections", "Rigged lowering over roofs, fences and gardens",
         "Full cleanup and haul-off", "Photos and a written estimate for your records or insurer"],
  faqs=[("Will my insurance pay for it?", "It depends on your policy — many only pay after a tree causes damage. We can provide photos and a written estimate to send to your insurer."),
        ("How fast can you come out?", "Call or text (541) 399-4222. For a tree that's actively threatening the house, we prioritize getting out to look at it.")]),
 dict(slug="tree-trimming", k="trim", name="Tree Trimming", form="Tree Trimming", img="trim",
  short="Thinning, deadwood and clearance to keep trees healthy and off your roof.",
  title="Tree Trimming & Pruning in Hood River & the Gorge | Stretch Tree Service",
  desc="Tree trimming and pruning in Hood River, White Salmon and the Columbia River Gorge: crown thinning, deadwood removal, roof clearance, limbing up for defensible space and view pruning.",
  h1="Tree trimming & pruning",
  lead="Good pruning keeps a tree healthy and keeps limbs off your roof, driveway, and view of the river.",
  body=[("Trimming done right",
         ["We climb to make clean cuts where they belong — thinning the crown so wind passes through, taking out dead and crossing branches, and lifting limbs off roofs, wires and driveways."]),
        ("When to trim",
         ["Late fall through winter is the best time for most pruning, while trees are dormant. Dead or dangerous limbs can come off any time of year."])],
  ticks=["Crown thinning and deadwood removal", "Roof, driveway and structure clearance", "Limbing up for defensible space before fire season", "View pruning", "Cleanup and haul-off included"],
  faqs=[("Can you reduce the height of a tree?", "Yes. We can reduce or top a tree to the height you want — we'll walk through the options with you at the estimate."),
        ("Do you haul away the branches?", "Yes. Brush is chipped and hauled, or we leave the chips if you want them for mulch.")]),
 dict(slug="stump-grinding", k="stump", name="Stump Grinding", form="Stump Grinding", img="stump",
  short="Stumps ground below grade so you can replant, lay sod, or build.",
  title="Stump Grinding in Hood River & the Columbia River Gorge | Stretch Tree Service",
  desc="Stump grinding in Hood River, White Salmon, The Dalles and the Columbia River Gorge. Stumps ground below grade, surface roots removed, chips left or hauled. Free estimates.",
  h1="Stump grinding",
  lead="Get your yard back. We grind stumps below grade so you can replant, lay sod, or build right over the spot.",
  body=[("One stump or a whole yard",
         ["Whether the tree came down last week or ten years ago, we grind the stump and its surface roots below ground level. You choose whether we leave the grindings to fill the hole and use as mulch, or haul them away.",
          "Stump grinding pairs well with a removal — we can do both on the same visit."])],
  ticks=["Grinding below ground level", "Surface roots ground out", "Grindings left as mulch or hauled away", "Single stumps or whole properties", "Stumps from any removal, not just ours"],
  faqs=[("Will you grind a stump another company left?", "Yes. We grind stumps no matter who took the tree down."),
        ("What's left after grinding?", "A pile of wood chips and soil. We can rake it into the hole to settle, spread it as mulch, or haul it away.")]),
 dict(slug="lot-clearing", k="lot", name="Lot Clearing", form="Lot Clearing", img="hero",
  short="Brush and trees cleared for building sites, pastures and firebreaks.",
  title="Lot Clearing & Fuel Reduction in the Columbia River Gorge | Stretch Tree Service",
  desc="Lot clearing in Hood River and the Columbia River Gorge: selective or full clearing for building sites and pastures, brush removal and fire-season fuel reduction. Licensed in OR & WA.",
  h1="Lot clearing & fuel reduction",
  lead="Prepping a building site, opening up a pasture, or cutting a firebreak before fire season — we clear exactly what needs to go.",
  body=[("Selective or full clearing",
         ["Not every lot needs to be scraped. We can take out just the trees in the building footprint, thin crowded stands so the best trees thrive, or clear everything for a fresh start.",
          "For fire season, we limb up trees, take out ladder fuels and brush, and open space around the house so a ground fire has less to climb."])],
  ticks=["Selective clearing or full clear", "Brush and understory removal", "Defensible space and fuel reduction", "Building-site and driveway clearing", "Pairs with stump grinding for a clean site"],
  faqs=[("Can you keep the best trees?", "Yes. Selective clearing is often the better choice — we'll walk the lot with you and mark what stays."),
        ("What happens to all the material?", "Brush is chipped, and logs can be hauled off or cut to firewood length and left for you.")]),
 dict(slug="storm-damage-cleanup", k="storm", name="Storm & Emergency", form="Storm & Emergency", img="removal",
  short="Downed trees and hanging limbs cleared fast after wind and ice.",
  title="Storm Damage & Emergency Tree Service in the Gorge | Stretch Tree Service",
  desc="Tree down after a storm? Stretch Tree Service clears downed trees and hanging limbs from homes, cars, fences and driveways in Hood River and the Columbia River Gorge. Call (541) 399-4222.",
  h1="Storm damage & emergency tree service",
  lead="When wind or ice drops a tree on your house, car, or driveway, we get out fast to make it safe and clean it up.",
  body=[("After a storm",
         ["Keep people and pets away from hanging limbs and anything under strain — a bent trunk or limb can spring back hard when it's released. Take photos of the damage for your insurance, then call or text us at (541) 399-4222.",
          "We cut the tree off the house, car or fence, clear the mess, and take down anything else that's now a hazard — often the same day."])],
  ticks=["Fast response to downed and hanging trees", "Trees on roofs, fences, sheds and vehicles", "Hazard check on what's still standing", "Full cleanup and haul-off", "Photos and documentation for insurance claims"],
  faqs=[("Do you take emergency calls?", "Yes — storm damage is call anytime. Call or text (541) 399-4222 with a photo for the fastest response."),
        ("Will insurance cover the cleanup?", "Often, when a tree damages a covered structure — but it depends on your policy. We'll document the job with photos and a written invoice for your claim.")]),
]
SVC_BY = {s["k"]: s for s in SERVICES}

# ---------------------------------------------------------------- areas
AREAS = [
 dict(slug="hood-river", name="Hood River, OR", towns=TOWNS_OR, lic=f"Oregon CCB #{CCB}",
  title="Tree Service in Hood River, OR | Stretch Tree Service",
  desc=f"Local tree service in Hood River, Odell, Parkdale, Mosier, The Dalles and Cascade Locks. Tree removal, trimming, stump grinding and storm cleanup. Oregon CCB #{CCB}. Free estimates.",
  h1="Tree service in Hood River, Oregon",
  lead="Based in Hood River and working the Oregon side of the Gorge — from the Heights to the orchards in Odell and Parkdale, and east to Mosier and The Dalles.",
  body=["Gorge trees grow big and the wind hits hard. We handle tall Douglas firs over homes, pines and oaks on steep lots, and big hardwoods in tight in-town yards — climbing, rigging, and bringing in a crane when it's the safest way.",
        f"Stretch Tree Service is licensed and insured in Oregon (CCB #{CCB}). Estimates are free, and you work directly with Nick from the first call to the final cleanup."]),
 dict(slug="white-salmon-bingen", name="White Salmon & Bingen, WA", towns=TOWNS_WA, lic=f"Washington L&I #{LNI}",
  title="Tree Service in White Salmon & Bingen, WA | Stretch Tree Service",
  desc=f"Licensed tree service in White Salmon, Bingen, Underwood, Trout Lake, Lyle, Carson and Stevenson, WA. Tree removal, trimming, stump grinding and storm cleanup. WA L&I #{LNI}.",
  h1="Tree service in White Salmon & Bingen, Washington",
  lead="Across the bridge and up the hill — we work the Washington side of the Gorge from Stevenson and Carson to Underwood, Trout Lake and Lyle.",
  body=["From big firs on Underwood Mountain to oaks and pines on the dry east end, Washington-side properties come with steep ground and long driveways. We bring the climbing, rigging and grinding gear to handle it.",
        f"Stretch Tree Service is a registered contractor in Washington (L&I #{LNI}) as well as Oregon, so you're covered on either side of the river. Estimates are free."]),
]

# ---------------------------------------------------------------- page registry & links
PAGES = []  # (slug, title, desc)
def href(slug, depth):
    if PREVIEW:
        pre = "../" * depth
        return pre + ("index.html" if slug == "" else f"{slug}/index.html")
    return "/" if slug == "" else f"/{slug}/"
def asset(path, depth):
    return ("../" * depth if PREVIEW else "/") + path

def head(title, desc, slug, depth, ld):
    url = BASE + ("/" if slug == "" else f"/{slug}/")
    a = lambda p: asset(p, depth)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1a2a20">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Stretch Tree Service">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{a('favicon.png')}">
<link rel="apple-touch-icon" href="{a('apple-touch-icon.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Work+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a('styles.css')}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>'''

def nav(depth, active):
    h = lambda s: href(s, depth)
    on = lambda k: ' class="on"' if active == k else ''
    return f'''<header class="nav">
  <div class="wrap">
    <a class="logo" href="{h('')}"><img src="{asset('img/badge.png', depth)}" alt="" width="46" height="46"><span><i>Stretch</i><small>Tree Service</small></span></a>
    <nav class="links" id="links">
      <a href="{h('')}"{on('home')}>Home</a>
      <a href="{h('services')}"{on('services')}>Services</a>
      <a href="{h('contact')}"{on('contact')}>Contact</a>
      <a href="tel:{TEL}" class="mcall" style="display:none">Call {PHONE}</a>
    </nav>
    <div class="callbox">
      <a class="call" href="tel:{TEL}"><small>Call today</small><span>{PHONE}</span></a>
      <a class="btn" href="{h('contact')}">Request a Quote</a>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="links">☰</button>
    </div>
  </div>
</header>'''

def cta(depth):
    return f'''<section class="band cta"><div class="wrap">
  <div><h2>Get your free estimate</h2><p>Tell us about the job. We'll get back to you fast.</p></div>
  <div class="row"><a class="btn" href="{href('contact', depth)}">Request a Quote</a><a class="btn ghost" href="tel:{TEL}">{PHONE}</a></div>
</div></section>'''

def footer(depth):
    h = lambda s: href(s, depth)
    svc = "".join(f'<li><a href="{h(s["slug"])}">{e(s["name"])}</a></li>' for s in SERVICES)
    ar = "".join(f'<li><a href="{h(a["slug"])}">{e(a["name"])}</a></li>' for a in AREAS)
    return f'''<footer class="site-foot"><div class="wrap">
  <div class="cols">
    <div class="brand"><img src="{asset('img/badge.png', depth)}" alt="" width="64" height="64"><p>Stretch Tree Service — tree removal, trimming and stump grinding across the Columbia River Gorge. Owner-operated by Nick Stretch.</p></div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Areas</h4><ul>{ar}</ul></div>
    <div><h4>Contact</h4><ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="{h('contact')}">Request a quote</a></li><li><a href="{MAPS}" rel="noopener">Google reviews</a></li><li>Mon–Fri 7am–6pm</li></ul></div>
  </div>
  <div class="legal"><span>© {datetime.date.today().year} Stretch Tree Service · Licensed &amp; Insured · OR CCB #{CCB} · WA&nbsp;L&amp;I #{LNI}</span><span>Hood River · White Salmon · The Dalles · Columbia River Gorge</span></div>
</div></footer>'''

def page(slug, depth, active, title, desc, ld, main, show_cta=True, page_id=""):
    PAGES.append(slug)
    root = ("../" * depth) if PREVIEW else "/"
    attrs = f' data-root="{root}" data-page="{page_id or slug or "home"}"' + (' data-preview="1"' if PREVIEW else "")
    doc = (head(title, desc, slug, depth, ld) + f"\n<body{attrs}>\n<a class=\"skip\" href=\"#main\">Skip to content</a>\n" + nav(depth, active) + "\n<main id=\"main\" tabindex=\"-1\">\n" + main + "\n</main>\n"
           + (cta(depth) + "\n" if show_cta else "") + footer(depth) + f'\n<script src="{asset("site.js", depth)}"></script>\n</body>\n</html>\n')
    p = OUT / (slug if slug else "") / "index.html" if slug != "404" else OUT / "404.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(doc)

# ---------------------------------------------------------------- shared blocks
BIZ_ID = BASE + "/#business"
def biz_ld():
    return {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": BIZ_ID,
     "name": "Stretch Tree Service", "url": BASE + "/", "telephone": "+1-541-399-4222",
     "logo": BASE + "/img/logo.webp", "image": [BASE + "/og.jpg", BASE + "/img/owner.webp"],
     "description": "Licensed & insured tree removal, hazard trees, trimming, stump grinding, lot clearing and storm cleanup across the Columbia River Gorge.",
     "priceRange": "Free estimates",
     "founder": {"@type": "Person", "name": "Nick Stretch", "jobTitle": "Owner & operator"},
     "address": {"@type": "PostalAddress", "addressLocality": "Hood River", "addressRegion": "OR", "addressCountry": "US"},
     "areaServed": [{"@type": "City", "name": f"{t}, OR"} for t in TOWNS_OR] + [{"@type": "City", "name": f"{t}, WA"} for t in TOWNS_WA],
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"}],
     "sameAs": [MAPS],
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Tree services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{BASE}/{s['slug']}/"}} for s in SERVICES]},
     "identifier": [{"@type": "PropertyValue", "name": "Oregon CCB", "value": CCB}, {"@type": "PropertyValue", "name": "Washington L&I", "value": LNI}]}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def crumbs_html(items, depth):
    parts = [f'<a href="{href(s, depth)}">{e(n)}</a>' for n, s in items[:-1]] + [e(items[-1][0])]
    return '<p class="crumbs">' + " / ".join(parts) + "</p>"

def phero(kick, h1, lead, crumbs=None, buttons=True, depth=1, service=None):
    btn = ""
    if buttons:
        q = href("contact", depth) + (f"?service={service}" if service else "")
        btn = f'<div class="row"><a class="btn" href="{q}">Get a Free Quote</a><a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div>'
    return f'''<section class="band phero"><div class="wrap">
  {crumbs or f'<div class="kick" style="color:var(--wood-lt)">{e(kick)}</div>'}
  <h1>{e(h1)}</h1>
  <p>{e(lead)}</p>{btn}
</div></section>'''

def review_card(r):
    t, n, tag, _ = r
    return (f'<blockquote class="quote"><div class="stars" role="img" aria-label="5 out of 5 stars">★★★★★</div><p>“{e(t)}”</p>'
            f'<footer><cite>{e(n)}</cite><span>{e(tag)}</span></footer></blockquote>')

def reviews_block(tags=None, heading="What customers say", band_cls="band"):
    rs = [r for r in REVIEWS if not tags or r[3] & tags] or REVIEWS
    cards = "\n      ".join(review_card(r) for r in rs)
    return f'''<section class="{band_cls}"><div class="wrap">
    <div class="head"><div class="kick">Google reviews</div><h2>{e(heading)}</h2></div>
    <div class="carousel" data-carousel>
      <div class="track" tabindex="0" role="region" aria-label="Customer reviews — use arrow keys to scroll">
      {cards}
      </div>
      <div class="cnav"><button class="prev" type="button" aria-label="Previous reviews">←</button><div class="dots" aria-hidden="true"></div><button class="next" type="button" aria-label="Next reviews">→</button></div>
    </div>
    <div class="revlink row" style="justify-content:center"><a class="btn dark" href="{MAPS}" rel="noopener">See all reviews on Google</a><a class="btn" href="{REVIEW_URL}" rel="noopener">Leave a review</a></div>
  </div></section>'''

def faq_block(faqs, depth):
    def ans(a):
        a = e(a)
        return a.replace("See stump grinding.", f'See <a href="{href("stump-grinding", depth)}">stump grinding</a>.')
    items = "\n    ".join(f"<details><summary>{e(q)}</summary><p>{ans(a)}</p></details>" for q, a in faqs)
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return f'''<section class="band faq rev"><div class="wrap" style="max-width:860px">
    <div class="head"><div class="kick">Questions</div><h2>Good to know</h2></div>
    {items}
  </div></section>''', ld

def service_cards(depth, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude: continue
        out.append(f'<a class="card" href="{href(s["slug"], depth)}"><div class="ic">{icon(s["k"])}</div><h3>{e(s["name"])}</h3><p>{e(s["short"])}</p></a>')
    return "\n      ".join(out)

def more_links(depth, exclude):
    return "".join(f'<a href="{href(s["slug"], depth)}"><span class="ic">{icon(s["k"])}</span>{e(s["name"])}</a>' for s in SERVICES if s["slug"] != exclude)

def qbox(depth, service=None, label="Get a free estimate"):
    q = href("contact", depth) + (f"?service={service}" if service else "")
    return f'''<div class="qbox"><h3>{e(label)}</h3><p>Free, on-site, no pressure. Text a photo for the fastest answer.</p><a class="btn" href="{q}">Request a Quote</a><a class="tel" href="tel:{TEL}">{PHONE}</a></div>'''

STEPS = '''<section class="band"><div class="wrap">
    <div class="head"><div class="kick">How it works</div><h2>Simple from start to cleanup</h2></div>
    <div class="steps">
      <div class="step"><b>1</b><h3>Reach out</h3><p>Call, text, or send the quote form with a photo of the tree.</p></div>
      <div class="step"><b>2</b><h3>Free estimate</h3><p>We walk the job, talk options, and give you a firm price.</p></div>
      <div class="step"><b>3</b><h3>The work</h3><p>Scheduled at a time that suits you, with your property protected.</p></div>
      <div class="step"><b>4</b><h3>Full cleanup</h3><p>Brush hauled, wood cut to length if you want it, yard raked.</p></div>
    </div>
  </div></section>'''

# ================================================================= BUILD
if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree("static", OUT)

# ---- home
d = 0
home = f'''<section class="hero">
    <img src="{asset('img/hero.webp', d)}" alt="Stretch Tree Service climber with a chainsaw high in a limbed fir" width="1800" height="1025" fetchpriority="high">
    <div class="in">
      <div class="tag">Serving the Columbia River Gorge</div>
      <h1>Big trees,<br>handled right.</h1>
      <p>Licensed and insured tree removal, trimming, and stump grinding across Hood River and the Gorge. Free estimates, every time.</p>
      <div class="row"><a class="btn" href="{href('contact', d)}">Request a Free Quote</a><a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div>
    </div>
  </section>
  <div class="trust">
    <div><b>Licensed</b><span>&amp; insured in OR &amp; WA</span></div>
    <div><b>Free</b><span>estimates, always</span></div>
    <div><b>Local</b><span>owner-operated</span></div>
  </div>
  <section class="band"><div class="wrap">
    <div class="head"><div class="kick">What we do</div><h2>Services</h2></div>
    <div class="grid3">
      {service_cards(d)}
    </div>
  </div></section>
  <section class="band rev"><div class="wrap owner">
    <img src="{asset('img/owner.webp', d)}" alt="Nick Stretch, owner of Stretch Tree Service, in climbing gear beside the company trailer" width="900" height="1037" loading="lazy">
    <div>
      <div class="kick">Meet Nick Stretch — Owner &amp; Operator</div>
      <h2>The guy you call is the guy on the job.</h2>
      <p>Stretch Tree Service is a locally owned, owner-operated tree service serving the Columbia River Gorge. From your first phone call to the final cleanup, you work directly with Nick.</p>
      <p>Nick personally handles every estimate and oversees every job, ensuring clear communication, reliable service, and quality workmanship from start to finish.</p>
      <p>Licensed and insured in Oregon and Washington, Stretch Tree Service is equipped to handle everything from routine tree trimming to complex removals. With professional equipment, advanced rigging techniques, and experience working in tight spaces, we take pride in getting the job done safely and efficiently.</p>
      <div class="row"><a class="btn" href="{href('contact', d)}">Request a Free Quote</a></div>
    </div>
  </div></section>
  {reviews_block()}
  <section class="band rev"><div class="wrap">
    <div class="head"><div class="kick">Recent work</div><h2>Out in the Gorge</h2></div>
    <div class="grid3">
      <figure class="shot"><img src="{asset('img/removal.webp', d)}" alt="Large log section lifted by crane over a backyard" width="900" height="1060" loading="lazy"><figcaption>Crane-assisted removal</figcaption></figure>
      <figure class="shot"><img src="{asset('img/sectional.webp', d)}" alt="Climber taking down a tall fir in sections" width="900" height="1084" loading="lazy"><figcaption>Sectional fir takedown</figcaption></figure>
      <figure class="shot"><img src="{asset('img/stump.webp', d)}" alt="Stump grinder working beside a shed with Gorge hills behind" width="900" height="967" loading="lazy"><figcaption>Stump grinding</figcaption></figure>
    </div>
  </div></section>
  <section class="band"><div class="wrap">
    <div class="head"><div class="kick">Where we work</div><h2>Both sides of the river</h2></div>
    <div class="more" style="max-width:720px;margin:0 auto">{''.join(f'<a href="{href(a["slug"], d)}">{e(a["name"])} →</a>' for a in AREAS)}</div>
  </div></section>'''
page("", 0, "home", "Stretch Tree Service | Tree Removal & Trimming in Hood River & the Columbia River Gorge",
     "Licensed & insured tree removal, hazard trees, trimming, stump grinding, lot clearing and storm cleanup in Hood River, White Salmon, The Dalles and across the Columbia River Gorge. Free estimates — call (541) 399-4222.",
     biz_ld(), home, page_id="home")

# ---- services overview
d = 1
faq_html, faq_ld = faq_block([
    ("Are estimates really free?", "Yes. We come out, look at the job, and give you a written price. No charge and no pressure."),
    ("Are you licensed and insured?", f"Yes — fully licensed and insured, Oregon CCB #{CCB} and Washington L&I #{LNI}. Proof of insurance is available on request before any work starts."),
    ("What happens to the wood?", "Your call. We can haul everything away, leave rounds cut to firewood length, or leave chips for mulch."),
    ("Where do you work?", "Hood River, White Salmon, The Dalles, Underwood, Trout Lake, Odell, Parkdale, Bingen, Lyle, Mosier, Carson, Stevenson, and Cascade Locks — both sides of the Columbia River Gorge. Further out? Ask."),
], d)
main = phero("Services", "Tree work for Gorge properties", "From one leaning fir over the house to clearing a whole lot. Every job starts with a free, on-site estimate and a straight answer.",
             crumbs_html([("Home", ""), ("Services", "")], d), depth=d) + f'''
  <section class="band"><div class="wrap">
    <div class="grid3">
      {service_cards(d)}
    </div>
  </div></section>
  {STEPS}
  {reviews_block(band_cls="band rev")}
  {faq_html.replace('band faq rev', 'band faq')}'''
page("services", d, "services", "Tree Services in Hood River & the Columbia River Gorge | Stretch Tree Service",
     "Tree removal, hazard trees, trimming, stump grinding, lot clearing and storm cleanup across Hood River, White Salmon and the Columbia River Gorge. Licensed in OR & WA. Free estimates.",
     {"@context": "https://schema.org", "@graph": [crumbs_ld([("Home", "/"), ("Services", "/services/")]), faq_ld]}, main)

# ---- each service
for s in SERVICES:
    d = 1
    blocks = []
    for h2, paras in s["body"]:
        blocks.append(f"<h2>{e(h2)}</h2>")
        if paras is None and s.get("signs"):
            blocks.append('<ul class="ticks">' + "".join(f"<li>{e(x)}</li>" for x in s["signs"]) + "</ul>")
        else:
            blocks += [f"<p>{e(p)}</p>" for p in paras]
    blocks.append("<h2>What's included</h2>")
    blocks.append('<ul class="ticks">' + "".join(f"<li>{e(x)}</li>" for x in s["ticks"]) + "</ul>")
    blocks.append(f'<p style="margin-top:18px">Serving <a href="{href("hood-river", d)}">Hood River</a>, <a href="{href("white-salmon-bingen", d)}">White Salmon &amp; Bingen</a>, The Dalles and the rest of the Columbia River Gorge.</p>')
    faq_html, faq_ld = faq_block(s["faqs"], d)
    img = s["img"]
    main = phero("Services", s["h1"], s["lead"], crumbs_html([("Home", ""), ("Services", "services"), (s["name"], "")], d), depth=d, service=s["slug"]) + f'''
  <section class="band"><div class="wrap split">
    <div class="prose">
      {chr(10).join('      ' + b for b in blocks).strip()}
    </div>
    <div class="aside">
      <img class="photo" src="{asset(f'img/{img}.webp', d)}" alt="{e(s['name'])} by Stretch Tree Service in the Columbia River Gorge" loading="lazy">
      {qbox(d, s['slug'])}
    </div>
  </div></section>
  {reviews_block({s['k']} | ({'removal'} if s['k'] in ('stump', 'lot') else set()), band_cls="band rev")}
  {faq_html.replace('band faq rev', 'band faq')}
  <section class="band rev"><div class="wrap">
    <div class="head"><div class="kick">More services</div><h2>Other ways we can help</h2></div>
    <div class="more">{more_links(d, s['slug'])}</div>
  </div></section>'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": s["name"], "serviceType": s["name"], "url": f"{BASE}/{s['slug']}/", "description": s["desc"],
         "provider": {"@id": BIZ_ID, "@type": "HomeAndConstructionBusiness", "name": "Stretch Tree Service", "telephone": "+1-541-399-4222", "url": BASE + "/"},
         "areaServed": [{"@type": "City", "name": f"{t}, OR"} for t in TOWNS_OR] + [{"@type": "City", "name": f"{t}, WA"} for t in TOWNS_WA]},
        crumbs_ld([("Home", "/"), ("Services", "/services/"), (s["name"], f"/{s['slug']}/")]), faq_ld]}
    page(s["slug"], d, "services", s["title"], s["desc"], ld, main)

# ---- areas
for a in AREAS:
    d = 1
    towns = "".join(f"<li>{e(t)}</li>" for t in a["towns"])
    main = phero("Service area", a["h1"], a["lead"], crumbs_html([("Home", ""), (a["name"], "")], d), depth=d) + f'''
  <section class="band"><div class="wrap split">
    <div class="prose">
      <h2>Towns we serve</h2>
      <ul class="towns">{towns}</ul>
      {''.join(f'<p>{e(p)}</p>' for p in a['body'])}
      <h2>Services in {e(a['name'].split(',')[0])}</h2>
      <div class="more">{more_links(d, None)}</div>
    </div>
    <div class="aside">
      <img class="photo" src="{asset('img/owner.webp', d)}" alt="Nick Stretch of Stretch Tree Service" loading="lazy">
      {qbox(d)}
    </div>
  </div></section>
  {reviews_block(band_cls="band rev")}'''
    ld = {"@context": "https://schema.org", "@graph": [
        {**{k: v for k, v in biz_ld().items() if k != "@context"},
         "areaServed": [{"@type": "City", "name": f"{t}, {'OR' if a['slug'] == 'hood-river' else 'WA'}"} for t in a["towns"]]},
        crumbs_ld([("Home", "/"), (a["name"], f"/{a['slug']}/")])]}
    page(a["slug"], d, "", a["title"], a["desc"], ld, main)

# ---- contact
d = 1
form_checks = "".join(f'<label><input type="checkbox" name="services" value="{e(s["form"])}" data-slug="{s["slug"]}">{e(s["form"])}</label>' for s in SERVICES)
form_towns = "".join(f"<option>{e(t)}</option>" for t in FORM_TOWNS)
area_li = "".join(f"<li>{e(t)}</li>" for t in FORM_TOWNS)
main = phero("Contact", "Get your free estimate", "Tell us about the job. We'll get back to you fast — usually the same day.",
             crumbs_html([("Home", ""), ("Contact", "")], d), buttons=False, depth=d) + f'''
  <section class="band"><div class="wrap ctgrid">
    <div id="formWrap">
      <form id="quote" name="quote" method="POST" action="/" data-netlify="true" netlify-honeypot="company" enctype="multipart/form-data" novalidate>
        <input type="hidden" name="form-name" value="quote">
        <p hidden><label>Leave this empty <input name="company"></label></p>
        <h2>Request a quote</h2>
        <p class="sub">Fields marked <em>*</em> are required.</p>
        <div class="f2">
          <div class="fld"><label for="q-name">Name <em>*</em></label><input id="q-name" name="name" autocomplete="name" required minlength="2" maxlength="60" spellcheck="false"><span class="err" aria-live="polite"></span></div>
          <div class="fld"><label for="q-phone">Phone <em>*</em></label><input id="q-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" required minlength="14" maxlength="14" placeholder="(541) 555-0123"><span class="err" aria-live="polite"></span></div>
        </div>
        <div class="f2">
          <div class="fld"><label for="q-email">Email</label><input id="q-email" name="email" type="email" inputmode="email" autocomplete="email" maxlength="100" spellcheck="false"><span class="err" aria-live="polite"></span></div>
          <div class="fld"><label for="q-town">Town <em>*</em></label>
            <select id="q-town" name="town" required><option value="">Choose…</option>{form_towns}<option>Other</option></select><span class="err" aria-live="polite"></span></div>
        </div>
        <div class="fld"><label>What do you need?</label><div class="checks" id="q-svc">{form_checks}</div></div>
        <div class="fld"><label for="q-msg">About the job <em>*</em></label><textarea id="q-msg" name="message" placeholder="Size and type of tree, how close to the house, access for equipment…" required minlength="10" maxlength="1500"></textarea><span class="err" aria-live="polite"></span><span class="count" id="q-count">0 / 1500</span></div>
        <div class="fld"><label for="q-photo">Photo (optional, under 8 MB)</label><input id="q-photo" name="photo" type="file" accept="image/jpeg,image/png,image/webp,image/heic,image/heif,.jpg,.jpeg,.png,.webp,.heic,.heif" style="padding:10px"><span class="err" aria-live="polite"></span></div>
        <button class="btn" id="q-send" type="submit" style="width:100%">Send Quote Request</button>
        <p class="formnote">Prefer to talk? Call {PHONE}.</p>
      </form>
    </div>
    <aside class="side">
      <img src="{asset('img/logo.webp', d)}" alt="Stretch Tree Service logo" width="640" height="679" style="width:min(100%,300px);height:auto;margin:0 auto;display:block;background:var(--forest);padding:18px;box-sizing:border-box">
      <div class="box"><h3>Call or text</h3><a class="ph" href="tel:{TEL}">{PHONE}</a><p style="margin-top:8px">Send a photo by text for the fastest answer.</p><p style="margin-top:14px;font-size:14px">Licensed &amp; insured<br>OR CCB #{CCB}<br>WA&nbsp;L&amp;I #{LNI}</p></div>
      <div class="box"><h3>Hours</h3><p>Mon–Fri · 7am – 6pm<br>Sat · by appointment<br>Storm damage · call anytime</p></div>
      <div class="box"><h3>Service area</h3><ul class="area">{area_li}</ul></div>
    </aside>
  </div></section>'''
page("contact", d, "contact", "Contact & Free Estimates | Stretch Tree Service — Hood River, OR",
     f"Request a free tree service estimate in Hood River, White Salmon and the Columbia River Gorge. Call or text {PHONE} or send the quote form with a photo.",
     {"@context": "https://schema.org", "@graph": [crumbs_ld([("Home", "/"), ("Contact", "/contact/")])]}, main, show_cta=False)

# ---- 404
d = 0 if not PREVIEW else 0
main = phero("Page not found", "That page fell over", "The page you're looking for isn't here. Try the links below, or call us.", depth=0, buttons=False) + f'''
  <section class="band"><div class="wrap"><div class="more">{more_links(0, None)}</div></div></section>'''
page("404", 0, "", "Page not found | Stretch Tree Service", "Page not found.", {"@context": "https://schema.org"}, main)
PAGES.remove("404")

# ---- robots + sitemap
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
urls = "\n".join(f"  <url><loc>{BASE}{'/' if s == '' else '/' + s + '/'}</loc><lastmod>{TODAY}</lastmod></url>" for s in PAGES)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
print(f"built {len(PAGES)} pages -> {OUT}" + (" (preview)" if PREVIEW else ""))
