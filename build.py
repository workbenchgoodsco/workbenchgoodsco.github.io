#!/usr/bin/env python3
"""Static site generator for the WorkbenchGoodsCo blog (GitHub Pages)."""
import json
import os, html, datetime, pathlib
from pathlib import Path
from figures import FIGS

BASE = os.environ.get("SITE_BASE", "https://workbenchgoodsco.github.io")
SHOP = "https://workbenchgoodsco.etsy.com"
OUT = pathlib.Path(__file__).parent / "docs"
TODAY = "2026-12-26"
SITE_UPDATED = "2026-12-30"
E = "https://i.etsystatic.com/68510760/r/il/"

P = {  # product cards: id -> (name, image path, slug)
 "pilot_stickers": (4624931066, "Funny Pilot Sticker Sheet", "ab8027/8969190455/il_570xN.8969190455_qzck.jpg", "pilot-sticker-sheet-funny-cartoon"),
 "pic_hoodie": (4602541401, "Pilot in Command Airplane Blueprint Hoodie", "aab773/9111977621/il_570xN.9111977621_ujwb.jpg", "pilot-in-command-hoodie-airplane"),
 "airport_poster": (4641219139, "Custom Airport Diagram Poster", "bf5512/9064969480/il_570xN.9064969480_kdwu.jpg", "custom-airport-diagram-poster"),
 "sectional_mug": (4646642780, "Custom Airport Sectional Chart Mug", "681d5f/9086550528/il_570xN.9086550528_dyix.jpg", "custom-airport-sectional-chart-mug"),
 "tail_hat": (4601975194, "Personalized Tail Number Hat", "57f263/8892612874/il_570xN.8892612874_erbo.jpg", "personalized-tail-number-hat-custom"),
 "jman_hat": (4606121691, "Journeyman Electrician Hat", "ebf1c1/8834003840/il_570xN.8834003840_86ol.jpg", "journeyman-electrician-hat-licensed"),
 "sparky_hat": (4620366317, "Certified Sparky Trucker Hat", "c90fbe/8931432339/il_570xN.8931432339_tvp9.jpg", "certified-sparky-trucker-hat-embroidered"),
 "elec_stickers": (4606649796, "Journeyman Electrician Sticker Sheet", "8c59ec/8892613062/il_570xN.8892613062_dlo3.jpg", "electrician-hard-hat-stickers-journeyman"),
 "jomp_hoodie": (4611407101, "Just One More Part Hoodie", "5e01de/9065263582/il_570xN.9065263582_bcqy.jpg", "just-one-more-part-hoodie-funny-project"),
 "garage_tumbler": (4609308967, "Garage Hours Tumbler", "26b181/8833811216/il_570xN.8833811216_1aix.jpg", "garage-hours-tumbler-funny-mechanic-gift"),
 "mech_stickers": (4615013633, "Funny Mechanic Sticker Sheet", "ea4e66/8887237911/il_570xN.8887237911_saak.jpg", "mechanic-sticker-sheet-funny-garage"),
 "apron": (4597585091, "Personalized Shop Apron", "ae1069/8955856216/il_570xN.8955856216_hq32.jpg", "personalized-workshop-apron-custom-name"),
 "clamps_tee": (4596962620, "I Have Enough Clamps Tee", "831a53/8690995918/il_570xN.8690995918_oobc.jpg", "funny-woodworking-shirt-i-have-enough"),
 "aviator_hoodie": (4602541455, "Vintage Airplane Aviator Hoodie", "2a39d0/8940398075/il_570xN.8940398075_1c96.jpg", "aviator-hoodie-vintage-airplane-compass"),
 "mt_hoodie": (4598795026, "Measure Twice Cut Once Hoodie", "462f35/8927335465/il_570xN.8927335465_buj5.jpg", "measure-twice-cut-once-swear-three-times"),
 "mbh_apron": (4597109816, "Made By Hand Embroidered Apron", "49776d/8739265949/il_570xN.8739265949_8g1t.jpg", "made-by-hand-apron-embroidered"),
 "pilot_retire_canvas": (4650623030, "Personalized Pilot Retirement Canvas", "99bb51/9170126251/il_570xN.9170126251_sufa.jpg", "personalized-pilot-retirement-gift-pilot"),
 "atc_canvas": (4612961086, "Cleared to Land ATC Retirement Canvas", "bda690/8940621021/il_570xN.8940621021_5791.jpg", "personalized-air-traffic-controller"),
 "blueprint_canvas": (4601800428, "Personalized Airplane Blueprint Canvas", "2a5a8b/8881609021/il_570xN.8881609021_ciov.jpg", "personalized-airplane-blueprint-canvas"),
 "joinery_tee": (4592157587, "Joinery Chart Woodworker Tee", "d6cfe9/8673041854/il_570xN.8673041854_338n.jpg", "woodworker-shirt-in-dark-colors-joinery"),
}

TRADES = {
 "pilots": ("For Pilots", "Cheat sheets for student pilots and aviation lovers, plus personalized pilot gifts."),
 "electricians": ("For Electricians", "Quick-reference guides for apprentices and journeymen, plus funny electrician gifts."),
 "mechanics": ("For Mechanics & Car People", "Garage know-how for DIYers and gearheads, plus mechanic gifts."),
 "woodworkers": ("For Woodworkers", "Shop references for beginner and seasoned woodworkers, plus woodworking gifts."),
}

def esc(s): return html.escape(s, quote=True)

HERO_ALT={
 "how-to-read-a-metar":"A pilot reviewing a printed weather report on a kneeboard beside a small training airplane at sunrise",
 "wire-gauge-amp-chart":"Coils of white, yellow and orange electrical cable on a wooden workbench next to wire strippers",
 "car-fluid-leak-color-guide":"A sheet of white cardboard under the front of a car in a garage, catching colored fluid drips",
 "wood-hardness-chart-janka":"Stacked hardwood boards of different species and colors on a woodshop lumber rack",
 "transponder-squawk-codes":"A pilot's hand adjusting the transponder in a small airplane's avionics stack at sunset",
 "vfr-weather-minimums":"A small white airplane flying below scattered cumulus clouds over farmland and a lake",
 "pilot-fini-flight-tradition":"A white airliner taxiing under an arch of water sprayed by two airport fire trucks at sunset, with the control tower in the distance",
 "router-bit-profiles-guide":"A row of carbide router bits on a walnut board beside an oak board with a routed edge profile",
}
def gcard(a):
    return (f"<a class='gcard' href='/guides/{a['slug']}/'><img src='/assets/img/{a['slug']}-sm.webp' alt='' width='696' height='400' loading='lazy'><div class='gbody'><span class='eyebrow'>{esc(TRADES[a['trade']][0])}</span>"
            f"<h3>{esc(a['h1'])}</h3><p>{esc(a['desc'])}</p><span class='go'>Read the guide &rarr;</span></div></a>")

