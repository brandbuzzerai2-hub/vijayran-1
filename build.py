#!/usr/bin/env python3
"""
Static site generator for The Vijayran Palace.
Authentic architecture & motion system based on user-provided vijayran-palace-landing-page:
- Newsreader editorial serif display + Hanken Grotesk / Brandon Grotesque
- Minimalist palette: Alabaster #F3EEE7, Tint #E7E1D7, Deep Charcoal Ink #2F2B27, Gold #D7B46A
- Framed video hero with Ken Burns zoom & line-masked headline
- Hand-drawn courtyard architectural sketch with SVG mask drawing and animated flying bird
- Duo photo grid with curtain reveals
- Pinned horizontal scroll rail for Stays with drag slider & progress bar
- The Palace Chronicle interactive chapters with sticky stage crossfade
- A Day at the Palace horizontal expandable accordion strip (Dawn to Night)
- Weddings & Events with venue breakdown & dotted leaders
- Animated counter reviews (4.5 Tripadvisor)
- Heritage Territory with animated distance counters & watercolor map
- Live weather observatory widget & Instagram feed widget & moving gallery ribbon
- Multi-page routing for all rooms & inner experiences
"""

import os, html, json

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.royalquestresorts.com/"
LIVE = "https://www.royalquestresorts.com/wp-content/uploads/"
BOOK = "https://www.swiftbook.io/inst/#home?propertyId=622MTqtrrTvISYL6ULEQBTI2zhv8o6h6TcrQI2OTA=&JDRN=Y"
PHONE_ROOMS, PHONE_EVENTS = "+91 99998 22609", "+91 9999163809"
TEL_ROOMS, TEL_EVENTS = "+919999822609", "+919999163809"
EMAIL, EMAIL_SALES = "resv@royalquestresorts.com", "sales@royalquestresorts.com"
ADDRESS = "NH-8, Kukas, Village Kacherawala, Jaipur, Rajasthan 302028, India"
ADDRESS_OLD = "NH-8, Kukas, Village Kacherawala, Jaipur, Rajasthan, India, 302028."
IG_URL = "https://www.instagram.com/vijayranresorts/"

e = html.escape

class P:
    R = ""

def u(slug=""):
    return P.R + (slug + "/" if slug else "")

def img(path, alt="", cls="", eager=False):
    lz = "" if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{P.R}media/wp-content/uploads/{path}" data-live="{LIVE}{path}" '
            f'onerror="if(this.dataset.live){{this.src=this.dataset.live;this.removeAttribute(\'data-live\')}}" '
            f'alt="{e(alt)}"{lz} decoding="async">')

ICONS = {
 "Instagram": '<svg viewBox="0 0 24 24"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.5a1 1 0 1 1 0 2 1 1 0 0 1 0-2z"/></svg>',
 "Facebook": '<svg viewBox="0 0 24 24"><path d="M14 8V6.5c0-.8.2-1.5 1.5-1.5H17V2h-2.6C11.6 2 11 3.9 11 5.9V8H9v3h2v11h3V11h2.4l.6-3z"/></svg>',
 "YouTube": '<svg viewBox="0 0 24 24"><path d="M22 8.2s-.2-1.6-.9-2.3c-.8-.9-1.8-.9-2.2-1C15.8 4.7 12 4.7 12 4.7s-3.8 0-6.9.2c-.4.1-1.4.1-2.2 1C2.2 6.6 2 8.2 2 8.2S1.8 10 1.8 12v1.7c0 1.8.2 3.6.2 3.6s.2 1.6.9 2.3c.8.9 1.9.9 2.4 1 1.7.2 6.7.2 6.7.2s3.8 0 6.9-.3c.4 0 1.4-.1 2.2-1 .7-.7.9-2.3.9-2.3s.2-1.8.2-3.6V12c0-1.9-.2-3.8-.2-3.8zM9.9 15.3V8.9l6 3.2z"/></svg>',
 "Pinterest": '<svg viewBox="0 0 24 24"><path d="M12.2 2C6.7 2 4 5.9 4 9.2c0 2 .8 3.7 2.3 4.4.3.1.5 0 .6-.3l.2-.9c.1-.3 0-.4-.2-.7-.5-.6-.8-1.3-.8-2.4 0-3.1 2.3-5.8 6-5.8 3.3 0 5.1 2 5.1 4.7 0 3.5-1.6 6.5-3.9 6.5-1.3 0-2.2-1-1.9-2.3.4-1.5 1.1-3.2 1.1-4.3 0-1-.5-1.8-1.6-1.8-1.3 0-2.3 1.3-2.3 3.1 0 1.1.4 1.9.4 1.9L7.5 18c-.4 1.8-.1 4 0 4.2 0 .1.2.2.3.1.1-.1 1.4-1.8 1.9-3.4l.7-2.8c.4.7 1.4 1.3 2.6 1.3 3.4 0 5.7-3.1 5.7-7.3C18.7 5 16.1 2 12.2 2z"/></svg>',
 "X": '<svg viewBox="0 0 24 24"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.3L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg>',
}
SOCIAL = [("Instagram", "https://instagram.com/vijayranresorts?utm_medium=copy_link"),
          ("Facebook", "https://www.facebook.com/vijayranresorts/"),
          ("Pinterest", "https://in.pinterest.com/vijayranresorts/_created/"),
          ("YouTube", "https://www.youtube.com/channel/UCkOLuu3C4PpCjX_KS8nZ5zg"),
          ("X", "https://twitter.com/vijayranresorts")]

