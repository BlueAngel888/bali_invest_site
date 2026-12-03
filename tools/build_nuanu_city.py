#!/usr/bin/env python3
# Builds nuanu-city.html ("What is Nuanu City") from index.html's head, top bar, contact and footer.
# Run from the repo root: python3 tools/build_nuanu_city.py
import html, re
e = lambda s: html.escape(s, quote=True)
src = open("index.html", encoding="utf8").read()

OPEN = [
 ("Art & culture", [
  ("Earth Sentinels", "Two giant glowing statues by South African artist Daniel Popper, lit every night with light projections."),
  ("Aurora Media Park", "An immersive light-and-sound art trail through the native jungle at night, with interactive installations by day."),
  ("THK Tower", "A tall timber tower by architect Arthur Mamou-Mani near the water, with views over the city and the ocean."),
  ("Labyrinth Art Museum & Gallery", "Art museum and gallery hosting exhibitions and festivals such as FOTO Bali and Art & Bali, plus a recording studio."),
  ("The Dome", "A 12-metre immersive cinema with 360° projection inside and light projections on the outside, also used for concerts and conferences."),
  ("Nusantara LongHouse", "A traditional Indonesian longhouse for arts, crafts and street food."),
  ("Workshops & studios", "Glassblowing at Horizon Glasswork, art and craft workshops in the Art Village, a dance studio, botanical workshops in the Magic Garden and masterclasses."),
 ]),
 ("Nature & animals", [
  ("Green city", "More than 70% of Nuanu's 44 hectares is kept as nature: rivers, jungle, gardens and forest trails."),
  ("Magic Garden", "Native plants, a butterfly breeding programme and 500+ orchid species, with botanical workshops."),
  ("Alpha Wolf Lodge", "A wolf sanctuary with a café and art, where you can also stay overnight."),
  ("Pacha Alpaca", "Alpaca farm with guided encounters and private candlelit dinners."),
  ("Mangrove forest", "Protected mangroves with treehouses built above them."),
 ]),
 ("Beach, food & drink", [
  ("Nyanyi Beach", "Nuanu's beach on the Indian Ocean, a short walk from the residences."),
  ("Luna Beach Club", "On Nyanyi Beach: DJ stage, nightly sunset light shows, daybeds and the Utopia swim-up pool bar."),
  ("Restaurant 369", "Flame-grill kitchen, Napoli-style pizza and an 18-course tasting room."),
  ("Beer garden, smokehouse & dessert bar", "Casual food and drink venues at Luna."),
  ("Oshom restaurants", "All-day dining and a poolside restaurant at the Oshom hotel."),
 ]),
 ("Wellness", [
  ("Lumeira", "Wellness sanctuary with cold plunges, wood-fired sauna, pools, massage and sound treatments."),
  ("Oshom Wellness Studio", "Classes and Pilates."),
  ("Red Tent", "A women-only community space."),
 ]),
 ("Stay", [
  ("Oshom Bali", "18-key boutique hotel with beach suites, treehouses above the mangroves and a saltwater pool."),
  ("Domes Music Camp & Party Suites", "Dome stays for groups and music lovers."),
  ("Alpaca Lodge & Wolf Lodge", "Stay next to the alpacas or the wolves."),
 ]),
 ("Kids & education", [
  ("ProEd Global School Nuanu", "Cambridge-accredited international school with about 145 children, from Nursery to Year 11, extending to Year 13 from August 2027. Open-air bamboo and tented classrooms, library, art and music rooms, basketball court with stadium seating, sports pitch, performance amphitheatre, two playgrounds, maths support and English (EAL) rooms, a counsellor and a café."),
  ("Nuanu Kids Academy", "Free learning programmes for local children."),
  ("Family activities", "Alpacas, wolves, the Magic Garden, workshops and the beach, all inside the city."),
 ]),
 ("Living & services", [
  ("Gated city", "A controlled main entrance; cars stay at the drop-off point and only buggies and electric vehicles drive inside."),
  ("Shuttle & guided tours", "Shuttle service around the city and guided tours on request."),
  ("Sustainability", "About 95% of waste is recycled; community programmes include free health checks for locals and beach clean-ups."),
  ("Events all year", "Festivals and summits such as Healix The Fest (around 12,000 guests), Genius Future Summit, FOTO Bali Festival, Art & Bali and Suara Festival."),
 ]),
]
SOON = [
  ("Sutala", "A 17,000 m² food and lifestyle district with 60+ curated shops and restaurants. Soft launch planned for end of 2026."),
  ("Genius City", "An AI-powered school and learning hub with Cambridge curriculum, plus co-working and retreats."),
  ("Nuanu Park", "A public park with outdoor activities, masterclasses and family- and dog-friendly areas."),
  ("Shopping centre", "A shopping centre with two nightclubs, under construction."),
  ("Piazza", "A community square near the hotel, under construction."),
  ("X Hotel", "Nuanu's first investment hotel, handover targeted for Q1 2027."),
  ("New residences", "12 residential projects with 400+ homes due by 2027."),
]