def card(key):
    pid, name, img, slug = P[key]
    url = f"{SHOP}/listing/{pid}/{slug}"
    return (f'<a class="card" href="{url}" rel="noopener">'
            f'<img src="{E}{img}" alt="{esc(name)}" loading="lazy" width="570" height="570">'
            f'<span class="card-name">{esc(name)}</span><span class="card-cta">See it on Etsy &rarr;</span></a>')

def page(title, desc, path, body, jsonld=None, og_img=None, wide=False):
    main_cls = "wide" if wide else "wrap"
    canon = BASE + path
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    og = f'<meta property="og:image" content="{og_img}">' if og_img else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}">{og}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="/assets/img/logo.svg" type="image/svg+xml">
{ld}
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="/"><img src="/assets/img/logo.svg" alt="" width="84" height="84"><span>Workbench <em>Goods Co.</em></span></a>
<nav><a href="/guides/">Guides</a><a href="/about/">About</a><a class="shop" href="{SHOP}" rel="noopener">Shop on Etsy</a></nav>
</div></header>
<main class="{main_cls}">{body}</main>
<footer><div class="wrap">
<a class="brand" href="/"><img src="/assets/img/logo.svg" alt="" width="64" height="64"><span>Workbench <em>Goods Co.</em></span></a>
<p>WorkbenchGoodsCo makes funny, original gifts for people who work with their hands: pilots, electricians, mechanics and woodworkers.</p>
<p><a href="{SHOP}" rel="noopener">Visit the shop on Etsy</a> &middot; <a href="https://www.pinterest.com/workbenchgoods/" rel="noopener">Pinterest</a> &middot; <a href="/about/">About</a></p>
<p class="small">Guides are for general reference. Always follow official sources, your manuals and local codes.</p>
</div></footer>
</body></html>"""

# ---------------- ARTICLES ----------------
ARTICLES = [
 {
  "slug": "how-to-read-a-metar",
  "trade": "pilots",
  "title": "How to Read a METAR: A Simple Decoder for Student Pilots",
  "desc": "Learn how to read a METAR weather report line by line: station, time, wind, visibility, clouds, temperature, dew point and altimeter, with a real-format example.",
  "h1": "How to Read a METAR (Without Losing Your Mind)",
  "intro": "<p>A METAR looks like a string of code the first time you see it. Once you know the order the pieces always come in, you can read one in seconds. This guide walks through a real-format example piece by piece, so you can save it for ground school or checkride prep.</p>",
  "sections": [
   ("The example we'll decode", "<p class='code'>KHWD 221853Z 30008KT 10SM FEW030 18/09 A3001</p><p>Every routine METAR follows the same basic order: <em>where, when, wind, visibility, weather, sky, temperature and dew point, altimeter</em>. Some reports add remarks at the end (starting with <code>RMK</code>), but the core always comes first.</p>"),
   ("Piece by piece", """<table><thead><tr><th>Code</th><th>What it means</th></tr></thead><tbody>
<tr><td><code>KHWD</code></td><td><strong>Station.</strong> The four-letter ICAO identifier, here Hayward Executive Airport in California.</td></tr>
<tr><td><code>221853Z</code></td><td><strong>Day and time.</strong> The 22nd of the month at 1853 Zulu (UTC). METAR times are always in Zulu.</td></tr>
<tr><td><code>30008KT</code></td><td><strong>Wind.</strong> From 300 degrees true at 8 knots. Gusts would show as <code>G</code>, for example <code>30008G18KT</code>.</td></tr>
<tr><td><code>10SM</code></td><td><strong>Visibility.</strong> 10 statute miles.</td></tr>
<tr><td><code>FEW030</code></td><td><strong>Sky condition.</strong> Few clouds at 3,000 feet above ground level. Heights are in hundreds of feet.</td></tr>
<tr><td><code>18/09</code></td><td><strong>Temperature / dew point.</strong> 18&deg;C and 9&deg;C. An <code>M</code> means minus, like <code>M02</code>.</td></tr>
<tr><td><code>A3001</code></td><td><strong>Altimeter setting.</strong> 30.01 inches of mercury.</td></tr>
</tbody></table>"""),
   ("Cloud cover codes", """<table><thead><tr><th>Code</th><th>Coverage</th></tr></thead><tbody>