ROOMS = [
 dict(slug="presidential-villas", name="Presidential Villas", short="Private pool & garden", count="5 villas",
  hero="2021/05/img01.jpg", card="2021/04/Villa-Master-Room.jpg", img_rel="assets/img/Villa-Master-Room.jpg",
  desc="Our Presidential Villa provides the world-class experience of finest luxuries and supreme comfort. The tasteful interiors, finest tapestry, lavish furniture and aesthetically pleasing art décor take you into a new world where you cannot help but fall in love with The Vijayran Palace."),
 dict(slug="terrace-haveli-suites", name="Terrace Haveli Suites", short="Sunset terraces & outdoor dining", count="5 suites",
  hero="2021/05/tr-02.jpg", card="2021/04/Haveli-Terrace-Suite.jpg", img_rel="assets/img/Haveli-Terrace-Suite.jpg",
  desc="Beautiful sunset, refreshing weather and gorgeous green surroundings: a spectacular view to die for, right from the terrace of your Haveli Suite. Embracing the atithi devo bhavah feel of Indian hospitality, The Vijayran Palace brings you its finest Terrace Haveli Suites."),
 dict(slug="courtyard-haveli-suites", name="Courtyard Haveli Suites", short="Private garden courtyards", count="11 suites · 1,345 sq ft",
  hero="2021/05/cou-01.jpg", card="2021/04/Haveli-Suite-Room.jpg", img_rel="assets/img/Haveli-Suite-Room.jpg",
  desc="If you ever wondered how a king would feel sitting in an expansive courtyard right beside his majestic room deciding what to have for dinner, book The Vijayran Palace's Courtyard Haveli Suite: the perfect blend of glorious old-world charm and modern amenities."),
 dict(slug="balcony-haveli-suites", name="Balcony Haveli Suites", short="Aangan-style courtyards & sunrise views", count="6 suites · 800 sq ft",
  hero="2021/05/bl-03.jpg", card="2021/04/Balcony-Haveli-Suites.jpg", img_rel="assets/img/Balcony-Haveli-Suites.jpg",
  desc="The Vijayran Palace offers Balcony Haveli Suites for guests who wish to enjoy the drizzles in a capacious aangan-style courtyard attached within their own suite. Enjoy the rain, cool breeze, mesmerising dusks and dawn."),
 dict(slug="jharoka-haveli-suites-2", name="Jharoka Haveli Suites", short="Hand-carved jharokas", count="4 suites · 600 sq ft",
  hero="2021/05/jslide1.jpg", card="2021/04/Jharoka-Haveli-Suites.jpg", img_rel="assets/img/Jharoka-Haveli-Suites.jpg",
  desc="Ever seen those Mughal art paintings where the beautiful queen and her king stand in beautifully carved Jharokas, lost in the sonnets sung by nature? You can be that King or Queen at The Vijayran Palace's Jharoka Haveli Suites."),
 dict(slug="haveli-room-twin-bed", name="Haveli Room Twin Bed", short="Twin-bed rooms, thoughtfully priced", count="4 rooms · 450 sq ft",
  hero="2021/05/havali.jpg", card="2021/04/Haveli-Room-with-Twin-Bed.jpg", img_rel="assets/img/Haveli-Room-with-Twin-Bed.jpg",
  desc="On a slightly tight budget yet want a luxurious feel? For The Vijayran Palace all its guests are special. Book the Haveli Room with twin spring beds that cuddle you to sleep with monarch-like comfort."),
]