def card(n, d, soon=False):
    st = '<span class="st soon">Coming soon</span>' if soon else '<span class="st open">Open</span>'
    return f'<li class="nc-card">{st}<h3>{e(n)}</h3><p>{e(d)}</p></li>'

body = []
for cat, items in OPEN:
    body.append(f'<section class="nc-cat"><div class="wrap"><h2>{e(cat)}</h2><ul class="nc-grid">' + "".join(card(n, d) for n, d in items) + '</ul></div></section>')
body.append('<section class="nc-cat soon" id="coming"><div class="wrap"><p class="eyebrow">Under construction &amp; planned</p><h2>Coming soon</h2><ul class="nc-grid">' + "".join(card(n, d, True) for n, d in SOON) + '</ul></div></section>')

css = """
.nc-hero { background: var(--band); color: var(--band-ink); padding-block: 64px 48px; }
.nc-hero .eyebrow { color: var(--gold, #D9A35E); }
.nc-hero h1 { font-family: var(--display); font-size: clamp(36px, 5.4vw, 64px); line-height: 1.02; margin: 12px 0 16px; }
.nc-hero p.lead { max-width: 68ch; color: var(--band-muted); font-size: 18px; margin: 0; }
.nc-stats { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 16px; margin-top: 28px; }
.nc-stats div { border-top: 1px solid rgba(255,255,255,.18); padding-top: 12px; }
.nc-stats b { display: block; font-family: var(--display); font-size: 28px; }
.nc-stats span { color: var(--band-muted); font-size: 14px; }
@media (max-width: 700px) { .nc-stats { grid-template-columns: 1fr 1fr; } }
.nc-hero .hero-row { margin-top: 26px; display: flex; flex-wrap: wrap; gap: 10px; }
.nc-hero .btn.ghost { color: var(--band-ink); border: 1px solid rgba(255,255,255,.35); background: transparent; }
.nc-cat { padding-block: 40px 8px; }
.nc-cat h2 { font-size: clamp(26px, 3.2vw, 36px); margin-bottom: 18px; }
.nc-cat.soon { padding-bottom: 48px; }
.nc-grid { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 14px; }
.nc-card { background: var(--surface); border: 1px solid var(--line); border-radius: var(--r); padding: 16px 18px; }
.nc-card h3 { font-size: 18px; margin: 8px 0 6px; }
.nc-card p { margin: 0; color: var(--muted); font-size: 15px; line-height: 1.5; }
.st { display: inline-block; font-family: var(--mono); font-size: 11px; letter-spacing: .1em; text-transform: uppercase; padding: 3px 8px; border-radius: 999px; }
.st.open { background: color-mix(in srgb, var(--wa) 16%, transparent); color: var(--wa); }
.st.soon { background: color-mix(in srgb, var(--accent) 18%, transparent); color: var(--accent); }
.nc-map { padding-block: 40px 8px; }
.nc-map img { width: 100%; height: auto; border-radius: var(--r); border: 1px solid var(--line); cursor: zoom-in; }
.nc-src { color: var(--muted); font-size: 13px; }
"""