<tr><td><code>SKC</code> / <code>CLR</code></td><td>Clear skies</td></tr>
<tr><td><code>FEW</code></td><td>1/8 to 2/8 of the sky</td></tr>
<tr><td><code>SCT</code></td><td>Scattered, 3/8 to 4/8</td></tr>
<tr><td><code>BKN</code></td><td>Broken, 5/8 to 7/8</td></tr>
<tr><td><code>OVC</code></td><td>Overcast, 8/8</td></tr>
</tbody></table><p>A ceiling is the lowest broken or overcast layer, which is why <code>BKN</code> and <code>OVC</code> matter most when you're checking VFR minimums.</p>"""),
   ("Tips that make it click", "<ul><li><strong>Watch the temperature and dew point spread.</strong> When they're within a few degrees, fog or low clouds become more likely.</li><li><strong>Remember wind is in degrees true</strong> in a METAR, while runways are numbered by magnetic heading.</li><li><strong>Read it out loud.</strong> Saying \"wind three-zero-zero at eight\" builds the habit faster than reading silently.</li><li><strong>Check the time.</strong> A METAR is an observation, not a forecast. For what's coming, check the TAF.</li></ul>"),
  ],
  "faq": [
   ("What does the Z mean in a METAR?", "Z stands for Zulu time, which is Coordinated Universal Time (UTC). Convert it to your local time zone before planning."),
   ("Is METAR wind direction true or magnetic?", "In a written METAR, wind direction is given in degrees true. ATIS and tower wind reports are magnetic."),
   ("What is the difference between a METAR and a TAF?", "A METAR reports current observed conditions at an airport. A TAF is a forecast for the area around an airport, usually covering 24 to 30 hours."),
  ],
  "products": ["pilot_stickers", "pic_hoodie", "airport_poster"],
  "pitch": "Studying for your written or checkride? These pilot gifts from our shop make great rewards for getting through ground school.",
 },
 {
  "slug": "wire-gauge-amp-chart",
  "trade": "electricians",
  "title": "Wire Gauge Amp Chart: What Size Wire for 15, 20, 30, 40 and 55 Amps",
  "desc": "A simple wire gauge amp chart for copper NM-B cable: 14 AWG for 15 amps, 12 AWG for 20 amps, 10 AWG for 30 amps and more, with common uses for each size.",
  "h1": "Wire Gauge Amp Chart for Common Home Circuits",
  "intro": "<p>Choosing the right wire size keeps a circuit safe and keeps a breaker from being asked to do more than the wire can handle. This quick reference covers the most common residential copper wire sizes, what amperage they're typically used for, and where you'll usually see each one.</p>",
  "sections": [
   ("The chart", """<table><thead><tr><th>Wire size</th><th>Typical breaker</th><th>Common uses</th></tr></thead><tbody>
<tr><td><strong>14 AWG</strong></td><td>15 A</td><td>General lighting and standard outlet circuits</td></tr>
<tr><td><strong>12 AWG</strong></td><td>20 A</td><td>Kitchen, bathroom and laundry circuits</td></tr>
<tr><td><strong>10 AWG</strong></td><td>30 A</td><td>Electric dryers and many water heaters</td></tr>
<tr><td><strong>8 AWG</strong></td><td>40 A</td><td>Ranges and cooktops</td></tr>
<tr><td><strong>6 AWG</strong></td><td>55 A</td><td>Subpanels and larger AC units</td></tr>
</tbody></table><p class='small'>Values are for copper NM-B (Romex-style) cable, which is limited to the 60&deg;C ampacity column. Always follow the NEC, the equipment's nameplate and your local code.</p>"""),
   ("Why smaller numbers mean bigger wire", "<p>The American Wire Gauge system runs backward from what most people expect: the <em>lower</em> the number, the <em>thicker</em> the wire. Thicker wire has less resistance, so it can carry more current without overheating.</p>"),
   ("Things that change the answer", "<ul><li><strong>Aluminum wire</strong> needs a larger size than copper for the same amperage.</li><li><strong>Long runs</strong> can call for a bigger wire to limit voltage drop.</li><li><strong>Different cable types and insulation ratings</strong> use different ampacity columns.</li><li><strong>Bundling and high temperatures</strong> can require derating.</li></ul><p>When in doubt, check the code book or ask a licensed electrician.</p>"),
  ],
  "faq": [
   ("Can I use 14 gauge wire on a 20 amp breaker?", "No. 14 AWG copper is generally limited to a 15 amp breaker for standard branch circuits. A 20 amp circuit typically needs 12 AWG copper."),
   ("What size wire do I need for a 30 amp circuit?", "For copper NM-B cable, 10 AWG is the typical choice for a 30 amp circuit, such as an electric dryer."),
   ("Why does NM-B use the 60°C column?", "The NEC limits NM cable to the 60°C ampacity values, even though its conductors are rated higher, which is why 8 AWG NM-B is commonly used at 40 amps."),
  ],
  "products": ["jman_hat", "sparky_hat", "elec_stickers"],
  "pitch": "Know an apprentice who just learned this chart by heart? Our electrician gifts celebrate the trade with a sense of humor.",
 },
 {
  "slug": "car-fluid-leak-color-guide",
  "trade": "mechanics",
  "title": "Car Fluid Leak Color Guide: What's Leaking Under Your Car?",
  "desc": "Identify a car leak by its color: brown or black engine oil, red transmission fluid, green or orange coolant, clear brake fluid, blue washer fluid and harmless A/C water.",
  "h1": "What's That Puddle? A Car Fluid Leak Color Guide",
  "intro": "<p>Finding a puddle under your car is never fun, but the color tells you a lot about what's leaking and how urgent it is. Slide a piece of white cardboard under the car overnight, then match the drips to this guide.</p>",
  "sections": [
   ("Leak colors at a glance", """<table><thead><tr><th>Color</th><th>Likely fluid</th><th>How urgent</th></tr></thead><tbody>
<tr><td><span class='sw' style='background:#3a2414'></span>Brown or black</td><td>Engine oil</td><td>Check the oil level soon</td></tr>
<tr><td><span class='sw' style='background:#c8233a'></span>Red or pink</td><td>Transmission or power steering fluid</td><td>Have it checked soon</td></tr>
<tr><td><span class='sw' style='background:#3fb34f'></span>Green, orange or yellow</td><td>Coolant / antifreeze</td><td>Check soon; toxic to pets</td></tr>
<tr><td><span class='sw' style='background:#d9b45a'></span>Clear to amber, slick</td><td>Brake fluid</td><td>Get it checked right away</td></tr>
<tr><td><span class='sw' style='background:#3a8de0'></span>Blue</td><td>Windshield washer fluid</td><td>Not urgent</td></tr>
<tr><td><span class='sw' style='background:#dfe8ea'></span>Clear, like water</td><td>A/C condensation</td><td>Usually normal</td></tr>
</tbody></table>"""),
   ("Clues beyond color", "<ul><li><strong>Where it drips:</strong> near the front center usually points to the engine; under the middle can mean the transmission; near a wheel can point to a brake line.</li><li><strong>Smell:</strong> coolant smells sweet; gear oil has a strong sulfur smell.</li><li><strong>Feel:</strong> brake fluid feels slick and thin; oil feels heavier.</li></ul>"),
   ("A quick safety note", "<p>Brake fluid leaks and a fast drip of any fluid are worth a mechanic's look before you drive far. Clean up coolant right away, since its sweet taste attracts pets and it's poisonous.</p>"),
  ],
  "faq": [
   ("Is a clear water leak under my car normal?", "Usually yes. Clear, odorless water dripping near the front passenger side is typically condensation from the air conditioning."),
   ("What color is transmission fluid when it leaks?", "Fresh automatic transmission fluid is usually red or pink. Older fluid can look brownish red."),
   ("Is it safe to drive with a coolant leak?", "A small leak may be okay short term if you keep the coolant topped off, but watch the temperature gauge and get it repaired, since overheating can damage the engine."),
  ],
  "products": ["jomp_hoodie", "garage_tumbler", "mech_stickers"],
  "pitch": "For the person who always knows what's leaking: our garage gifts are made for car people and weekend wrenchers.",
 },
 {
  "slug": "wood-hardness-chart-janka",
  "trade": "woodworkers",
  "title": "Wood Hardness Chart: Janka Ratings for Pine, Cherry, Walnut, Oak, Maple and Hickory",
  "desc": "Compare common woods with this Janka hardness chart, from soft eastern white pine to hard maple and hickory, with what each wood is best for in the shop.",
  "h1": "Wood Hardness Chart: Janka Ratings for Common Woods",
  "intro": "<p>The Janka hardness test measures how much force it takes to press a small steel ball halfway into a piece of wood. Higher numbers mean harder, more dent-resistant wood. Here's how common shop woods compare, and what each one is good for.</p>",
  "sections": [
   ("The chart", """<table><thead><tr><th>Wood</th><th>Janka (lbf)</th><th>Good for</th></tr></thead><tbody>
<tr><td>Eastern white pine</td><td>380</td><td>Carving, practice projects, painted pieces</td></tr>
<tr><td>Black cherry</td><td>950</td><td>Furniture; darkens beautifully with age</td></tr>
<tr><td>Black walnut</td><td>1,010</td><td>Fine furniture and rich dark accents</td></tr>
<tr><td>Red oak</td><td>1,290</td><td>Cabinets and floors; takes stain well</td></tr>
<tr><td>White oak</td><td>1,360</td><td>Outdoor furniture and barrels</td></tr>
<tr><td>Hard maple</td><td>1,450</td><td>Cutting boards and workbenches</td></tr>
<tr><td>Hickory</td><td>1,820</td><td>Tool handles and tough furniture</td></tr>
</tbody></table><p class='small'>Values are typical figures. Janka numbers vary by source, growing region and the individual board.</p>"""),
   ("How to use Janka ratings", "<ul><li><strong>Floors and tabletops</strong> benefit from harder woods that resist dents.</li><li><strong>Hand-tool work and carving</strong> are easier in softer woods.</li><li><strong>Harder isn't always better:</strong> very hard woods can be tough on tools and harder to work.</li></ul>"),
   ("Beyond hardness", "<p>Grain, stability, cost and how a wood takes finish all matter as much as hardness. Cherry, for example, is softer than oak but prized for its color and smooth grain.</p>"),
  ],
  "faq": [
   ("What is the hardest common domestic wood?", "Among common North American shop woods, hickory is one of the hardest, at roughly 1,820 lbf on the Janka scale."),
   ("Is walnut harder than cherry?", "Slightly. Black walnut is typically rated around 1,010 lbf and black cherry around 950 lbf."),
   ("What wood is best for a cutting board?", "Hard maple is a classic choice: it's hard, closed-grain and food safe once finished with a food-safe oil."),
  ],
  "products": ["apron", "clamps_tee", "joinery_tee"],
  "pitch": "Shopping for a woodworker? These shop gifts from our Etsy store are made for people who love sawdust.",
 },
 {
  "slug": "transponder-squawk-codes",
  "trade": "pilots",
  "title": "Transponder Squawk Codes Every Pilot Should Know: 1200, 7500, 7600, 7700",
  "desc": "The transponder squawk codes every student pilot should memorize: 1200 for VFR, 7500 hijacking, 7600 lost communications and 7700 emergency, plus a memory aid and tips.",
  "h1": "Transponder Squawk Codes Every Pilot Should Know",
  "intro": "<p>Your transponder tells air traffic control who you are and, in most cases, how high you are. Most of the time you'll squawk whatever code ATC assigns, but a few special codes are worth knowing cold before your first solo. Here they are, with a memory aid and a few tips.</p>",
  "sections": [
   ("The codes to memorize", """<table><thead><tr><th>Code</th><th>Meaning</th></tr></thead><tbody>
<tr><td><code>1200</code></td><td><strong>VFR.</strong> The standard code for VFR flight in the US when you're not talking to ATC.</td></tr>
<tr><td><code>7500</code></td><td><strong>Hijacking.</strong> Unlawful interference.</td></tr>
<tr><td><code>7600</code></td><td><strong>Lost communications.</strong> Your radio isn't working.</td></tr>
<tr><td><code>7700</code></td><td><strong>Emergency.</strong> Any situation that needs priority handling.</td></tr>
<tr><td><em>Assigned code</em></td><td><strong>Discrete code.</strong> When ATC gives you a code, squawk exactly that.</td></tr>
</tbody></table>"""),
   ("A memory aid that sticks", "<p>Flight instructors have passed this one around for decades:</p><ul><li><strong>75:</strong> taken alive (hijack)</li><li><strong>76:</strong> radio needs a fix (lost comms)</li><li><strong>77:</strong> going to heaven (emergency)</li></ul><p>It's a little dark, but it works.</p>"),
   ("Transponder tips", "<ul><li><strong>Use ALT (Mode C) in flight</strong> so ATC sees your altitude as well as your position.</li><li><strong>Change codes carefully.</strong> The FAA's Aeronautical Information Manual advises avoiding passing through 7500, 7600 and 7700 when switching codes, since even a moment on one can trigger an alert.</li><li><strong>\"Squawk VFR\"</strong> means set 1200.</li><li><strong>\"Ident\"</strong> means press the IDENT button once so your target highlights on the controller's screen.</li></ul>"),
  ],
  "faq": [
   ("What does squawk 1200 mean?", "1200 is the standard transponder code for VFR flight in the United States when you aren't receiving ATC services. Other countries use different VFR codes, such as 7000 in much of Europe."),
   ("What should I squawk if my radio fails?", "Squawk 7600, the lost communications code, and follow the lost-comms procedures in the regulations and the AIM."),
   ("What is the difference between 7500 and 7700?", "7500 signals a hijacking or unlawful interference, while 7700 is the general emergency code for any situation that needs priority handling."),
  ],
  "products": ["aviator_hoodie", "pilot_stickers", "tail_hat"],
  "pitch": "Memorized your squawk codes? Celebrate the milestone with a pilot gift from our shop.",
 },
 {
  "slug": "vfr-weather-minimums",
  "trade": "pilots",
  "title": "VFR Weather Minimums Chart: Visibility and Cloud Clearance by Airspace Class",
  "desc": "A simple VFR weather minimums chart from 14 CFR 91.155: flight visibility and cloud clearance for Class B, C, D, E and G airspace, plus the 3-152 memory aid.",
  "h1": "VFR Weather Minimums, Made Simple",
  "intro": "<p>VFR weather minimums are one of the most tested topics on the private pilot written and checkride, and one of the easiest to mix up. This guide lays out the basic visibility and cloud clearance requirements from 14 CFR 91.155 by airspace class, with a memory aid that covers most of them.</p>",
  "sections": [
   ("The chart", """<table><thead><tr><th>Airspace</th><th>Flight visibility</th><th>Cloud clearance</th></tr></thead><tbody>
<tr><td>Class B</td><td>3 SM</td><td>Clear of clouds</td></tr>
<tr><td>Class C</td><td>3 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class D</td><td>3 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class E below 10,000 ft MSL</td><td>3 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class E at or above 10,000 ft MSL</td><td>5 SM</td><td>1,000 ft below, 1,000 ft above, 1 SM horizontal</td></tr>
<tr><td>Class G, 1,200 ft AGL or less, day</td><td>1 SM</td><td>Clear of clouds</td></tr>
<tr><td>Class G, 1,200 ft AGL or less, night</td><td>3 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class G, above 1,200 ft AGL and below 10,000 ft MSL, day</td><td>1 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class G, above 1,200 ft AGL and below 10,000 ft MSL, night</td><td>3 SM</td><td>500 ft below, 1,000 ft above, 2,000 ft horizontal</td></tr>
<tr><td>Class G, above 1,200 ft AGL and at or above 10,000 ft MSL</td><td>5 SM</td><td>1,000 ft below, 1,000 ft above, 1 SM horizontal</td></tr>
</tbody></table><p class='small'>Summary of 14 CFR 91.155. There are exceptions, such as operating in a traffic pattern in Class G at night, and special VFR. Always check the current regulation.</p>"""),
   ("The 3-152 memory aid", "<p>For Class C, D and E below 10,000 feet, remember <strong>3-152</strong>: <strong>3</strong> statute miles of visibility, <strong>1,000</strong> feet above, <strong>500</strong> feet below and <strong>2,000</strong> feet horizontal from clouds. Class B is simpler: 3 miles and clear of clouds.</p>"),
   ("Don't forget the ceiling rule", "<p>Separately, 91.155 also says you generally can't operate VFR beneath the ceiling within the surface area of Class B, C, D or E airspace designated for an airport when the ceiling is less than 1,000 feet, or take off, land or enter the traffic pattern there when ground visibility is less than 3 statute miles, unless you have a special VFR clearance.</p>"),
  ],
  "faq": [
   ("What are the VFR minimums for Class D airspace?", "3 statute miles of flight visibility, and staying 500 feet below, 1,000 feet above and 2,000 feet horizontally from clouds."),
   ("Why is Class B only clear of clouds?", "In Class B, ATC separates all aircraft, including VFR traffic, so the cloud clearance requirement is simply clear of clouds with 3 statute miles of visibility."),
   ("What changes above 10,000 feet MSL?", "In Class E and higher Class G, the requirement increases to 5 statute miles of visibility and 1,000 feet below, 1,000 feet above and 1 statute mile horizontal from clouds."),
  ],
  "products": ["pic_hoodie", "sectional_mug", "airport_poster"],
  "pitch": "Studying for the written? These pilot gifts from our shop make great rewards once the checkride is behind you.",
 },
 {
  "slug": "pilot-fini-flight-tradition",
  "trade": "pilots",
  "date": "2026-12-30",
  "title": "What Is a Fini Flight? The Pilot Retirement Tradition Explained",
  "desc": "What a fini flight is, where the tradition comes from, what happens on a retiring airline captain's final flight (water salute, family on board, gate party) and how to celebrate one.",
  "h1": "The Fini Flight: How Pilots Celebrate Their Final Flight",
  "intro": "<p>After decades in the cockpit, most pilots don't just clock out. Their last trip gets a name, a crowd at the gate and, at many airports, an arch of water from the airport fire trucks. This is the <em>fini flight</em>, one of aviation's best-loved traditions. Here's where it comes from, what usually happens, and how family, crew and friends can help make the day count.</p>",
  "sections": [
   ("What \"fini flight\" means", "<p><strong>Fini</strong> (pronounced <em>FEE-nee</em>, from the French word for \"finished\") is a pilot's last flight before leaving a squadron, an airplane or flying altogether. The term comes from the military, where U.S. Air Force units describe it as a pilot's final flight with a unit or before retirement, and it's widely believed to date back to the Army Air Forces of World War II. Airline pilots have carried the name into civilian flying, where it usually means a captain's very last trip before retirement.</p>"),
   ("What happens on the day", """<table><thead><tr><th>Moment</th><th>What usually happens</th></tr></thead><tbody>
<tr><td><strong>Picking the trip</strong></td><td>Some airlines let a retiring captain choose the route for their final trip, often a favorite destination or a flight home to the base where they started.</td></tr>
<tr><td><strong>Family on board</strong></td><td>Spouses, kids and grandkids often fly along. Some airlines give family members confirmed seats on the final flight.</td></tr>
<tr><td><strong>The announcement</strong></td><td>The captain or crew tells passengers it's a final flight, which usually earns applause in the cabin.</td></tr>
<tr><td><strong>The water salute</strong></td><td>After landing, airport fire and rescue trucks spray two arcs of water over the airplane as it taxis in. Military units do the same, and the pilot may also get hosed down or splashed with champagne on the ramp.</td></tr>
<tr><td><strong>The gate party</strong></td><td>Coworkers, family and friends gather at the gate with signs, cake and photos.</td></tr>
</tbody></table><p class='small'>Every airline, base and airport does things a little differently. A water salute depends on the local fire department, and some airports limit them, for example to save water.</p>"""),
   ("Why airline pilots retire at 65", "<p>Under U.S. law, pilots flying for airlines under 14 CFR Part 121 can't serve past age 65. The Fair Treatment for Experienced Pilots Act raised the limit from 60 to 65 in December 2007, and Congress kept it at 65 in the 2024 FAA reauthorization. Because the date is set years ahead, families and crews can plan a fini flight well in advance. Military pilots, corporate pilots and flight instructors retire on their own timelines, but often celebrate the same way.</p>"),
   ("How to celebrate a retiring pilot", "<ul><li><strong>Ask about the airline's policy early.</strong> Find out whether family can ride along and whether the airline or crew will request a water salute at the destination airport.</li><li><strong>Plan the gate welcome.</strong> Signs, a small cake and a group photo with the airplane behind the pilot are classics.</li><li><strong>Capture the salute.</strong> Someone on the ground can film the water arch while family on board films from the windows.</li><li><strong>Keep the logbook story.</strong> First solo, first job, first time in the left seat, final flight: those dates make a meaningful keepsake.</li><li><strong>Give a gift that marks the whole career,</strong> not just the last day. A framed piece with milestone years hangs in the study long after the cake is gone.</li></ul>"),
  ],
  "faq": [
   ("What does fini flight mean?", "A fini flight is a pilot's final flight with a unit, an aircraft or before retirement. Fini comes from the French word for finished, and the term comes from military aviation."),
   ("Why do airport fire trucks spray water on planes?", "The water salute, an arch of water from two fire trucks, is a sign of respect. It marks occasions like a pilot's retirement, an air traffic controller's retirement, or the first or last flight of an airline or aircraft type at an airport."),
   ("Can family fly on a pilot's final flight?", "Often, yes. Policies vary by airline, but many retiring captains bring family along, and some airlines offer them confirmed seats. Check with the airline ahead of time."),
   ("What age do airline pilots have to retire?", "In the United States, pilots flying for airlines under Part 121 must stop at age 65 under the Fair Treatment for Experienced Pilots Act of 2007."),
  ],
  "products": ["pilot_retire_canvas", "atc_canvas", "blueprint_canvas"],
  "pitch": "Planning a fini flight celebration? These personalized retirement gifts from our shop mark a whole career in aviation, from first solo to final flight.",
 },
 {
  "slug": "router-bit-profiles-guide",
  "trade": "woodworkers",
  "title": "Router Bit Profiles Guide for Beginners: Roundover, Chamfer, Cove, Ogee and More",
  "desc": "A beginner's guide to common router bit profiles: straight, rabbet, roundover, chamfer, cove, ogee and flush trim, what each one is for, plus feed direction and safety tips.",
  "h1": "Router Bit Profiles: A Beginner's Guide",
  "intro": "<p>A router can cut grooves, shape edges and trim parts to match a template, but only if you grab the right bit. Here are the most common router bit profiles, what each one does, and a few tips that make routing safer and cleaner.</p>",
  "sections": [
   ("Common profiles", """<table><thead><tr><th>Bit</th><th>What it does</th><th>Good for</th></tr></thead><tbody>
<tr><td><strong>Straight</strong></td><td>Cuts flat-bottomed grooves</td><td>Dados, grooves, mortises</td></tr>
<tr><td><strong>Rabbet</strong></td><td>Cuts a step along an edge</td><td>Cabinet backs, joinery</td></tr>
<tr><td><strong>Roundover</strong></td><td>Rounds a sharp edge</td><td>Tabletops, shelves, kids' furniture</td></tr>
<tr><td><strong>Chamfer</strong></td><td>Cuts a flat bevel, often 45&deg;</td><td>Crisp, simple edge details</td></tr>
<tr><td><strong>Cove</strong></td><td>Cuts a concave curve</td><td>Decorative edges and trim</td></tr>
<tr><td><strong>Ogee</strong></td><td>Cuts a classic S-shaped curve</td><td>Traditional tabletops and molding</td></tr>
<tr><td><strong>Flush trim</strong></td><td>Trims an edge to match a template or face</td><td>Template work, laminate, edge banding</td></tr>
</tbody></table>"""),
   ("Bearings, shanks and carbide", "<ul><li><strong>Bearing-guided bits</strong> ride along the edge of your workpiece or template, so they're the easiest to use freehand.</li><li><strong>1/2-inch shanks</strong> are stiffer and vibrate less than 1/4-inch shanks. Use them for larger bits when your router accepts them.</li><li><strong>Carbide-tipped bits</strong> stay sharp much longer than steel in hardwoods and plywood.</li></ul>"),
   ("Feed direction and safety", "<ul><li><strong>Handheld router:</strong> move counterclockwise around the outside edges of a workpiece, so the bit pulls against your push rather than running away.</li><li><strong>Router table:</strong> feed the work from right to left, against the bit's rotation.</li><li><strong>Take light passes.</strong> Several shallow cuts are cleaner and safer than one deep one.</li><li><strong>Wear eye and hearing protection,</strong> and unplug the router before changing bits.</li></ul>"),
  ],
  "faq": [
   ("What router bit should a beginner buy first?", "A roundover bit and a straight bit cover a lot of beginner projects. A flush trim bit is next if you plan to use templates."),
   ("What is the difference between a cove and a roundover bit?", "A roundover bit rounds over an edge into a convex curve, while a cove bit cuts a concave, scooped curve into the edge."),
   ("Which way do you move a router?", "With a handheld router, move counterclockwise around outside edges. On a router table, feed the work from right to left."),
  ],
  "products": ["mbh_apron", "mt_hoodie", "apron"],
  "pitch": "Shopping for someone who loves the shop? These woodworking gifts from our Etsy store are made for people who love sawdust.",
 },
]