GALLERY = [
 "2021/06/Main-Gate.jpg", "2021/06/g11.jpg", "2021/06/g10.jpg", "2021/06/g9.jpg",
 "2021/06/g8.jpg", "2021/06/g7-scaled.jpg", "2021/06/g6.jpg", "2021/06/g5.jpg",
 "2021/06/g4.jpg", "2021/06/g3.jpg", "2021/06/g2.jpg"
]
GALLERY_ALT = [
 "Main gate of The Vijayran Palace", "Pre-wedding shoot at The Vijayran Palace", "Wedding palace in Rajasthan",
 "Day outing at The Vijayran Palace", "Pre-wedding shoot location", "Heritage architecture",
 "Wedding venue", "Wedding celebrations", "Destination wedding in Jaipur",
 "The Vijayran Palace by Royal Quest Resorts", "Destination wedding"
]

def header():
    return f"""<header id="hd">
  <div class="hl">
    <button class="mb" onclick="ov.classList.add('open')" aria-label="Open navigation menu">
      <i></i><span>Menu</span>
    </button>
    <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6"/><path d="M13 13l5 5"/></svg>
  </div>
  <a class="logo" href="{u()}" aria-label="The Vijayran Palace Home">
    <img src="{P.R}assets/img/logo-gold.svg" alt="The Vijayran Palace By Royal Quest Resorts">
  </a>
  <div class="hr">
    <div class="book_wrapper">
      <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Reserve</a>
    </div>
  </div>
</header>

<nav class="ov" id="ov" aria-label="Fullscreen Navigation">
  <button class="mb x" onclick="ov.classList.remove('open')" aria-label="Close navigation">Close ✕</button>
  <div class="l">
    <a href="{u('accommodation')}">Stays</a>
    <a href="{u()}#palace">The Palace</a>
    <a href="{u()}#day">A Day at the Palace</a>
    <a href="{u('best-destination-wedding-venues-in-jaipur')}">Weddings &amp; Events</a>
    <a href="{u()}#territory">Heritage Territory</a>
    <a href="{u('resort-near-jaipur-for-day-outing')}">Day Outing</a>
    <a href="{u('get-in-touch-resort-in-kukas-jaipur')}">Contact</a>
  </div>
  <div class="r" style="background:#c8b79b url({P.R}assets/img/Main-Gate.jpg) center/cover"></div>
</nav>"""

def footer():
    ribbon_figs = "".join(f'<div class="ribbon_card">{img(p, a)}</div>' for p, a in zip(GALLERY, GALLERY_ALT))
    soc = "".join(f'<a href="{h}" aria-label="{n}" target="_blank" rel="noopener">{ICONS[n]}</a>' for n, h in SOCIAL)
    return f"""
<section class="bottom_image_ribbon" aria-label="Palace Gallery Ribbon">
  <div class="ribbon_header">
    <span>The Vijayran Palace · Kukas, Jaipur</span>
    <i></i>
  </div>
  <div class="ribbon_wrapper">
    <div class="ribbon_track">{ribbon_figs}</div>
    <div class="ribbon_track" aria-hidden="true">{ribbon_figs}</div>
  </div>
</section>

<footer id="contact" style="background:var(--ink);color:var(--bg);padding:110px var(--g) 36px">
  <div class="fg" style="display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:60px;padding-bottom:70px;border-bottom:1px solid rgba(243,238,231,.18)">
    <div>
      <p class="lab" style="color:rgba(243,238,231,.55)">Contact</p>
      <h2 class="sp" style="font-size:clamp(34px,3.6vw,56px);font-weight:200;max-width:480px;margin-top:14px;color:var(--bg)">Let us plan your <span style="color:var(--gold)">stay</span></h2>
      <form class="nl" onsubmit="event.preventDefault(); this.innerHTML='<p style=\'color:var(--gold);padding:12px 0\'>Thank you for subscribing.</p>';">
        <input type="email" required placeholder="Stay connected with Vijayran" aria-label="Email address">
        <button type="submit">Subscribe</button>
      </form>
    </div>
    <div>
      <p class="lab" style="color:rgba(243,238,231,.55)">Reservations</p>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a>
      <a href="{BOOK}" target="_blank" rel="noopener" style="color:var(--gold);margin-top:16px;display:inline-block">Book Online →</a>
    </div>
    <div>
      <p class="lab" style="color:rgba(243,238,231,.55)">Weddings &amp; events</p>
      <a href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a>
      <a href="tel:{TEL_EVENTS}">{PHONE_EVENTS}</a>
      <a href="{u('best-destination-wedding-venues-in-jaipur')}" style="color:var(--gold);margin-top:16px;display:inline-block">Plan Celebration →</a>
    </div>
    <div>
      <p class="lab" style="color:rgba(243,238,231,.55)">Address</p>
      <p>{ADDRESS}</p>
      <div style="margin-top:20px;display:flex;gap:14px">{soc}</div>
    </div>
  </div>
  <div class="fb" style="display:flex;justify-content:space-between;align-items:end;gap:40px;padding-top:60px;flex-wrap:wrap">
    <img src="{P.R}assets/img/logo-white.svg" alt="The Vijayran Palace" style="height:56px">
    <p style="font-size:12px;color:rgba(243,238,231,.5)">© 2026 Royal Quest Resorts. All rights reserved. The Vijayran Palace · Kukas, Jaipur</p>
  </div>
</footer>"""