head_end = src.index("</head><body>")
head = src[:head_end]
head = re.sub(r"<title>[^<]*</title>", "<title>What is Nuanu City · Bali Invest Club</title>", head, count=1)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\1What is Nuanu City · Bali Invest Club", head, count=1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Everything inside Nuanu Creative City, Bali: beach, nature, art, wellness, the Cambridge school, food, stays and what is coming soon.", head, count=1)
head = head.replace('href="https://baliinvestclub.com/"', 'href="https://baliinvestclub.com/nuanu-city"').replace('content="https://baliinvestclub.com/"', 'content="https://baliinvestclub.com/nuanu-city"')
head = head.replace("</style>", css + "</style>", 1) if head.count("</style>") == 1 else head[:head.rindex("</style>")] + css + head[head.rindex("</style>"):]

bar_s = src.index('<header class="bar">', head_end); bar_e = src.index("</header>", bar_s) + len("</header>")
bar = src[bar_s:bar_e]
bar = bar.replace('href="#top"', 'href="/"')
bar = re.sub(r'<nav aria-label="Sections">.*?</nav>', '<nav aria-label="Sections"><a href="/#nuanu">About Nuanu</a><a href="/#projects">Projects</a><a href="#coming">Coming soon</a><a href="#contact">Contact</a></nav>', bar, count=1, flags=re.S)

c_s = src.index('<section class="contact" id="contact">'); c_e = src.index("</section>", c_s) + len("</section>")
f_s = src.index('<footer class="disclaimer">'); f_e = src.index("</a>", src.index('<a class="float"')) + len("</a>")
tail = src[c_s:c_e] + "\n\n" + src[f_s:f_e]

wa = "https://wa.me/40757070757?text=Hello%20Florin%2C%20I%27d%20like%20to%20know%20more%20about%20living%20in%20Nuanu%20City."
hero = f'''<section class="nc-hero" id="top"><div class="wrap">
  <p class="eyebrow">Bali Invest Club · Nuanu City</p>
  <h1>What is Nuanu City?</h1>
  <p class="lead">Nuanu is a 44-hectare creative city on Bali's west coast, in Tabanan, about 15 minutes from Canggu. It sits right on the ocean next to Nyanyi Beach, and more than 70% of the land is kept as nature. Here is everything you can enjoy inside it today, and what is being built next.</p>
  <div class="nc-stats"><div><b>44 ha</b><span>creative city</span></div><div><b>70%+</b><span>green space</span></div><div><b>Beach</b><span>Nyanyi Beach</span></div><div><b>~15 min</b><span>drive to Canggu</span></div></div>
  <div class="hero-row"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">Ask Florin on WhatsApp</a><a class="btn ghost" href="/#projects">See the properties</a></div>
</div></section>'''
mapsec = '''<section class="nc-map"><div class="wrap"><h2 style="font-size:clamp(26px,3.2vw,36px);margin-bottom:18px">Nuanu map</h2>
<a href="media/img/nuanu-map.webp" target="_blank" rel="noopener"><img src="media/img/nuanu-map-s.webp" srcset="media/img/nuanu-map-s.webp 1200w, media/img/nuanu-map.webp 2400w" sizes="(min-width: 1240px) 1200px, 100vw" alt="Map of Nuanu Creative City" loading="lazy" width="1200" height="901"></a></div></section>'''
note = '<section><div class="wrap"><p class="nc-src">Information from Nuanu and press coverage (2025–2026). Venues, opening dates and programmes can change; ask Florin for the latest.</p></div></section>'

out = head + "</head><body>" + bar + "\n\n<main>\n" + hero + "\n" + "\n".join(body) + "\n" + mapsec + "\n" + note + "\n</main>\n\n" + tail + "\n</body>\n</html>\n"
open("nuanu-city.html", "w", encoding="utf8").write(out)
print("wrote nuanu-city.html", len(out))