CSS = """
:root{--ink:#18212b;--paper:#f7f4ee;--card:#fffdf9;--brass:#a87b32;--brass-soft:#efe4cf;--muted:#6b6f72;--rule:#e2dccf;--serif:'Fraunces',Georgia,serif;--sans:'Inter',system-ui,-apple-system,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:400 17px/1.75 var(--sans);color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased}
a{color:var(--ink);text-decoration-color:var(--brass);text-underline-offset:3px}a:hover{color:var(--brass)}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 28px}
main.wrap{max-width:760px;padding-bottom:72px}main.wide{max-width:none}
.top{border-bottom:1px solid var(--rule);background:var(--paper)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-top:16px;padding-bottom:16px}
.brand{display:inline-flex;align-items:center;gap:16px;font:600 26px/1 var(--serif);letter-spacing:-.01em;color:var(--ink);text-decoration:none}.brand em{font-style:italic;font-weight:400;color:var(--brass)}
header nav{display:flex;align-items:center;gap:28px}
header nav a{color:var(--ink);text-decoration:none;font:500 13px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase}
header nav a:hover{color:var(--brass)}
header nav a.shop{border:1px solid var(--ink);padding:11px 18px;border-radius:999px;transition:all .2s}
header nav a.shop:hover{background:var(--ink);color:var(--paper)}
h1,h2,h3{font-family:var(--serif);font-weight:500;color:var(--ink);letter-spacing:-.015em;line-height:1.12}
h1{font-size:clamp(36px,5vw,54px);margin:48px 0 14px;font-weight:400}
h2{font-size:30px;margin:52px 0 12px}h3{font-size:21px}
.eyebrow,.meta{font:600 12px/1.4 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--brass)}
.meta{margin:48px 0 0}.meta a{color:var(--brass);text-decoration:none}
main.wrap>h1+p,.lead{font-size:20px;line-height:1.6;color:#3b4148}
.code{font:500 18px/1.5 ui-monospace,Menlo,monospace;background:var(--ink);color:#f1dcae;padding:18px 20px;border-radius:10px;overflow-x:auto}
code{font:500 .88em ui-monospace,Menlo,monospace;background:var(--brass-soft);padding:2px 6px;border-radius:4px}
table{width:100%;border-collapse:collapse;margin:20px 0;font-size:15px;background:var(--card);border:1px solid var(--rule);border-radius:10px;overflow:hidden}
th,td{padding:13px 16px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
tr:last-child td{border-bottom:0}
th{background:#f0ebe0;font:600 11px/1.4 var(--sans);text-transform:uppercase;letter-spacing:.14em;color:var(--muted)}
.small{font-size:13px;color:var(--muted)}
.sw{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:8px;vertical-align:-2px;border:1px solid #0002}
.toc{border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);padding:20px 0;margin:32px 0}
.toc strong{font:600 12px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--brass)}
.toc ul{margin:10px 0 0;padding:0;list-style:none;columns:2;column-gap:32px}.toc li{margin:4px 0;font-size:15px}
.toc a{text-decoration:none}.toc a:hover{text-decoration:underline}
.faq h3{font-size:20px;margin:26px 0 6px}
.shopbox{border-top:1px solid var(--rule);padding:40px 0 0;margin:64px 0 0}
.shopbox h2{margin-top:0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:24px;margin-top:20px}
.card{display:flex;flex-direction:column;text-decoration:none;color:var(--ink)}
.card img{aspect-ratio:1/1;object-fit:cover;border-radius:8px;background:#ece6da;transition:transform .35s ease}
.card:hover img{transform:scale(1.02)}
.card-name{font:500 17px/1.35 var(--serif);padding:14px 0 4px}
.card-cta{font:600 11px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--brass)}
.hero{padding:88px 0 72px;border-bottom:1px solid var(--rule);text-align:center}
.hero h1{font-size:clamp(40px,6.5vw,72px);max-width:880px;margin:18px auto 22px;line-height:1.04}
.hero h1 em{font-style:italic;color:var(--brass)}
.hero .lead{max-width:620px;margin:0 auto 34px}
.btns{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.btn{font:600 13px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;text-decoration:none;padding:16px 26px;border-radius:999px;border:1px solid var(--ink)}
.btn.solid{background:var(--ink);color:var(--paper)}.btn.solid:hover{background:var(--brass);border-color:var(--brass);color:#fff}
.btn:hover{color:var(--brass)}
.section{padding:64px 0}.section-head{display:flex;justify-content:space-between;align-items:end;gap:16px;margin-bottom:28px;flex-wrap:wrap}
.section-head h2{margin:6px 0 0}.section-head a{font:600 12px var(--sans);letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:var(--brass)}
.gcards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.gcard{background:var(--card);border:1px solid var(--rule);border-radius:12px;padding:30px 28px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:10px;transition:background .2s}
.gcard:hover{background:#fff;border-color:var(--brass);box-shadow:0 10px 30px -18px #18212b55}.gcard h3{margin:0;font-size:23px}.gcard p{margin:0;color:var(--muted);font-size:15px;line-height:1.6}
.gcard .go{margin-top:auto;padding-top:8px;font:600 11px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--brass)}
.gcard{padding:0;overflow:hidden}.gcard img{aspect-ratio:1392/800;object-fit:cover;width:100%;transition:transform .4s ease}.gcard:hover img{transform:scale(1.03)}
.gbody{padding:24px 26px 28px;display:flex;flex-direction:column;gap:10px;flex:1}
.hero-img{margin:32px calc(50% - min(48vw,520px)) 36px;}
.hero-img img{width:100%;aspect-ratio:1392/800;object-fit:cover;border-radius:14px}
.fig{margin:36px 0}.fig svg{width:100%;height:auto;display:block}
.fig figcaption{font-size:13px;color:var(--muted);margin-top:10px;text-align:center;font-style:italic;font-family:var(--serif)}
.trade{margin:56px 0}.trade>p{color:var(--muted);margin-top:0}
.band{background:var(--ink);color:#e9e3d6;padding:64px 0}
.band h2{color:#fff;margin-top:6px}.band .card{color:#fff}.band .card-cta{color:#e0b56a}
footer{border-top:1px solid var(--rule);margin-top:0;padding:48px 0;font-size:14px;color:var(--muted)}
footer .brand{font-size:20px;margin-bottom:12px}.brand img{display:block;flex:none}
footer a{color:var(--ink)}footer .small{color:var(--muted)}
.list{list-style:none;padding:0}.list li{margin:12px 0}
@media(max-width:640px){.wrap{padding:0 20px}header nav{gap:16px}header nav a{font-size:12px;letter-spacing:.08em}header nav a.shop{padding:9px 14px}.brand{font-size:21px;gap:12px}.brand img{width:64px;height:64px}
.hero{padding:56px 0 48px}.toc ul{columns:1}h2{font-size:26px}.section{padding:48px 0}}
"""