def page(path, title, desc, body):
    depth = path.count("/")
    P.R = "../" * depth
    canon = SITE + (path[:-10] if path.endswith("index.html") else path)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,200..500;1,6..72,200..500&family=Hanken+Grotesk:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="icon" href="{P.R}assets/img/logo-gold.svg">
<link rel="stylesheet" href="{P.R}assets/css/site.css">
</head>
<body>
{header()}
<main id="main">
{body}
</main>
{footer()}
<script src="{P.R}assets/js/vendor/gsap.min.js"></script>
<script src="{P.R}assets/js/vendor/ScrollTrigger.min.js"></script>
<script src="{P.R}assets/js/vendor/lenis.min.js"></script>
<script src="{P.R}assets/js/site.js"></script>
</body>
</html>"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)

def build():
    # ---------- HOMEPAGE ----------
    P.R = ""

    # Stays cards for pinned horizontal rail
    stays_rail_cards = "".join(f"""
      <div class="cd">
        <div class="ph"><div class="pi" style="background-image:url({P.R}{r['img_rel']})"></div></div>
        <p class="lab" style="margin-top:20px">{r['count']}</p>
        <h3>{r['name']}</h3>
        <p>{r['short']}</p>
        <a class="ul" href="{u(r['slug'])}">Discover more</a>
      </div>""" for r in ROOMS)

    ig_tiles = "".join(f"""
      <a class="ig_tile {'hide' if i > 12 else ''}" href="{IG_URL}" target="_blank" rel="noopener">
        <img src="assets/img/ig/{i:02d}.jpg" alt="Instagram post {i}">
      </a>""" for i in range(1, 21))

    home_body = f"""
<!-- Hero Section -->
<div id="top" class="hero">
  <div class="frame">
    <video autoplay muted loop playsinline poster="assets/img/Main-Gate.jpg">
      <source src="assets/img/hero.mp4" type="video/mp4">
      <source src="media/wp-content/uploads/2021/04/TheVijayranPalaceJaipurnew.mp4" type="video/mp4">
    </video>
    <div class="hero_telemetry">
      <span class="hero_telemetry_dot"></span>
      <span>27.0167° N, 75.8833° E · 485M ELEVATION · ARAVALLI RANGE</span>
    </div>
    <h1 class="sp">Where dreams come true, and once-in-a-lifetime <em>memories</em> are born.</h1>
  </div>
  <div class="cap">
    <div>
      <p class="lab">The Vijayran Palace · Kukas, Jaipur</p>
      <h2>A royal sanctuary in the Aravalli foothills</h2>
      <a class="ul" href="#palace">Discover more</a>
    </div>
    <div class="rt">
      <p class="lab">Reservations</p>
      <a href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a>
    </div>
  </div>
</div>

<!-- Statement Section with Architectural Pen Sketch & Flying Bird -->
<section class="lp_section">
  <div class="st">
    <p class="lab rv">The Royal Sanctuary</p>
    <h2 class="sp" style="margin-top:28px">A palace for the <span class="m">romantic</span>, the celebrant, and those in search of <span class="m">stillness.</span></h2>
    <p class="rv">Soaring yellow-sandstone chhatris, hand-carved jharokha balconies and tranquil Mughal courtyards, twelve kilometres north of Amber Fort and a world away from the city.</p>
    <a class="ul rv" href="{u('about-us-luxury-resort-of-jaipur')}">Our story</a>
    <div id="skw">
      <svg class="sk" viewBox="0 0 1376 774" role="img" aria-label="Pen sketch of a Vijayran Palace courtyard">
        <defs>
          <mask id="skm" maskUnits="userSpaceOnUse" x="0" y="0" width="1376" height="774">
            <g id="skg" stroke="#fff" fill="none" stroke-width="96" stroke-linecap="round"></g>
          </mask>
        </defs>
        <image href="assets/img/courtyard-sketch.png" width="1376" height="774" mask="url(#skm)" preserveAspectRatio="xMidYMid meet"/>
        <g id="bird">
          <g class="fl">
            <image href="assets/img/bird.png" x="712" y="323" width="62" height="41"/>
          </g>
        </g>
      </svg>
    </div>
  </div>
</section>

<!-- Duo Grid with Curtain Reveal -->
<section class="lp_section" style="padding-top:0">
  <div class="duo">
    <div>
      <div class="ph fr"><div class="pi" style="background-image:url(assets/img/Villa-Master-Room.jpg)"></div></div>
      <div class="cp">
        <p class="lab">Accommodation</p>
        <h3>Thirty-five villas, suites and rooms</h3>
        <p>Set around courtyards, terraces and gardens. Each offers a different way of living like royalty.</p>
        <a class="ul" href="{u('accommodation')}">Discover more</a>
      </div>
    </div>
    <div>
      <div class="ph fr"><div class="pi" style="background-image:url(assets/img/ambertallpool-img.jpg)"></div></div>
      <div class="cp">
        <p class="lab">Ambar Taal</p>
        <h3>Still water, old stone</h3>
        <p>Gardens and quiet hours that set the pace of the stay.</p>
        <a class="ul" href="{u('yoga-spa-pool-luxury-resort-jaipur-rajasthan')}">Discover more</a>
      </div>
    </div>
  </div>
</section>

<!-- Pinned Horizontal Rail for Stays -->
<section id="stays" style="padding-right:0">
  <div class="rail">
    <div class="tx">
      <p class="lab">Sanctuary &amp; accommodation</p>
      <h2 class="sp">Ways to live <span class="m">like royalty</span></h2>
      <p class="rv">Six kinds of residence, from private-pool villas to a suite framed by a hand-carved jharoka.</p>
    </div>
    <div>
      <div class="sc" id="sc">
        {stays_rail_cards}
      </div>
      <div class="pr"><span id="pb"></span></div>
    </div>
  </div>
</section>

<!-- The Palace Chronicle (Chapters & Sticky Stage) -->
<section class="band lp_section" id="palace">
  <div class="chp">
    <div>
      <p class="lab">The Palace Chronicle</p>
      <h2 class="sp">A heritage palace <span class="m">woven into</span> the Aravalli hills</h2>
      <div class="cl" id="cl">
        <button class="on">
          <span class="n">I</span>
          <span class="t">Architecture</span>
          <span class="d">Royal Quest Resorts created The Vijayran Palace around a simple idea: luxury, world-class service and an atmosphere of solitude. Beyond the ceremonial Gajdwar portal, chhatri cupolas and hand-carved jharokhas rise against the ancient ridge.</span>
        </button>
        <button>
          <span class="n">II</span>
          <span class="t">Private sanctuaries</span>
          <span class="d">Thirty-five residences, from Presidential Villas with private pools and walled gardens to sunlit Terrace and Courtyard Haveli Suites of up to 1,345 sq ft.</span>
        </button>
        <button>
          <span class="n">III</span>
          <span class="t">Ambar Taal</span>
          <span class="d">The still waters of Ambar Taal and the palace gardens, where mornings are slow and evenings long.</span>
        </button>
        <button>
          <span class="n">IV</span>
          <span class="t">Courtly hospitality</span>
          <span class="d">Seven venues, a 24/7 concierge and bespoke service, in the Rajasthani tradition of welcome.</span>
        </button>
      </div>
    </div>
    <div class="stage" id="stg">
      <div class="on" style="background-image:url(assets/img/Main-Gate.jpg)"></div>
      <div style="background-image:url(assets/img/Villa-Master-Room.jpg)"></div>
      <div style="background-image:url(assets/img/ambertallpool-img.jpg)"></div>
      <div style="background-image:url(assets/img/img01.jpg)"></div>
    </div>
  </div>
</section>

<!-- A Day at the Palace (Horizontal Expandable Strip) -->
<section class="lp_section" id="day">
  <div class="dh">
    <div>
      <p class="lab">From dawn to starlight</p>
      <h2 class="sp">A day at <span class="m">the Palace</span></h2>
    </div>
    <p class="rv">Five invitations rather than an itinerary.</p>
  </div>
  <div class="strip" id="strip">
    <div class="it on">
      <div class="im" style="background-image:url(assets/img/In-Yoga-1.jpg)"></div>
      <div class="tc"><p class="lab">Dawn</p><h3>Sunrise yoga</h3><p>Begin on the lawns as the light climbs the ridge.</p></div>
    </div>
    <div class="it">
      <div class="im" style="background-image:url(assets/img/horse-img.jpg)"></div>
      <div class="tc"><p class="lab">Morning</p><h3>Marwari horse riding</h3><p>A gentle ride with the palace's Marwari horses.</p></div>
    </div>
    <div class="it">
      <div class="im" style="background-image:url(assets/img/jeep-safari.jpg)"></div>
      <div class="tc"><p class="lab">Midday</p><h3>Jeep safari</h3><p>Out into the countryside around the palace.</p></div>
    </div>
    <div class="it">
      <div class="im" style="background-image:url(assets/img/rajfolk.jpg)"></div>
      <div class="tc"><p class="lab">Evening</p><h3>A folk evening</h3><p>Music and dance in the courtyard at dusk.</p></div>
    </div>
    <div class="it">
      <div class="im" style="background-image:url(assets/img/g3.jpg)"></div>
      <div class="tc"><p class="lab">Night</p><h3>Starlit dinner</h3><p>Dinner under open skies.</p></div>
    </div>
  </div>
</section>

<!-- Weddings & Events -->
<section class="band lp_section" id="weddings">
  <div class="ph wf fr"><div class="pi" style="background-image:url(assets/img/g10.jpg)"></div></div>
  <div class="wd">
    <div class="cp">
      <p class="lab">Weddings &amp; celebrations</p>
      <h3 class="sp" style="font-size:clamp(34px,3.6vw,56px)">Seven venues. One <span class="m">unforgettable</span> day.</h3>
      <p style="margin-top:20px;color:var(--soft)">From intimate ceremonies to grand celebrations for 100 to 1,500 guests, with lawns, banquets and courtyards, and a team that plans every detail.</p>
      <div style="margin-top:28px">
        <a class="btn gold" href="tel:{TEL_EVENTS}">Enquire · {PHONE_EVENTS}</a>
      </div>
    </div>
    <div class="vl">
      <div>Vijayran Mahal Bagh<i></i><span>Featured lawn</span></div>
      <div>Rang Mahal<i></i><span>400–500 guests</span></div>
      <div>Raj Mahal Grand Banquet<i></i><span>Banquet</span></div>
      <div>Seven venues in all<i></i><span>100–1,500</span></div>
    </div>
  </div>
</section>

<!-- Reviews Counter -->
<section class="lp_section">
  <div class="rv2">
    <div class="rv">
      <div class="big" data-c="4.5">4.5</div>
      <p class="lab" style="margin-top:20px">Tripadvisor · 284 reviews</p>
    </div>
    <div>
      <q class="sp">We are so glad to have had such a positive experience at this heritage palace. <span>The staff was helpful and courteous, the swimming pool was amazing,</span> and our spacious room looked out onto a beautiful view of the hills.</q>
      <a class="ul" href="{u('best-destination-wedding-venues-in-jaipur')}" style="margin-top:36px">Read the reviews</a>
    </div>
  </div>
</section>

<!-- Heritage Territory with Watercolor Map -->
<section class="band lp_section" id="territory">
  <div class="tr">
    <div>
      <p class="lab">Heritage territory</p>
      <h2 class="sp">The Pink City, <span class="m">within reach</span></h2>
      <div class="dr">
        <div><span>Amber Fort</span><i></i><b data-c="12">12 km</b></div>
        <div><span>Jal Mahal</span><i></i><b data-c="15">15 km</b></div>
        <div><span>Hawa Mahal &amp; the Pink City</span><i></i><b data-c="19">19 km</b></div>
        <div><span>Jaipur Airport</span><i></i><b data-c="30">30 km</b></div>
      </div>
    </div>
    <div class="ph fr"><div class="pi" style="background-image:url(assets/img/map-jaipur-watercolor.webp)"></div></div>
  </div>
</section>

<!-- Live Weather Observatory Widget -->
<section class="weather_section" id="weather">
  <div class="wx_grid">
    <div>
      <span class="label">Live Weather · Kukas, Jaipur</span>
      <h2 style="font-size:clamp(28px,3.4vw,44px);margin:16px 0 20px">The weather at the palace, right now.</h2>
      <p style="max-width:48ch;font-size:15px;line-height:1.7;color:var(--text-body)">Check the sky over the Aravalli hills before you arrive: real-time temperature, wind, humidity, sunset and the five-day outlook for the resort, refreshed automatically.</p>
      <div style="margin-top:28px">
        <a href="{BOOK}" target="_blank" rel="noopener" class="btn gold">
          <span>Book Your Stay</span>
        </a>
      </div>
    </div>
    <div class="wx_card">
      <div class="wx_head">
        <span class="wx_loc">The Vijayran Palace · Kukas</span>
        <span class="wx_live_badge">Live</span>
      </div>
      <div class="wx_temp_row">
        <div class="wx_icon"></div>
        <div>
          <div class="wx_temp_val"><span class="wx_temp_num">--</span><sup>°C</sup></div>
          <div class="wx_condition">Fetching weather…</div>
        </div>
      </div>
      <div class="wx_metrics">
        <div><small>Feels like</small><b data-wx-feels>--</b></div>
        <div><small>Humidity</small><b data-wx-hum>--</b></div>
        <div><small>Wind</small><b data-wx-wind>--</b></div>
        <div><small>Sunset</small><b data-wx-sun>--</b></div>
      </div>
      <div class="wx_forecast"></div>
    </div>
  </div>
</section>

<!-- Instagram Feed Widget -->
<section class="instagram_section" id="instagram">
  <div class="ig_header">
    <div class="ig_account">
      <div class="ig_avatar"><img src="assets/img/logo-gold.svg" alt="Vijayran Crest"></div>
      <div>
        <div class="ig_name">Instagram</div>
        <div class="ig_handle">@vijayranresorts</div>
      </div>
    </div>
    <a href="{IG_URL}" target="_blank" rel="noopener" class="ul">
      <span>Follow on Instagram →</span>
    </a>
  </div>
  <div class="ig_grid">{ig_tiles}</div>
  <div style="text-align:center;margin-top:32px">
    <button class="btn" data-ig-more type="button">
      <span>Load More...</span>
    </button>
  </div>
</section>
"""

    page("index.html", "The Vijayran Palace | 5 Star Luxury Heritage Resort in Jaipur",
         "The Vijayran Palace by Royal Quest Resorts: luxury heritage resort in Jaipur, Rajasthan, with private pool villas, haveli suites and destination weddings.",
         home_body)

    # Rebuild inner pages
    for r in ROOMS:
        P.R = "../"
        room_body = f"""
        <div style="padding:140px var(--g) 80px;max-width:1200px;margin:0 auto">
          <p class="lab">{r['count']}</p>
          <h1 style="font-size:clamp(36px,4.5vw,60px);margin:16px 0 24px">{r['name']}</h1>
          <p style="max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)">{r['desc']}</p>
          <div style="margin:40px 0;max-width:1000px;aspect-ratio:16/9;overflow:hidden;border-radius:4px">
            <img src="../{r['img_rel']}" alt="{e(r['name'])}" style="width:100%;height:100%;object-fit:cover">
          </div>
          <div style="display:flex;gap:20px;align-items:center;margin-top:32px">
            <a class="btn gold" href="{BOOK}" target="_blank" rel="noopener">Check Availability</a>
            <a class="ul" href="{u('accommodation')}">← All Accommodations</a>
          </div>
        </div>"""
        page(f"{r['slug']}/index.html", f"{r['name']} | The Vijayran Palace", r['desc'], room_body)

    # Other inner pages
    P.R = "../"
    page("accommodation/index.html", "Accommodation | The Vijayran Palace", "All villas and haveli suites.",
         f"<div style='padding:140px var(--g) 80px;max-width:1320px;margin:0 auto'><p class='lab'>Sanctuary</p><h1 style='font-size:48px;margin:12px 0 40px'>Accommodation</h1><div style='display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:40px'>{stays_rail_cards}</div></div>")

    page("best-destination-wedding-venues-in-jaipur/index.html", "Destination Wedding Venues in Jaipur | The Vijayran Palace", "Weddings like kings and queens.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Weddings</p><h1 style='font-size:48px;margin:16px 0 24px'>Destination Weddings</h1><p style='max-width:60ch;font-size:16px;line-height:1.75;color:var(--soft)'>Royal tapestry, artistic decor and exotic ambience! The Vijayran Palace gifts you the amazing palace grandeur where you can choose to have a wedding like the Kings and Queens of yester-years.</p><div style='margin-top:32px'><a href='tel:{TEL_EVENTS}' class='btn gold'>Plan Celebration · {PHONE_EVENTS}</a></div></div>")

    page("resort-near-jaipur-for-day-outing/index.html", "Day Outing Resort near Jaipur | The Vijayran Palace", "Day outing packages near Jaipur.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Packages</p><h1 style='font-size:48px;margin:16px 0 24px'>Day Outing Resort in Jaipur</h1><p style='max-width:60ch;font-size:16px;line-height:1.75;color:var(--soft)'>Summer Splash Package (Day Outing) ! Inclusive of Swimming pool access, Hi Tea, Dinner (Set Menu). Price: INR 2,500++ per person. Timing: 1400hrs till 2100hrs.</p><div style='margin-top:32px'><a href='tel:{TEL_ROOMS}' class='btn gold'>Call to Book: {PHONE_ROOMS}</a></div></div>")

    page("get-in-touch-resort-in-kukas-jaipur/index.html", "Get In Touch | The Vijayran Palace", "Contact details for reservations and events.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Contact</p><h1 style='font-size:48px;margin:16px 0 24px'>Get In Touch</h1><p style='font-size:16px;line-height:1.8;color:var(--soft)'><b>Jaipur Office:</b> {ADDRESS_OLD}<br><b>Room Reservations:</b> <a href='tel:{TEL_ROOMS}' style='color:var(--gold)'>{PHONE_ROOMS}</a><br><b>Weddings / Events:</b> <a href='tel:{TEL_EVENTS}' style='color:var(--gold)'>{PHONE_EVENTS}</a><br><b>Email:</b> <a href='mailto:{EMAIL}' style='color:var(--gold)'>{EMAIL}</a></p></div>")

    page("about-us-luxury-resort-of-jaipur/index.html", "About Us | The Vijayran Palace", "About The Vijayran Palace luxury heritage resort.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Our Story</p><h1 style='font-size:48px;margin:16px 0 24px'>About The Vijayran Palace</h1><p style='max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)'>The Vijayran Palace – our heritage resort in Jaipur, Rajasthan is one of the finest royal resorts in entire Rajasthan. Set in the lap of the ancient Aravalli hills near Amer, you set your soul free and let your mind wander into the pristine, serene and solitary surroundings that sing the poetry of nature.</p></div>")

    page("yoga-spa-pool-luxury-resort-jaipur-rajasthan/index.html", "Activities | The Vijayran Palace", "Yoga, spa, pool and recreational activities.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Experience</p><h1 style='font-size:48px;margin:16px 0 24px'>Activities</h1><p style='max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)'>Choose a village safari, a majestic elephant ride, a ride on the finest horses, an open jeep safari, or simply gaze at the magnificent night sky.</p></div>")

    page("top-holiday-resort-in-jaipur-for-family/index.html", "Attractions | The Vijayran Palace", "Attractions near Jaipur.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Near the Palace</p><h1 style='font-size:48px;margin:16px 0 24px'>Attractions</h1><p style='max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)'>Amber Fort is just 10 km away. Hawa Mahal, City Palace and Gaitore are all within easy reach.</p></div>")

    page("best-luxury-dining-resort-in-jaipur/index.html", "Dining | The Vijayran Palace", "Fine dining at Swarn Mahal.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Culinary</p><h1 style='font-size:48px;margin:16px 0 24px'>Dining</h1><p style='max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)'>Our restaurant speaks of a bygone regal era through tastefully decorated interiors, fine tapestry and exquisite miniature artwork.</p></div>")

    page("heritage-wedding-resort-jaipur-rajasthan/index.html", "Gallery | The Vijayran Palace", "Photo gallery.",
         f"<div style='padding:140px var(--g) 80px;max-width:1320px;margin:0 auto'><p class='lab'>Visual Stories</p><h1 style='font-size:48px;margin-bottom:40px'>Gallery</h1><div class='camp_track' style='flex-wrap:wrap'>{''.join(f'<div class="camp_card">{img(p, a)}</div>' for p, a in zip(GALLERY, GALLERY_ALT))}</div></div>")

    page("covid19/index.html", "Covid-19 Precautions | The Vijayran Palace", "Sanitized environment and safe practices.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><p class='lab'>Safety</p><h1 style='font-size:48px;margin:16px 0 24px'>Covid-19 Precautions</h1><p style='max-width:64ch;font-size:16px;line-height:1.75;color:var(--soft)'>For your assurance, our hotel partners have self-certified that your rooms and surroundings are sanitized as per WHO Advisory, and their staff is trained to prioritize your safety.</p></div>")

    page("career/index.html", "Careers | The Vijayran Palace", "Careers.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><h1 style='font-size:48px;margin-bottom:20px'>Careers</h1><p style='color:var(--soft)'>Join the team at The Vijayran Palace. Send your resume to <a href='mailto:{EMAIL_SALES}' style='color:var(--gold)'>{EMAIL_SALES}</a>.</p></div>")

    page("faq/index.html", "FAQ | The Vijayran Palace", "Frequently asked questions.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><h1 style='font-size:48px;margin-bottom:20px'>Frequently Asked Questions</h1><p style='color:var(--soft)'>Check-in: 2:00 PM · Check-out: 11:00 AM. Location: NH-8 Kukas, Jaipur.</p></div>")

    page("terms-and-conditions/index.html", "Terms & Conditions | The Vijayran Palace", "Terms & conditions.",
         f"<div style='padding:140px var(--g) 80px;max-width:1200px;margin:0 auto'><h1 style='font-size:48px;margin-bottom:20px'>Terms &amp; Conditions</h1><p style='color:var(--soft)'>Website terms and booking conditions of The Vijayran Palace by Royal Quest Resorts.</p></div>")

    print("Build complete: 20 pages generated.")

if __name__ == "__main__":
    build()
