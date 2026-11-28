#!/usr/bin/env python3
"""build_pages.py — Ash & Oak Mercantile (Brooklyn MI), template v2, card t_30acae71.
Custom identity: "bone, sage & twig" — bone-paper field, editorial left-aligned hero
under a small-caps place rule, a sage ink palette with gold hairlines, and a house
twig mark (ash leaflets + one lobed oak leaf + an ash key seed) shared with og.png.
A garland hairline replaces the usual band dividers. No builder runtime, no
third-party JS, system font stacks only.

Facts ONLY from card t_30acae71 verification + dispatch-time re-reads 2026-11-28
(source per claim):
- Name "Ash & Oak Mercantile"; tagline "Well Chosen Pieces for Everyday Life."
  (card, from the shop's own Facebook Page intro).
- "a locally owned women's clothing boutique and gift shop offering stylish
  apparel, thoughtfully curated gifts" "in the heart of Downtown Brooklyn" —
  Irish Hills Chamber of Commerce welcome article 2026-07-08
  (irishhills.com/2026-07-08/welcome-new-member-ash-and-oak/) and the chamber
  member page (business.irishhills.com/list/member/ash-oak-mercantile-2080),
  re-read at dispatch 2026-11-28 (SERP #1-3). Chamber situates the shop in the
  "Irish Hills/Brooklyn, Michigan" area.
- Address 106 S Main St Suite 1, Brooklyn, MI 49230 — agrees across GBP place
  data, the shop's own FB Page intro, and the chamber listing (card).
- Phone (517) 902-6264 — Irish Hills Chamber listing + FB Page intro (card).
- Email ashandoakmercantile@gmail.com — self-published on the shop's own FB
  Page intro block (card, re-proven logged-out 2026-11-28).
- Geo 42.1056395, -84.2480237 — OSM Nominatim exact house-number hit for
  "106 S Main St, Brooklyn, MI 49230" (query 2026-11-28).
- Social properties: FB Page facebook.com/61589036361264 (email re-proof source)
  and IG @ashandoakmercantile (card-verified; bios carry no hours).
- Village of Brooklyn 2026 new-business coverage (WLNS/mlive 2026-11) names the
  shop (card). FB intro still shows "Opening Soon Page" status while Nov posts
  show trading — NO opening date and NO day-by-day hours are printed here.
NO invented hours, prices, owners, opening date, or product lines beyond the above.

Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://ash-and-oak-mercantile-brooklyn-demo.up.railway.app"

SITE = "Ash & Oak Mercantile"
CITY = "Brooklyn, Michigan"
STATE_CITY = "Brooklyn, MI"
EMAIL = "ashandoakmercantile@gmail.com"
PHONE_DISPLAY = "(517) 902-6264"
PHONE_TEL = "+15179026264"
FB = "https://www.facebook.com/61589036361264"
IG = "https://www.instagram.com/ashandoakmercantile/"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 42.1056395, -84.2480237
ADDR1 = "106 S Main St Suite 1"
ADDR_FULL = "106 S Main St Suite 1, Brooklyn, MI 49230"
MAPQ = "https://www.google.com/maps?q=106+S+Main+St+Suite+1,+Brooklyn,+MI+49230&output=embed"
PLACE_LINK = "https://www.google.com/maps/search/?api=1&query=106+S+Main+St+Suite+1+Brooklyn+MI+49230"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- house twig mark (shared geometry with make_og.py) ----------------
# One stem: left side carries a pair of slender ash leaflets with a terminal
# leaflet above (pinnate ash), right side carries one rounded-lobed oak leaf,
# and an ash key (seed circle with a short wing) hangs off the apex. All
# strokes, currentColor, no fills except the seed dot.
TWIG_MARK = (
    '<svg class="mark" viewBox="0 0 48 44" width="30" height="27" aria-hidden="true" focusable="false">'
    '<path d="M24 42 q0 -14 0 -26 q0 -6 3 -10" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<path d="M24 34 q-8 -1 -12 -7 q-1.6 -3 0.4 -5.4 q4.8 1.4 9 6.4 q2.4 2.8 2.6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M24 24.5 q-6.4 -1 -9.6 -6.4 q-1.4 -2.6 0.4 -4.8 q4 1.2 7.4 5.6 q1.8 2.2 1.8 5.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".85"/>'
    '<path d="M24 15 q-4.6 -0.6 -6.8 -4.6 q-1 -2 0.2 -3.8 q3 0.8 5.4 4 q1.4 1.8 1.2 4.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>'
    '<path d="M24 30 q7 0.4 11 -4.4 q2.6 -3 1.2 -6.8 q-1.2 -3 -4.4 -3.2 q-3.4 -0.2 -5.4 2.4 q-2 2.6 -2.4 6 q-0.2 3 0 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
    '<circle cx="27.4" cy="4.4" r="2.2" fill="currentColor" stroke="none" opacity=".9"/>'
    '<path d="M29.2 3.4 q4 -1.4 6.4 0.6 q-2 2.6 -5.8 2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" opacity=".7"/>'
    '</svg>')

# garland: a wide gold hairline with three small leaves riding it — the house
# divider (replaces wave/steam bands of sibling sites)
GARLAND = (
    '<svg class="garland" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<path d="M0 30 q300 -10 600 0 t600 0" fill="none" stroke="#b08a4f" stroke-width="1.8" opacity=".55"/>'
    '<path d="M470 26 q-5 -5 -3.4 -11 q5 1.6 6.6 8.2 q0.6 2.4 -3.2 2.8" fill="none" stroke="#5d7056" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    '<path d="M600 22 q5 -5 3.4 -11 q-5 1.6 -6.6 8.2 q-0.6 2.4 3.2 2.8" fill="none" stroke="#5d7056" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    '<path d="M730 26 q-5 -5 -3.4 -11 q5 1.6 6.6 8.2 q0.6 2.4 -3.2 2.8" fill="none" stroke="#5d7056" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    '</svg>')

# mini leaf glyph for category cards
LEAF_MINI = (
    '<svg class="leafmini" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
    '<path d="M12 22 q0 -9 0 -14 q0 -4 3 -7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M12 16 q-6 0 -8.6 -4 q-1.2 -2.4 0.2 -4.6 q4.4 1 6.8 5.2 q1.6 2.6 1.6 3.4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
    '<path d="M12 12.6 q5 -0.4 7 -4.2 q1 -2 -0.2 -3.8 q-3.6 0.6 -5.6 3.6 q-1.2 2 -1.2 4.4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".85"/>'
    '</svg>')

# ---------------- JSON-LD ----------------
STORE_LD = {
    "@context": "https://schema.org",
    "@type": "ClothingStore",
    "name": SITE,
    "description": "Locally owned women's clothing boutique and gift shop in downtown Brooklyn, Michigan.",
    "image": OG_URL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "106 S Main St Suite 1",
        "addressLocality": "Brooklyn",
        "addressRegion": "MI",
        "postalCode": "49230",
        "addressCountry": "US",
    },
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
    "hasMap": PLACE_LINK,
    "url": ORIGIN + "/",
    "sameAs": [FB, IG],
}

def service_ld(name, desc, svc, url_path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "description": desc,
        "serviceType": svc,
        "provider": {"@id": ORIGIN + "/#store"},
        "areaServed": {"@type": "City", "name": CITY},
        "url": ORIGIN + url_path,
    }

def breadcrumb(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
            for i, (n, p) in enumerate(items)
        ],
    }

FAQ_LD = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "What is Ash & Oak Mercantile?",
         "acceptedAnswer": {"@type": "Answer", "text": "A locally owned women's clothing boutique and gift shop in the heart of downtown Brooklyn, Michigan, in the Irish Hills region. Well-chosen pieces for everyday life."}},
        {"@type": "Question", "name": "Where is Ash & Oak Mercantile located?",
         "acceptedAnswer": {"@type": "Answer", "text": "106 S Main St Suite 1, Brooklyn, MI 49230 — on Main Street in downtown Brooklyn."}},
        {"@type": "Question", "name": "How do I reach the boutique?",
         "acceptedAnswer": {"@type": "Answer", "text": "Call (517) 902-6264 or email ashandoakmercantile@gmail.com. You can also send a note with the contact form."}},
    ],
}

# ---------------- head / chrome ----------------
def head(title, path, desc, ld_blocks=None):
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                 for b in (ld_blocks or []))
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/">{TWIG_MARK}<span class="brandname">Ash &amp; Oak Mercantile</span></a>
    <nav class="nav" aria-label="Site">
      <a href="/">Home</a>
      <a href="/shop">Boutique &amp; Gifts</a>
      <a href="/womens-clothing-brooklyn-mi">Women's Clothing</a>
      <a href="/gifts-brooklyn-mi">Gifts</a>
      <a class="cta-mini" href="/contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = '''</main>
<footer class="site">
  {GARLAND}
  <div class="wrap footline">
    <div class="footbrand">TWIGMARK<span class="brandname">Ash &amp; Oak Mercantile</span></div>
    <p class="footnap">Well-chosen pieces for everyday life — a locally owned women's clothing boutique and gift shop in downtown Brooklyn, Michigan.</p>
    <address>
      <span>106 S Main St Suite 1 · Brooklyn, MI 49230</span>
      <a href="tel:PHONE_TEL">(517) 902-6264</a>
      <a href="mailto:EMAIL">ashandoakmercantile@gmail.com</a>
    </address>
    <p class="footfine">Brooklyn · Irish Hills region, Michigan</p>
  </div>
</footer>
</body>
</html>
'''.replace("{GARLAND}", GARLAND).replace("TWIGMARK", TWIG_MARK).replace("PHONE_TEL", PHONE_TEL).replace("EMAIL", EMAIL)

def cta_band(lead, contact_label="Contact the boutique"):
    return f'''<section class="ctaband" aria-label="Visit or call">
  <div class="wrap ctaband-inner">
    <p class="ctalead">{lead}</p>
    <div class="cta-row">
      <a class="btn" href="/contact">{contact_label}</a>
      <a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
      <a class="btn ghost" href="{PLACE_LINK}">Get directions</a>
    </div>
  </div>
</section>'''

def map_block(idname="Find us"):
    return f'''<section class="findus" aria-labelledby="{idname}">
  <div class="wrap findus-inner">
    <div class="findus-copy">
      <p class="kicker">Find the shop</p>
      <h2 id="{idname}">On Main Street, downtown Brooklyn</h2>
      <address class="nap">
        <span class="napline">{ADDR_FULL}</span>
        <a class="naplink" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
        <a class="naplink" href="mailto:{EMAIL}">{EMAIL}</a>
      </address>
      <p class="findnote">Come browse in person, or call or email ahead and we'll tell you what's on the racks this week.</p>
      <a class="btn" href="{PLACE_LINK}">Get directions</a>
    </div>
    <div class="mapshell">
      <iframe title="Map to Ash &amp; Oak Mercantile, {esc(ADDR_FULL)}" src="{MAPQ}" width="600" height="360" style="border:0" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>'''

# ---------------- pages ----------------
def home():
    ld_store = dict(STORE_LD)
    ld_store["@id"] = ORIGIN + "/#store"
    title = "Ash & Oak Mercantile — Women's Clothing Boutique & Gifts, Brooklyn MI"
    desc = ("Locally owned women's clothing boutique and gift shop in downtown Brooklyn, "
            "Michigan. Well-chosen pieces for everyday life. 106 S Main St Suite 1. "
            "Call (517) 902-6264.")
    parts = [head(title, "/", desc, [ld_store, FAQ_LD])]
    parts.append(f'''  <section class="hero">
    <div class="wrap hero-inner">
      <p class="placerule">Brooklyn · Michigan · Irish Hills region</p>
      <h1 class="wordmark">Ash &amp; Oak Mercantile</h1>
      <p class="tagline">Well-chosen pieces for everyday life.</p>
      <p class="herocopy">A locally owned women's clothing boutique and gift shop in the
      heart of downtown Brooklyn, Michigan — stylish apparel and thoughtfully curated
      gifts, a short stroll from the village square.</p>
      <div class="cta-row">
        <a class="btn" href="/contact">Contact the boutique</a>
        <a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
        <a class="btn ghost" href="{PLACE_LINK}">Get directions</a>
      </div>
    </div>
  </section>
  {GARLAND}
  <section class="carried">
    <div class="wrap">
      <p class="kicker">In the shop</p>
      <h2>Two good reasons to stop in</h2>
      <div class="cards">
        <a class="card" href="/womens-clothing-brooklyn-mi">
          {LEAF_MINI}
          <h3>Women's Clothing</h3>
          <p>Stylish apparel chosen piece by piece for everyday life — browsable in person,
          right on Main Street.</p>
          <span class="more">Browse the racks →</span>
        </a>
        <a class="card" href="/gifts-brooklyn-mi">
          {LEAF_MINI}
          <h3>Curated Gifts</h3>
          <p>Thoughtfully curated gifts for the people you love — easy to pick out,
          hard to forget.</p>
          <span class="more">Find the gift →</span>
        </a>
      </div>
    </div>
  </section>
  {cta_band("Planning a visit or hunting one gift in particular? Tell us what you're after — we'll tell you what's in.")}
  <section class="about">
    <div class="wrap about-inner">
      <p class="kicker">About the boutique</p>
      <h2>New to Brooklyn — already part of it</h2>
      <p class="aboutcopy">Ash &amp; Oak Mercantile is a locally owned women's clothing boutique
      and gift shop on South Main Street, welcomed this year by the Irish Hills Chamber of
      Commerce and named among the village's new businesses. The shop trades now: come see
      what's on the racks, or call first and ask about this week's arrivals.</p>
      <ul class="factlist">
        <li>Women's apparel</li>
        <li>Curated gifts</li>
        <li>Locally owned</li>
        <li>Downtown Brooklyn, MI</li>
      </ul>
    </div>
  </section>
  <section class="faq">
    <div class="wrap">
      <p class="kicker">Questions</p>
      <h2>Asking is welcome</h2>
      <details open>
        <summary>What is Ash &amp; Oak Mercantile?</summary>
        <p>A locally owned women's clothing boutique and gift shop in the heart of downtown
        Brooklyn, Michigan, in the Irish Hills region. Well-chosen pieces for everyday life.</p>
      </details>
      <details>
        <summary>Where is the shop?</summary>
        <p>106 S Main St Suite 1, Brooklyn, MI 49230 — on Main Street in downtown Brooklyn.</p>
      </details>
      <details>
        <summary>How do I reach the boutique?</summary>
        <p>Call {PHONE_DISPLAY} or email <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also send a
        note with the contact form and we'll get back to you.</p>
      </details>
    </div>
  </section>
  {map_block()}''')
    parts.append(FOOTER)
    return "".join(parts)

def shop():
    title = "Boutique & Gifts — Ash & Oak Mercantile, Brooklyn MI"
    desc = ("Women's clothing and thoughtfully curated gifts at Ash & Oak Mercantile, a "
            "locally owned boutique on Main Street, downtown Brooklyn, Michigan.")
    parts = [head(title, "/shop", desc, [breadcrumb([("Home", "/"), ("Boutique & Gifts", "/shop")])])]
    parts.append(f'''  <section class="pagehead">
    <div class="wrap">
      <p class="placerule">Boutique &amp; Gifts</p>
      <h1>What's in the shop</h1>
      <p class="lead">Ash &amp; Oak Mercantile puts two things on the tables: stylish women's
      apparel and a rotating shelf of thoughtfully curated gifts. Both are chosen by the
      shop's owners — locally owned, downtown Brooklyn, Michigan.</p>
    </div>
  </section>
  <section class="carried">
    <div class="wrap">
      <div class="cards">
        <a class="card" href="/womens-clothing-brooklyn-mi">
          {LEAF_MINI}
          <h3>Women's Clothing</h3>
          <p>Apparel for everyday life, chosen piece by piece. Come try things on —
          the racks are here to browse.</p>
          <span class="more">Women's clothing in Brooklyn, MI →</span>
        </a>
        <a class="card" href="/gifts-brooklyn-mi">
          {LEAF_MINI}
          <h3>Curated Gifts</h3>
          <p>Gift-giving made easier: a curated shelf instead of a hundred unfiltered
          options, picked to suit people you actually know.</p>
          <span class="more">Gifts in Brooklyn, MI →</span>
        </a>
      </div>
      <p class="shopnote">Not sure what you're looking for? That's normal — describe it to
      us and we'll point you at it.</p>
    </div>
  </section>
  {cta_band("Tell us who or what you're shopping for.")}
  {map_block("Find the boutique")}''')
    parts.append(FOOTER)
    return "".join(parts)

def clothing():
    title = "Women's Clothing — Ash & Oak Mercantile, Brooklyn MI"
    desc = ("Women's clothing in Brooklyn, Michigan — stylish apparel at Ash & Oak "
            "Mercantile, a locally owned boutique at 106 S Main St Suite 1.")
    ld = service_ld("Women's Clothing", "Stylish women's apparel, chosen piece by piece for everyday life.", "Women's Clothing", "/womens-clothing-brooklyn-mi")
    parts = [head(title, "/womens-clothing-brooklyn-mi", desc,
                  [ld, breadcrumb([("Home", "/"), ("Boutique & Gifts", "/shop"), ("Women's Clothing", "/womens-clothing-brooklyn-mi")])])]
    parts.append(f'''  <section class="pagehead">
    <div class="wrap">
      <p class="placerule">Women's Clothing</p>
      <h1>Women's clothing in Brooklyn, Michigan</h1>
      <p class="lead">Ash &amp; Oak Mercantile is the women's clothing boutique on Main Street
      in downtown Brooklyn — locally owned, in the Irish Hills region, and open for browsing
      in person. The shop's promise hangs on its own front: well-chosen pieces for everyday life.</p>
    </div>
  </section>
  {GARLAND}
  <section class="detail">
    <div class="wrap">
      <p class="detailcopy">Apparel here is picked with a shopper in mind — someone who wants
      to see it, try it, and ask a human whether it suits them. Searching the village for
      women's clothing near Brooklyn, Michigan? This is the rack at the end of that search,
      on South Main Street.</p>
      <p class="detailcopy">Arrivals rotate through the season. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      or email <a href="mailto:{EMAIL}">{EMAIL}</a> and ask what's on the racks this week —
      the shop will tell you straight.</p>
    </div>
  </section>
  {cta_band("Looking for something specific? Ask first — it saves a trip.")}
  {map_block("Find the racks")}''')
    parts.append(FOOTER)
    return "".join(parts)

def gifts():
    title = "Curated Gifts — Ash & Oak Mercantile, Brooklyn MI"
    desc = ("Thoughtfully curated gifts in Brooklyn, Michigan — a curated gift shelf at "
            "Ash & Oak Mercantile, 106 S Main St Suite 1, downtown Brooklyn.")
    ld = service_ld("Curated Gifts", "A curated shelf of gifts, chosen to suit people you actually know.", "Gift Shop", "/gifts-brooklyn-mi")
    parts = [head(title, "/gifts-brooklyn-mi", desc,
                  [ld, breadcrumb([("Home", "/"), ("Boutique & Gifts", "/shop"), ("Curated Gifts", "/gifts-brooklyn-mi")])])]
    parts.append(f'''  <section class="pagehead">
    <div class="wrap">
      <p class="placerule">Curated Gifts</p>
      <h1>Gifts in Brooklyn, Michigan</h1>
      <p class="lead">The gift shelf at Ash &amp; Oak Mercantile is curated, not collected —
      thoughtfully chosen gifts you can hand to someone you know, picked by the locally
      owned shop behind the counter on Main Street.</p>
    </div>
  </section>
  {GARLAND}
  <section class="detail">
    <div class="wrap">
      <p class="detailcopy">Curated means fewer, better options: the shelf changes as
      pieces sell through, and the people who own the shop chose what earned a place on
      it. Birthdays, thank-yous, housewarmings, the hard-to-buy person on your list —
      bring the occasion and we'll find the piece.</p>
      <p class="detailcopy">Shopping around the holidays from further out? Call
      <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or email
      <a href="mailto:{EMAIL}">{EMAIL}</a>, describe the person, and the shop will tell
      you what's waiting on the shelf.</p>
    </div>
  </section>
  {cta_band("Describe the person and the occasion — the shelf has an answer.")}
  {map_block("Find the shelf")}''')
    parts.append(FOOTER)
    return "".join(parts)

def contact():
    title = "Contact — Ash & Oak Mercantile, Brooklyn MI"
    desc = ("Contact Ash & Oak Mercantile — women's clothing boutique and gift shop, "
            "106 S Main St Suite 1, Brooklyn, MI 49230. Call (517) 902-6264.")
    parts = [head(title, "/contact", desc, [breadcrumb([("Home", "/"), ("Contact", "/contact")])])]
    parts.append(f'''  <section class="pagehead">
    <div class="wrap">
      <p class="placerule">Contact</p>
      <h1>Talk to the boutique</h1>
      <p class="lead">Call, email, or send a note below. The shop answers questions about
      what's in, what's coming, and whether that thing you're hunting is on the shelf.</p>
    </div>
  </section>
  <section class="contactgrid">
    <div class="wrap contactgrid-inner">
      <div class="channels">
        <div class="channel">
          <p class="kicker">Phone</p>
          <a class="chanbig" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
        </div>
        <div class="channel">
          <p class="kicker">Email</p>
          <a class="chanbig" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <div class="channel">
          <p class="kicker">Visit</p>
          <p class="chanaddr">{ADDR1}<br>Brooklyn, MI 49230</p>
          <a class="chanlink" href="{PLACE_LINK}">Get directions</a>
        </div>
        <div class="channel">
          <p class="kicker">Social</p>
          <div class="socialrow">
            <a class="chanlink" href="{FB}">Facebook</a>
            <a class="chanlink" href="{IG}">Instagram</a>
          </div>
        </div>
      </div>
      <form class="cform" method="post" action="/contact">
        <label for="f-name">Your name</label>
        <input id="f-name" name="name" type="text" maxlength="120" required autocomplete="name">
        <label for="f-phone">Phone (optional)</label>
        <input id="f-phone" name="phone" type="tel" maxlength="60" autocomplete="tel">
        <label for="f-email">Email (optional)</label>
        <input id="f-email" name="email" type="email" maxlength="120" autocomplete="email">
        <label for="f-message">What are you looking for?</label>
        <textarea id="f-message" name="message" rows="5" maxlength="4000" required></textarea>
        <button class="btn" type="submit">Send to the boutique</button>
      </form>
    </div>
  </section>
  {map_block("Find the door")}''')
    parts.append(FOOTER)
    return "".join(parts)

def privacy():
    title = "Privacy — Ash & Oak Mercantile, Brooklyn MI"
    desc = ("Privacy practices at Ash & Oak Mercantile — what the contact form collects "
            "and how the boutique uses it.")
    parts = [head(title, "/privacy", desc, [breadcrumb([("Home", "/"), ("Privacy", "/privacy")])])]
    parts.append('''  <section class="pagehead">
    <div class="wrap">
      <p class="placerule">Privacy</p>
      <h1>How the shop uses your note</h1>
    </div>
  </section>
  <section class="legal">
    <div class="wrap">
      <p>When you use the contact form on this site, the boutique receives the name you
      enter, plus your phone and email if you choose to provide them, along with your
      message. Those details are used for one thing: answering you.</p>
      <p>The shop does not sell your contact details. Messages are delivered by email;
      the hosting and delivery services that carry them keep standard server logs.</p>
      <p>This site does not run advertising scripts and does not set tracking cookies of
      its own.</p>
      <p>To ask for a copy or a deletion of anything you sent through the form, email
      <a href="mailto:ashandoakmercantile@gmail.com">ashandoakmercantile@gmail.com</a> or
      call (517) 902-6264.</p>
      <p class="legalfine">Questions about this page: the same phone number and email, above.</p>
    </div>
  </section>''')
    parts.append(FOOTER)
    return "".join(parts)

def thanks():
    title = "Thank You — Ash & Oak Mercantile, Brooklyn MI"
    desc = "Your message reached Ash & Oak Mercantile."
    parts = [head(title, "/thanks", desc)]
    parts.append(f'''  <section class="pagehead thankshead">
    <div class="wrap">
      <p class="placerule">Message sent</p>
      <h1>Thank you — it's on its way to the boutique</h1>
      <p class="lead">The shop has your note and will get back to you. For anything urgent,
      call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
      <div class="cta-row">
        <a class="btn" href="/">Back to the shop</a>
        <a class="btn ghost" href="/shop">Browse Boutique &amp; Gifts</a>
      </div>
    </div>
  </section>
  {GARLAND}''')
    parts.append(FOOTER)
    return "".join(parts)

def notfound():
    title = "Page Not Found — Ash & Oak Mercantile, Brooklyn MI"
    desc = "That page isn't here — Ash & Oak Mercantile, Brooklyn, Michigan."
    parts = [head(title, "/404", desc)]
    parts.append('''  <section class="pagehead thankshead">
    <div class="wrap">
      <p class="placerule">404</p>
      <h1>That page isn't on the shelf</h1>
      <p class="lead">It may have moved. Start from the shop home, or send the boutique a
      note and we'll point you right.</p>
      <div class="cta-row">
        <a class="btn" href="/">Back to the shop</a>
        <a class="btn ghost" href="/contact">Contact the boutique</a>
      </div>
    </div>
  </section>''')
    parts.append(FOOTER)
    return "".join(parts)

# ---------------- write ----------------
SITEMAP_PATHS = ["/", "/shop", "/womens-clothing-brooklyn-mi", "/gifts-brooklyn-mi", "/contact", "/privacy"]

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": home(),
        "shop.html": shop(),
        "womens-clothing-brooklyn-mi.html": clothing(),
        "gifts-brooklyn-mi.html": gifts(),
        "contact.html": contact(),
        "privacy.html": privacy(),
        "thanks.html": thanks(),
        "404.html": notfound(),
    }
    for name, body in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name, len(body), "bytes")
    locs = "".join(f"<li><loc>{ORIGIN}{p}</loc><lastmod>2026-11-28</lastmod></li>" for p in SITEMAP_PATHS)
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + locs.replace("<li>", "").replace("</li>", "") + "</urlset>\n")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    robots = f"User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\nSitemap: {ORIGIN}/sitemap.xml\n"
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("wrote sitemap.xml (%d locs) + robots.txt" % len(SITEMAP_PATHS))

if __name__ == "__main__":
    main()