FAV = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#14253d"/><path d="M12 40h40v6H12zM18 22h28v14H18z" fill="#e8b04b"/></svg>"""

def write(rel, text):
    f = OUT / rel.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

def build():
    if OUT.exists():
        import shutil; shutil.rmtree(OUT)
    write("assets/style.css", CSS.strip())
    write("assets/favicon.svg", FAV)
    write(".nojekyll", "")
    import shutil as _sh
    (OUT/"assets/img").mkdir(parents=True, exist_ok=True)
    for _f in list(Path("img_src").glob("*.webp"))+[Path("img_src/logo.svg")]: _sh.copy(_f, OUT/"assets/img"/_f.name)
    write("googlec83941e27e14c896.html", "google-site-verification: googlec83941e27e14c896.html")
    urls = [("/", SITE_UPDATED), ("/guides/", SITE_UPDATED), ("/about/", TODAY)]
    for a in ARTICLES:
        path = f"/guides/{a['slug']}/"
        d = a.get("date", TODAY)
        urls.append((path, d))
        trade_name = TRADES[a["trade"]][0]
        toc = "".join(f"<li><a href='#s{i}'>{esc(h)}</a></li>" for i,(h,_) in enumerate(a["sections"]))
        secs = "".join(f"<h2 id='s{i}'>{esc(h)}</h2>{b}" for i,(h,b) in enumerate(a["sections"]))
        faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(ans)}</p>" for q,ans in a["faq"])
        cards = "".join(card(k) for k in a["products"])
        body = (f"<p class='meta'><a href='/guides/'>Guides</a> &rsaquo; {esc(trade_name)} &middot; Updated {d}</p>"
                f"<h1>{esc(a['h1'])}</h1>"
                f"<figure class='hero-img'><img src='/assets/img/{a['slug']}.webp' alt='{esc(HERO_ALT[a['slug']])}' width='1392' height='800' fetchpriority='high'></figure>"
                f"{a['intro']}"
                f"<nav class='toc' aria-label='Contents'><strong>In this guide</strong><ul>{toc}<li><a href='#faq'>FAQ</a></li></ul></nav>"
                f"{FIGS[a['slug']]()}{secs}<section class='faq'><h2 id='faq'>Frequently asked questions</h2>{faq}</section>"
                f"<section class='shopbox'><h2>Gifts from our shop</h2><p>{esc(a['pitch'])}</p><div class='cards'>{cards}</div></section>")
        first_img = f"{BASE}/assets/img/{a['slug']}.webp"
        jsonld = [
          {"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],
           "datePublished":d,"dateModified":d,"mainEntityOfPage":BASE+path,
           "author":{"@type":"Organization","name":"WorkbenchGoodsCo","url":SHOP},
           "publisher":{"@type":"Organization","name":"WorkbenchGoodsCo","url":BASE}},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a["faq"]]},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Guides","item":BASE+"/guides/"},
            {"@type":"ListItem","position":2,"name":a["h1"],"item":BASE+path}]},
        ]
        write(path + "index.html", page(a["title"], a["desc"], path, body, jsonld, first_img))

    # guides index grouped by trade
    groups = ""
    for t,(name,blurb) in TRADES.items():
        items = "".join(gcard(a) for a in ARTICLES if a["trade"]==t)
        if items: groups += f"<section class='trade' id='{t}'><p class='eyebrow'>{esc(name)}</p><h2 style='margin-top:4px'>{esc(name)}</h2><p>{esc(blurb)}</p><div class='gcards'>{items}</div></section>"
    write("guides/index.html", page("Guides and Cheat Sheets for Pilots, Electricians, Mechanics and Woodworkers | WorkbenchGoodsCo",
        "Free quick-reference guides for student pilots, apprentice electricians, DIY mechanics and woodworkers, from the makers of WorkbenchGoodsCo gifts.",
        "/guides/", f"<div class='wrap'><p class='meta'>The Library</p><h1>Guides and Cheat Sheets</h1><p class='lead'>Free quick references for the trades and hobbies we make gifts for.</p>{groups}</div>", wide=True))

    # home
    latest = "".join(gcard(a) for a in sorted(ARTICLES[::-1], key=lambda a: a.get("date", TODAY), reverse=True)[:6])
    shopcards = "".join(card(k) for k in ["tail_hat","sparky_hat","jomp_hoodie","apron"])
    home = (f"<section class='hero'><div class='wrap'><p class='eyebrow'>Field guides &amp; gifts for the trades</p>"
            f"<h1>For people who work <em>with their hands</em></h1>"
            f"<p class='lead'>Free cheat sheets for pilots, electricians, mechanics and woodworkers, plus original gifts from our Etsy shop.</p>"
            f"<div class='btns'><a class='btn solid' href='/guides/'>Browse the guides</a><a class='btn' href='{SHOP}' rel='noopener'>Shop on Etsy</a></div></div></section>"
            f"<section class='section'><div class='wrap'><div class='section-head'><div><p class='eyebrow'>The Library</p><h2>Latest guides</h2></div><a href='/guides/'>All guides &rarr;</a></div><div class='gcards'>{latest}</div></div></section>"
            f"<section class='band'><div class='wrap'><div class='section-head'><div><p class='eyebrow' style='color:#e0b56a'>From the shop</p><h2>Popular gifts</h2></div><a href='{SHOP}' rel='noopener' style='color:#e0b56a'>See everything on Etsy &rarr;</a></div><div class='cards'>{shopcards}</div></div></section>")
    write("index.html", page("WorkbenchGoodsCo | Guides and Gifts for Pilots, Electricians, Mechanics and Woodworkers",
        "Free cheat sheets and gift ideas for pilots, electricians, mechanics and woodworkers from WorkbenchGoodsCo, an Etsy shop of funny, original trade gifts.",
        "/", home, wide=True, jsonld=[{"@context":"https://schema.org","@type":"Organization","name":"WorkbenchGoodsCo","url":BASE,
        "sameAs":[SHOP,"https://www.pinterest.com/workbenchgoods/"]}]))

    # about
    about = (f"<h1>About WorkbenchGoodsCo</h1><p>WorkbenchGoodsCo is an Etsy shop of funny, original gifts for people who work with their hands: student pilots and aircraft owners, apprentice and journeyman electricians, mechanics and car people, and woodworkers of every skill level.</p>"
             f"<p>Many of our designs are personalized with a name, tail number, airport or shop name. Each item is made to order by our production partners in the US and shipped straight to you.</p>"
             f"<p>This site shares the quick-reference guides we make for each trade. They're free to use, save and share.</p>"
             f"<p><a href='{SHOP}' rel='noopener'>Visit the shop on Etsy &rarr;</a></p>")
    write("about/index.html", page("About WorkbenchGoodsCo", "WorkbenchGoodsCo makes funny, original, often personalized gifts for pilots, electricians, mechanics and woodworkers, sold on Etsy.", "/about/", about))

    write("404.html", page("Page not found | WorkbenchGoodsCo", "Page not found.", "/404.html",
        "<h1>Page not found</h1><p>Try the <a href='/guides/'>guides</a> or <a href='/'>home page</a>.</p>"))

    # sitemap, robots, llms.txt
    sm = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>" for u,d in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    lines = ["# WorkbenchGoodsCo", "",
      "> Funny, original and personalized gifts for pilots, electricians, mechanics and woodworkers, sold on Etsy, plus free quick-reference guides for each trade.", "",
      f"Shop: {SHOP}", "Pinterest: https://www.pinterest.com/workbenchgoods/", "",
      "## Shop categories",
      f"- [Aviation gifts]({SHOP}/?section_id=61007695): personalized tail number hats, airport diagram posters, sectional chart mugs, airplane blueprint wall art, pilot hoodies and stickers",
      f"- [Electrician gifts]({SHOP}/?section_id=61106533): journeyman hats, funny electrician shirts and trucker hats, hard hat stickers",
      f"- [Mechanic gifts]({SHOP}/?section_id=61106537): project car hoodies and shirts, personalized garage signs and shirts, tumblers and sticker sheets",
      f"- [Woodworking gifts]({SHOP}/?section_id=60899609): personalized shop aprons, joinery chart shirts and hoodies, woodworker hats and mugs",
      "", "## Guides"]
    for a in ARTICLES:
        lines.append(f"- [{a['h1']}]({BASE}/guides/{a['slug']}/): {a['desc']}")
    lines += ["", "## Optional", f"- [About]({BASE}/about/)"]
    write("llms.txt", "\n".join(lines) + "\n")

if __name__ == "__main__":
    build()
    print("built", sum(1 for _ in OUT.rglob('*') if _.is_file()), "files")
