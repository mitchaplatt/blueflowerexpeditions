"""Builds the static pages of the Blue Flower Expeditions site.

Run:  python3 tools/build.py
Edit page text in the PAGES section below, then run it again. The shared header and
footer live in head() and foot(). Contact details and films live in /videos.js.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://mitchaplatt.github.io/blueflowerexpeditions/"  # switch to https://blueflowerexpeditions.com/ once the domain is live
VERSION = "20261212"

NAV = [
    ("expeditions.html", "Expeditions"),
    ("film.html", "Film"),
    ("course.html", "GoPro Course"),
    ("story.html", "The Blue Flower"),
    ("partners.html", "Partners"),
    ("about.html", "About"),
    ("faq.html", "FAQ"),
]


def ph(text):
    """Placeholder Mitch still needs to fill in. Highlighted on the page so it is easy to spot."""
    return f'<em class="ph">[{text}]</em>'


def head(file, title, desc):
    full = "Blue Flower Expeditions" if file == "index.html" else f"{title} · Blue Flower Expeditions"
    links = "\n".join(
        f'      <a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{label}</a>' for href, label in NAV
    )
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{BASE_URL}{'' if file == 'index.html' else file}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Blue Flower Expeditions">
  <meta property="og:title" content="{full}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{BASE_URL}{'' if file == 'index.html' else file}">
  <meta property="og:image" content="{BASE_URL}assets/img/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#F3F1EA">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;1,9..144,300;1,9..144,400&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/site.css?v={VERSION}">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Blue Flower Expeditions","url":"{BASE_URL}","logo":"{BASE_URL}assets/img/seal.svg","description":"Small, private expeditions to the healthiest, most remote reefs, run ethically and filmed with care.","founder":{{"@type":"Person","name":"Mitch Platt"}}}}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-head">
    <div class="wrap">
      <a class="brand" href="index.html" aria-label="Blue Flower Expeditions, home">
        <img src="assets/img/flower.svg" alt="" width="36" height="36">
        <span class="brand-word"><b>Blue Flower</b><span>EXPEDITIONS</span></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">
{links}
        <a class="btn" href="index.html#trip-list" data-mail="Add me to the trip list">Join the trip list</a>
      </nav>
    </div>
  </header>
  <main id="main">
"""


def foot():
    return f"""  </main>
  <footer class="site-foot">
    <img class="fan" src="assets/img/seafan-blue.svg" alt="" aria-hidden="true">
    <div class="wrap">
      <div class="foot-grid">
        <div class="foot-brand">
          <img src="assets/img/seal.svg" alt="Blue Flower Expeditions seal" width="128" height="128">
          <p>Small, private expeditions to the healthiest, most remote reefs, run ethically and filmed with care.</p>
        </div>
        <div>
          <h4>Travel</h4>
          <ul>
            <li><a href="expeditions.html">Expeditions</a></li>
            <li><a href="expeditions.html#reef-code">Our reef code</a></li>
            <li><a href="faq.html">Questions</a></li>
            <li><a href="index.html#trip-list" data-mail="Add me to the trip list">Join the trip list</a></li>
          </ul>
        </div>
        <div>
          <h4>Learn &amp; watch</h4>
          <ul>
            <li><a href="film.html">Film</a></li>
            <li><a href="course.html">GoPro Course</a></li>
            <li><a href="story.html">The Blue Flower</a></li>
          </ul>
        </div>
        <div>
          <h4>Work with us</h4>
          <ul>
            <li><a href="partners.html">Resorts &amp; operators</a></li>
            <li><a href="about.html">About Mitch</a></li>
            <li><a href="#" data-email-text="Hello">Email</a></li>
          </ul>
          <div class="socials" data-social style="justify-content:flex-start"></div>
        </div>
      </div>
      <div class="foot-base">
        <span>© <span data-year>2026</span> Blue Flower Expeditions</span>
        <span>We never publish the exact location of a fragile site.</span>
      </div>
    </div>
  </footer>

  <div class="modal" id="modal" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Video player">
    <button class="close" id="modal-close" type="button" aria-label="Close video">&times;</button>
    <div class="modal-inner">
      <div class="player" id="modal-player"></div>
      <div class="modal-meta" id="modal-meta"></div>
    </div>
  </div>
  <script src="videos.js?v={VERSION}"></script>
  <script src="assets/js/site.js?v={VERSION}"></script>
</body>
</html>
"""


def trip_list_band(heading="Be first to hear about the first trips.", body="The first expeditions are being planned now. The trip list hears about dates, destinations and open spots before anyone else. No newsletter noise."):
    return f"""
    <section class="section tight" id="trip-list">
      <div class="wrap">
        <div class="callout reveal">
          <img class="fan" src="assets/img/seafan-blue.svg" alt="" aria-hidden="true">
          <div>
            <h3>{heading}</h3>
            <p>{body}</p>
          </div>
          <a class="btn" href="#" data-mail="Add me to the trip list">Join the trip list <span class="arrow" aria-hidden="true">→</span></a>
        </div>
      </div>
    </section>
"""


PAGES = {}

# ------------------------------------------------------------------ HOME
PAGES["index.html"] = ("Home", "Small, private expeditions to the healthiest, most remote reefs, run ethically and filmed with care.", f"""
    <section class="hero">
      <div class="wrap split">
        <div class="reveal">
          <span class="eyebrow">Small-group reef expeditions</span>
          <h1 class="mt-s">The reefs most people never get to see.</h1>
          <p class="lede tagline">Small-group trips to healthy, remote reefs, run ethically and filmed with care. We'll go where the coral is still whole, keep the group small, and leave each place the way we found it.</p>
          <div class="ctas">
            <a class="btn solid" href="#trip-list" data-mail="Add me to the trip list">Join the trip list <span class="arrow" aria-hidden="true">→</span></a>
            <a class="btn" href="expeditions.html">How the trips work</a>
          </div>
          <p class="hero-note"><img src="assets/img/flower.svg" alt="" width="22" height="22">First expeditions are being planned now.</p>
        </div>
        <div class="hero-seal reveal">
          <img class="fan" src="assets/img/seafan-a.svg" alt="" aria-hidden="true">
          <img src="assets/img/seal.svg" alt="Blue Flower Expeditions seal: a hand-inked blue flower inside a ring" width="420" height="420">
        </div>
      </div>
    </section>

    <div class="water-top" aria-hidden="true"></div>
    <section class="section dark" style="padding-top:clamp(40px,6vw,72px)">
      <div class="wrap">
        <div class="head">
          <span class="eyebrow">Latest film</span>
          <h2>What it looks like down there.</h2>
        </div>
        <div class="feature-film reveal" data-feature-film></div>
        <p class="mt-m"><a class="text-link" href="film.html">See all the film work</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div class="reveal">
          <span class="eyebrow">Why a blue flower</span>
          <h2 class="mt-s">A symbol for the search, and a flower that keeps it honest.</h2>
          <div class="prose mt-m">
            <p>In Novalis's unfinished novel, a young man dreams of a blue flower, and the longing it leaves him with runs through the book. It became the emblem of longing for something real and just out of reach.</p>
            <p>Our flower is baby blue eyes, <i>Nemophila menziesii</i>. Blue is uncommon in flowers, and this one builds its blue from a pigment called nemophilin, made of anthocyanin bound to metal ions. It's one of only a handful of blue pigment complexes chemists have isolated from a flower. That is the standard for our trips: the real thing, not the version built for crowds.</p>
          </div>
          <p class="mt-m"><a class="text-link" href="story.html">Read the whole story</a></p>
        </div>
        <div class="reveal" style="max-width:420px;justify-self:center">
          <img class="figure-inked" src="assets/img/flower.svg" alt="Hand-inked drawing of a baby blue eyes flower" width="420" height="420">
        </div>
      </div>
    </section>

    <div class="divider" aria-hidden="true"></div>

    <section class="section">
      <div class="wrap">
        <div class="head">
          <span class="eyebrow">Expeditions</span>
          <h2>Built around the reef, and around you.</h2>
          <p class="lede">Every trip is designed for the group going on it. The constants are the ones that matter: healthy reefs, small groups and a clear code for how we behave in the water.</p>
        </div>
        <div class="cols-3">
          <div class="pillar reveal"><img class="icon" src="assets/img/seafan-c.svg" alt="" aria-hidden="true"><h3>Pristine reefs</h3><p>We choose remote, healthy reef systems, often well off the usual dive circuit, and time each trip to the best season for the water.</p></div>
          <div class="pillar reveal"><img class="icon" src="assets/img/flower.svg" alt="" aria-hidden="true"><h3>Small and private</h3><p>Small groups, planned around the people on the trip. More time in the water, less time waiting on crowded boats.</p></div>
          <div class="pillar reveal"><img class="icon" src="assets/img/ripple.svg" alt="" aria-hidden="true"><h3>Ethical by design</h3><p>Conservation-minded local operators, a reef briefing for every guest, and no public locations for fragile sites.</p></div>
        </div>
        <p class="mt-l"><a class="btn" href="expeditions.html">How a trip comes together <span class="arrow" aria-hidden="true">→</span></a></p>
      </div>
    </section>

    <section class="section paper-2">
      <div class="wrap split">
        <div class="reveal">
          <span class="eyebrow">The GoPro course</span>
          <h2 class="mt-s">Bring home footage that looks like what you saw.</h2>
          <p class="lede mt-m">A wide-angle GoPro course and community for divers and snorkelers: color, light, getting close, the gear worth buying and the gear that isn't. In development now.</p>
          <div class="ctas"><a class="btn solid" href="course.html">See what it covers</a><a class="btn" href="#" data-mail="GoPro course waitlist">Join the waitlist</a></div>
        </div>
        <div class="reveal">
          <div class="cols-2">
            <div class="tip"><span class="k">Light</span><h3>Stay shallow</h3><p>Water filters out red first. The nearer the surface, the more color reaches the lens.</p></div>
            <div class="tip"><span class="k">Distance</span><h3>Get closer</h3><p>Every bit of water between lens and subject costs sharpness and color. Wide angle rewards getting close.</p></div>
            <div class="tip"><span class="k">Angle</span><h3>Shoot up</h3><p>Low and angled up puts open blue water behind your subject instead of a busy reef.</p></div>
            <div class="tip"><span class="k">Care</span><h3>Buoyancy first</h3><p>No shot is worth a fin on the coral. Good footage starts with good buoyancy.</p></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="head center">
          <span class="eyebrow">Our reef code</span>
          <h2 class="quote reveal">Take only footage. Leave no fin marks, no trash and <em>no coordinates.</em></h2>
        </div>
        <ul class="code-list reveal">
          <li><strong>Hands off</strong><span>We don't touch, feed, chase or ride wildlife, and we keep clear of the reef.</span></li>
          <li><strong>Small groups</strong><span>Fewer people means less pressure on a site, and a better dive for everyone on it.</span></li>
          <li><strong>Local first</strong><span>We work with local operators and guides who know the reef and care for it.</span></li>
          <li><strong>No coordinates</strong><span>We never publish the exact location of a fragile site, in our posts or anyone else's.</span></li>
        </ul>
        <p class="center mt-m"><a class="text-link" href="expeditions.html#reef-code">The full reef code</a></p>
      </div>
    </section>

    <section class="section dark">
      <div class="wrap split">
        <div class="reveal">
          <span class="eyebrow">For resorts &amp; operators</span>
          <h2 class="mt-s">Partners whose reefs, people and values fit how we travel.</h2>
          <p class="lede mt-m">Group bookings from guests who choose your reef on purpose, wide-angle film of your sites and operation, or both.</p>
          <div class="ctas"><a class="btn" href="partners.html">How partnerships work</a></div>
        </div>
        <div class="reveal"><img src="assets/img/seafan-blue.svg" alt="" aria-hidden="true" style="opacity:.6;width:100%"></div>
      </div>
    </section>
""" + trip_list_band())

# ------------------------------------------------------------------ EXPEDITIONS
PAGES["expeditions.html"] = ("Expeditions", "Bespoke small-group trips to healthy, remote reefs, designed around the people going and the season for the water.", f"""
    <section class="page-hero">
      <img class="fan" src="assets/img/seafan-a.svg" alt="" aria-hidden="true">
      <div class="wrap">
        <span class="eyebrow">Expeditions</span>
        <h1>Small groups. Healthy reefs. Planned around the water.</h1>
        <p class="lede">Blue Flower designs custom group trips for people who want to see reefs at their best, and who care about leaving them that way.</p>
        <div class="ctas"><a class="btn solid" href="#" data-mail="Add me to the trip list">Join the trip list</a><a class="btn" href="#plan">Plan a private trip</a></div>
      </div>
    </section>

    <div class="divider" aria-hidden="true"></div>

    <section class="section">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Who it's for</span><h2>For people who would rather go further and see it right.</h2></div>
        <div class="cols-3">
          <div class="card reveal"><span class="num">I.</span><h3>Divers who want more</h3><p>You've done the busy sites. You want water where the coral is whole and the fish don't know to expect you.</p></div>
          <div class="card reveal"><span class="num">II.</span><h3>Snorkelers and families</h3><p>Some of the healthiest reef is in the shallows. Trips can be built for snorkelers, mixed groups and families. {ph("confirm which trips will include snorkelers")}</p></div>
          <div class="card reveal"><span class="num">III.</span><h3>Friends and private groups</h3><p>Bring your own group and we'll design the trip around you: your dates, your level, what you most want to see.</p></div>
        </div>
      </div>
    </section>

    <section class="section paper-2">
      <div class="wrap">
        <div class="head"><span class="eyebrow">How it works</span><h2>How a trip comes together.</h2></div>
        <ol class="steps reveal">
          <li><h3>Tell us</h3><p>What you want to see, when you can travel, and your group's experience in the water.</p></li>
          <li><h3>We design</h3><p>Destination, season, operator and itinerary, matched to the group. One clear plan, no menu of upsells.</p></li>
          <li><h3>We prepare you</h3><p>Packing, camera setup, reef briefing and what to expect each day, before you leave home.</p></li>
          <li><h3>We go</h3><p>Small group, local guides, and a host who knows the water. Help with your own footage along the way.</p></li>
        </ol>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <span class="eyebrow">What a trip includes</span>
          <h2 class="mt-s">The details we handle.</h2>
          <p class="lede mt-m">Every trip is different, so this list will firm up as the first itineraries are set.</p>
        </div>
        <ul class="code-list" style="grid-template-columns:1fr">
          <li><strong>Trip design</strong><span>Destination, timing, operator and itinerary chosen for the group.</span></li>
          <li><strong>Diving or snorkeling</strong><span>With conservation-minded local operators. {ph("number of dives or days in the water")}</span></li>
          <li><strong>Stay</strong><span>{ph("lodging style: resort, liveaboard or both")}</span></li>
          <li><strong>Camera help</strong><span>Pre-trip camera setup and help in the water for anyone shooting on a GoPro.</span></li>
          <li><strong>Group size</strong><span>{ph("maximum guests per trip")}</span></li>
          <li><strong>Price</strong><span>{ph("price range, deposit and what's not included, such as flights")}</span></li>
        </ul>
      </div>
    </section>

    <section class="section dark" id="where">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Where we go</span><h2>Named by region. Never by reef.</h2><p class="lede">We name regions, not dive sites. The specific reefs stay off the internet so they stay the way they are.</p></div>
        <div class="cols-3">
          <div class="pillar reveal"><h3>Raja Ampat, Indonesia</h3><p>The heart of the Coral Triangle, and where our latest film was shot. {ph("confirm as a trip region")}</p></div>
          <div class="pillar reveal"><h3>{ph("Region two")}</h3><p>{ph("one line on why")}</p></div>
          <div class="pillar reveal"><h3>{ph("Region three")}</h3><p>{ph("one line on why")}</p></div>
        </div>
      </div>
    </section>

    <section class="section" id="reef-code">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Our reef code</span><h2>How we behave in the water.</h2><p class="lede">Every guest gets this briefing before the first dive. It's short, and it isn't optional.</p></div>
        <ul class="code-list reveal">
          <li><strong>Hands off</strong><span>No touching, feeding, chasing or riding wildlife. Stay off the reef, fins included.</span></li>
          <li><strong>Buoyancy before camera</strong><span>If your buoyancy isn't steady, the camera stays clipped off until it is.</span></li>
          <li><strong>Give animals the right of way</strong><span>Let wildlife set the distance. If an animal changes its behavior because of us, we back off.</span></li>
          <li><strong>Small groups</strong><span>Fewer people on a site means less damage and a better dive.</span></li>
          <li><strong>Local first</strong><span>We hire local operators and guides and follow their rules on and under the water.</span></li>
          <li><strong>No coordinates</strong><span>No geotags, no site names, no maps of fragile places, from us or from guests.</span></li>
          <li><strong>Reef-friendly skin care</strong><span>Rash guards and wetsuits over heavy sunscreen wherever we can.</span></li>
          <li><strong>Leave it better</strong><span>Pack out what we bring in, and pick up what we find when it's safe to.</span></li>
        </ul>
      </div>
    </section>

    <section class="section paper-2" id="plan">
      <div class="wrap split" style="align-items:start">
        <div>
          <span class="eyebrow">Plan a trip</span>
          <h2 class="mt-s">Tell us what you're dreaming about.</h2>
          <p class="lede mt-m">Fill this in and it opens an email to us with your answers, ready to send. Nothing is stored on this site.</p>
        </div>
        <form class="inquiry card" data-inquiry>
          <label>Your name<input name="Name" autocomplete="name" required></label>
          <div class="cols-2" style="gap:16px">
            <label>Group size<input name="Group size" inputmode="numeric" placeholder="e.g. 4"></label>
            <label>When can you travel?<input name="Timing" placeholder="Month or season"></label>
          </div>
          <fieldset>
            <legend>In the water</legend>
            <label class="check"><input type="checkbox" name="Level" value="Certified divers"> Certified divers</label>
            <label class="check"><input type="checkbox" name="Level" value="Snorkelers"> Snorkelers</label>
          </fieldset>
          <label>What do you most want to see?<textarea name="Hoping to see" rows="4" placeholder="Healthy hard coral, mantas, a place without crowds..."></textarea></label>
          <button class="btn solid" type="submit">Open the email <span class="arrow" aria-hidden="true">→</span></button>
        </form>
      </div>
    </section>
""" + trip_list_band("The first trips are being planned now.", "Join the list to hear about dates and destinations first, or email to start planning a private trip for your own group."))

# ------------------------------------------------------------------ FILM
PAGES["film.html"] = ("Film", "Wide-angle underwater film of healthy reefs by Mitch Platt.", """
    <section class="page-hero dark" style="padding-bottom:clamp(32px,5vw,56px)">
      <div class="wrap">
        <span class="eyebrow">Film</span>
        <h1>Underwater work by Mitch Platt.</h1>
        <p class="lede">Wide-angle film of reefs at their best. Region names only: the specific sites stay private.</p>
      </div>
    </section>
    <section class="section dark" style="padding-top:0">
      <div class="wrap">
        <div class="feature-film reveal" data-feature-film></div>
        <div class="divider light mt-l" aria-hidden="true"></div>
        <div class="head mt-l" data-more-films><h2>More films</h2></div>
        <div class="filters" data-film-filters></div>
        <div class="grid" data-film-grid></div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <span class="eyebrow">Commission film</span>
          <h2 class="mt-s">Footage of your reef, your boat or your trip.</h2>
          <p class="lede mt-m">For resorts, operators and brands that want their underwater world shown honestly and well. We agree on how footage can be used before we film.</p>
        </div>
        <div class="ctas" style="justify-content:flex-start"><a class="btn solid" href="#" data-mail="Film inquiry">Ask about film work</a><a class="btn" href="partners.html">Partnerships</a></div>
      </div>
    </section>
""")

# ------------------------------------------------------------------ COURSE
PAGES["course.html"] = ("GoPro Course", "A wide-angle GoPro course and community for divers and snorkelers. Color, light, getting close, and the gear worth buying.", f"""
    <section class="page-hero">
      <img class="fan" src="assets/img/seafan-b.svg" alt="" aria-hidden="true">
      <div class="wrap">
        <span class="badge">In development</span>
        <h1>Get the best out of a GoPro underwater.</h1>
        <p class="lede">A wide-angle video course and community for divers and snorkelers. Shoot footage that looks like what you actually saw: the color, the light, the scale of the reef.</p>
        <div class="ctas"><a class="btn solid" href="#" data-mail="GoPro course waitlist">Join the waitlist <span class="arrow" aria-hidden="true">→</span></a><a class="btn" href="#modules">What it covers</a></div>
      </div>
    </section>

    <div class="divider" aria-hidden="true"></div>

    <section class="section">
      <div class="wrap split">
        <div>
          <span class="eyebrow">The problem</span>
          <h2 class="mt-s">You saw something incredible. The footage came back blue-green and shaky.</h2>
        </div>
        <div class="prose">
          <p>Most underwater footage disappoints for a handful of fixable reasons. The water takes the color. The camera is too far from the subject. The settings fight the light. The shot is chasing the fish instead of waiting for it.</p>
          <p>This course works through each of those. It's built for a GoPro because that's what most people already have on the boat, and wide angle because that's where a GoPro is strongest.</p>
        </div>
      </div>
    </section>

    <section class="section paper-2" id="modules">
      <div class="wrap split" style="align-items:start">
        <div>
          <span class="eyebrow">Planned modules</span>
          <h2 class="mt-s">What you'll learn.</h2>
          <p class="lede mt-m">The outline will tighten as the course is filmed.</p>
        </div>
        <div>
          <div class="module reveal"><span class="n">1</span><div><h3>Light and color</h3><p>Why red disappears first, how depth and sun angle change everything, and when a filter or a light actually helps.</p></div></div>
          <div class="module reveal"><span class="n">2</span><div><h3>Getting close</h3><p>The wide-angle habit that changes footage the most: less water between you and the subject.</p></div></div>
          <div class="module reveal"><span class="n">3</span><div><h3>Settings that matter</h3><p>Resolution, frame rate, white balance and color profile. What to set once, and what to change by the dive.</p></div></div>
          <div class="module reveal"><span class="n">4</span><div><h3>Steady and slow</h3><p>Buoyancy, body position and slow movement. How to hold a shot long enough to use it.</p></div></div>
          <div class="module reveal"><span class="n">5</span><div><h3>Composition</h3><p>Shooting up into blue water, framing scale with a diver, and the shots that tell a whole dive.</p></div></div>
          <div class="module reveal"><span class="n">6</span><div><h3>Gear worth buying</h3><p>Housings, dome ports, filters, lights and trays. What earns its place in the bag and what doesn't.</p></div></div>
          <div class="module reveal"><span class="n">7</span><div><h3>Color and edit</h3><p>A simple edit and color workflow that brings back what the water took.</p></div></div>
          <div class="module reveal"><span class="n">8</span><div><h3>Shooting ethically</h3><p>Never touching, chasing or crowding wildlife for a shot, and keeping fragile sites off the map.</p></div></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Free, today</span><h2>Four things that help on your next dive.</h2></div>
        <div class="cols-4">
          <div class="tip reveal"><span class="k">Light</span><h3>Stay shallow</h3><p>Water filters out red light first. The nearer the surface, the more color reaches the lens.</p></div>
          <div class="tip reveal"><span class="k">Distance</span><h3>Get closer</h3><p>Then closer again. Wide angle rewards it, and every bit of water you cut out sharpens the shot.</p></div>
          <div class="tip reveal"><span class="k">Angle</span><h3>Shoot up</h3><p>Get low and angle up. Open blue water behind your subject beats a busy reef background.</p></div>
          <div class="tip reveal"><span class="k">Time</span><h3>Hold the shot</h3><p>Count to ten before you move. Slow, steady shots are the ones that make the edit.</p></div>
        </div>
      </div>
    </section>

    <section class="section dark">
      <div class="wrap split">
        <div>
          <span class="eyebrow">The community</span>
          <h2 class="mt-s">Learn alongside people who shoot.</h2>
          <p class="lede mt-m">The plan: the course will live inside an online community, with lessons, footage reviews, gear questions and trip planning help.</p>
        </div>
        <ul class="code-list" style="grid-template-columns:1fr">
          <li><strong>Lessons</strong><span>Short videos, made to watch between dives.</span></li>
          <li><strong>Footage reviews</strong><span>Post a clip and get specific feedback on the next one.</span></li>
          <li><strong>Gear and trip help</strong><span>Ask before you buy, and before you book.</span></li>
          <li><strong>Membership</strong><span>{ph("price and launch date")}</span></li>
        </ul>
      </div>
    </section>
    <p class="wrap legal" style="padding-top:28px">GoPro is a trademark of GoPro, Inc. This course is independent and isn't affiliated with or endorsed by GoPro.</p>
""" + trip_list_band("Get on the course waitlist.", "Waitlist members hear first when the course and community open. " + ph("founding-member offer, if any")).replace('data-mail="Add me to the trip list">Join the trip list', 'data-mail="GoPro course waitlist">Join the waitlist'))

# ------------------------------------------------------------------ STORY
PAGES["story.html"] = ("The Blue Flower", "Why Blue Flower Expeditions is named for Novalis's blue flower, and why our flower is baby blue eyes, one of the rare true blues in nature.", """
    <section class="page-hero">
      <div class="wrap">
        <span class="eyebrow">The story behind the name</span>
        <h1>The blue flower.</h1>
        <p class="lede">A symbol of longing from a two-hundred-year-old novel, a California wildflower, and a fish on the reef. Why they belong together.</p>
      </div>
    </section>
    <div class="divider" aria-hidden="true"></div>
    <section class="section">
      <div class="wrap split" style="align-items:start">
        <article class="prose">
          <p class="dropcap">The year after the poet Novalis died, in 1802, his unfinished novel <i>Heinrich von Ofterdingen</i> was published. Near its opening, a young man named Heinrich dreams of a blue flower, and the longing it leaves him with runs through the book.</p>
          <p>The blue flower became the emblem of German Romanticism: the longing for something real, beautiful and just out of reach. It's the feeling of a horizon. It's also the feeling of the first time you drop below the surface over a healthy reef and realize how much of the world you hadn't seen.</p>
          <blockquote>The search is the point. The flower is proof the search was worth it.</blockquote>
          <h2>A true blue</h2>
          <p>Blue is uncommon in flowers, and making it takes chemistry. Baby blue eyes, <i>Nemophila menziesii</i>, colors its petals with nemophilin, a pigment complex built from anthocyanin molecules bound to metal ions. It's one of only a handful of these blue complexes that chemists have isolated from a flower.</p>
          <p>Animals mostly do it differently. The blue of a morpho butterfly, a blue jay or most blue fish comes from microscopic structures that scatter light, not from pigment. Grind them up and the blue disappears.</p>
          <h2>And on the reef</h2>
          <p>Among animals, true blue pigment is rare. The classic examples are two small reef fish: the mandarinfish and its close relative, the picturesque dragonet. Their electric blue comes from pigment cells, not from the trick of light that colors almost every other blue fish.</p>
          <p>So the blue on our seal has a cousin on the reef, and both are made of the real thing.</p>
          <h2>What that means for a trip</h2>
          <p>We go looking for the real thing: reefs that are still whole, at the right season, without the crowds. And we protect it once we've found it. That's why we never publish the exact location of a fragile site. Some blue flowers are better left off the map.</p>
          <p class="mt-m"><a class="btn solid" href="expeditions.html">How the expeditions work</a></p>
          <h2>Sources</h2>
          <ul class="sources">
            <li><a href="https://en.wikipedia.org/wiki/Blue_flower" target="_blank" rel="noopener">Blue flower (Romantic symbol), Wikipedia</a></li>
            <li><a href="https://freies-deutsches-hochstift.de/en/mediaguide/romantik-ausstellung/2-obergeschoss/die-blaue-blume/" target="_blank" rel="noopener">Die blaue Blume, Freies Deutsches Hochstift (German Romanticism Museum)</a></li>
            <li><a href="https://www.jstage.jst.go.jp/article/jjshs1/83/3/83_CH-100/_article" target="_blank" rel="noopener">Chemical mechanism of petal color development of Nemophila menziesii by a metalloanthocyanin, nemophilin. Journal of the Japanese Society for Horticultural Science, 2014</a></li>
            <li><a href="https://bioone.org/journals/zoological-science/volume-12/issue-6/zsj.12.811/Blue-Chromatophores-in-Two-Species-of-Callionymid-Fish/10.2108/zsj.12.811.short" target="_blank" rel="noopener">Blue chromatophores in two species of callionymid fish. Zoological Science, 1995</a></li>
          </ul>
        </article>
        <aside style="position:sticky;top:110px;display:flex;flex-direction:column;gap:28px;align-items:center">
          <img src="assets/img/flower.svg" alt="Hand-inked baby blue eyes flower" width="360" height="360" style="width:min(360px,100%)">
          <p class="small-caps muted center">Nemophila menziesii · baby blue eyes</p>
          <img src="assets/img/seafan-c.svg" alt="" aria-hidden="true" style="width:200px;opacity:.5">
        </aside>
      </div>
    </section>
""")

# ------------------------------------------------------------------ PARTNERS
PAGES["partners.html"] = ("Partners", "Partnerships for dive resorts, liveaboards and operators: small-group bookings, wide-angle film of your reef, or both.", f"""
    <section class="page-hero">
      <img class="fan" src="assets/img/seafan-a.svg" alt="" aria-hidden="true">
      <div class="wrap">
        <span class="eyebrow">For resorts, liveaboards &amp; operators</span>
        <h1>A small number of partners, chosen carefully.</h1>
        <p class="lede">We're looking for operators whose reefs, people and values fit how we travel. A partnership can include group bookings, film of your reef and operation, or both.</p>
        <div class="ctas"><a class="btn solid" href="#" data-mail="Partnership">Start a conversation <span class="arrow" aria-hidden="true">→</span></a></div>
      </div>
    </section>
    <div class="divider" aria-hidden="true"></div>
    <section class="section">
      <div class="wrap">
        <div class="head"><span class="eyebrow">What we bring</span><h2>What working with us looks like.</h2></div>
        <div class="cols-3">
          <div class="card reveal"><span class="num">I.</span><h3>Guests who chose you</h3><p>Small groups of committed divers and snorkelers who choose your reef on purpose and plan ahead.</p></div>
          <div class="card reveal"><span class="num">II.</span><h3>Film of your reef</h3><p>Wide-angle underwater film of your sites and operation. We agree on how it can be used before we film.</p></div>
          <div class="card reveal"><span class="num">III.</span><h3>Care for your sites</h3><p>Every guest is briefed on our reef code. No public geotagging of sensitive sites, and we follow your rules on and under the water.</p></div>
        </div>
      </div>
    </section>
    <section class="section paper-2">
      <div class="wrap">
        <div class="head"><span class="eyebrow">How it starts</span><h2>From first email to first group.</h2></div>
        <ol class="steps reveal">
          <li><h3>Introduce</h3><p>A short call about your operation, your reef and your seasons.</p></li>
          <li><h3>Scout</h3><p>A visit to dive your sites and meet your team before we bring anyone.</p></li>
          <li><h3>Agree</h3><p>Group dates, rates, and how any footage can be used, in writing.</p></li>
          <li><h3>Host</h3><p>We bring the group. You run the water. We both protect the reef.</p></li>
        </ol>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <span class="eyebrow">What we look for</span>
          <h2 class="mt-s">The fit matters more than the size.</h2>
        </div>
        <ul class="code-list" style="grid-template-columns:1fr">
          <li><strong>Healthy reefs</strong><span>Sites that are still in good condition, and an operator working to keep them that way.</span></li>
          <li><strong>Small-group capable</strong><span>Boats and guides that can run a small, unhurried group well.</span></li>
          <li><strong>Local roots</strong><span>Local guides and staff, and real ties to the community around the reef.</span></li>
          <li><strong>Shared rules</strong><span>Clear site rules and briefings, and the backbone to enforce them.</span></li>
        </ul>
      </div>
    </section>
""" + trip_list_band("Run a reef worth protecting?", "Tell us about your operation. We read every email and reply to the ones that fit.").replace('data-mail="Add me to the trip list">Join the trip list', 'data-mail="Partnership">Start a conversation'))

# ------------------------------------------------------------------ ABOUT
PAGES["about.html"] = ("About", "Mitch Platt, underwater filmmaker and founder of Blue Flower Expeditions.", f"""
    <section class="page-hero">
      <div class="wrap split">
        <div>
          <span class="eyebrow">About</span>
          <h1>I'm Mitch Platt.</h1>
          <p class="lede">Underwater filmmaker and the founder of Blue Flower Expeditions.</p>
        </div>
        <div style="justify-self:center;width:min(300px,80%)"><img src="assets/img/seal.svg" alt="Blue Flower Expeditions seal" width="300" height="300"></div>
      </div>
    </section>
    <div class="divider" aria-hidden="true"></div>
    <section class="section">
      <div class="wrap split" style="align-items:start">
        <div class="prose">
          <p>I film reefs wide-angle. {ph("Mitch: two or three lines in your own words. Where you learned to dive, the dive that changed you, what you want guests to feel.")}</p>
          <p>Blue Flower is how I'll take small groups to healthy reefs, and how I'll make sure those places stay worth visiting. That means small groups, local operators, a clear code for how we behave in the water, and never putting a fragile reef on a map.</p>
          <p>I also teach. Plenty of people carry a GoPro on dive trips, and a lot of that footage doesn't look like what they saw. That's fixable, and the <a href="course.html">GoPro course</a> is where I'm putting what I've learned.</p>
        </div>
        <div>
          <div class="frame"><div style="aspect-ratio:4/5;display:flex;align-items:center;justify-content:center;background:var(--paper-2)"><span class="small-caps muted">{ph("portrait photo")}</span></div></div>
          <ul class="code-list mt-m" style="grid-template-columns:1fr">
            <li><strong>Film</strong><span>Wide-angle underwater film of healthy reefs.</span></li>
            <li><strong>Expeditions</strong><span>Small-group trips, designed and hosted.</span></li>
            <li><strong>Teaching</strong><span>The wide-angle GoPro course and community.</span></li>
          </ul>
        </div>
      </div>
    </section>
    <section class="section paper-2">
      <div class="wrap contact-card">
        <img class="seal-sm" src="assets/img/flower.svg" alt="" aria-hidden="true">
        <span class="eyebrow">Get in touch</span>
        <h2 class="mt-s">Trips, partnerships or film work.</h2>
        <p class="lede" style="margin:18px auto 28px">One inbox, and I read every email.</p>
        <a class="email-big" href="#" data-email-text="Hello">hello@blueflowerexpeditions.com</a>
        <div class="socials" data-social></div>
      </div>
    </section>
""")

# ------------------------------------------------------------------ FAQ
def q(question, answer):
    return f'<details><summary>{question}</summary><div class="a">{answer}</div></details>'

PAGES["faq.html"] = ("FAQ", "Questions about Blue Flower Expeditions trips, group size, certification, cameras and how we protect the reefs we visit.", f"""
    <section class="page-hero">
      <div class="wrap">
        <span class="eyebrow">Questions</span>
        <h1>Good questions, straight answers.</h1>
        <p class="lede">If yours isn't here, email it. It probably belongs on this page.</p>
      </div>
    </section>
    <div class="divider" aria-hidden="true"></div>
    <section class="section">
      <div class="wrap split" style="align-items:start">
        <div class="faq">
          <h2 style="margin-bottom:20px">Trips</h2>
          {q("When are the first trips?", "The first expeditions are being planned now. Join the <a href='#' data-mail='Add me to the trip list'>trip list</a> to hear dates and destinations first.")}
          {q("Where do you go?", "Remote, healthy reef systems, named by region only. Our latest film is from Raja Ampat, Indonesia. " + ph("add other regions once confirmed"))}
          {q("How big are the groups?", "Small. " + ph("maximum group size") + " The exact number depends on the boat and the site.")}
          {q("What does a trip cost?", ph("price range and what's included") + " Every trip is quoted in full before you commit.")}
          {q("Can you plan a private trip for my group?", "Yes. Tell us your dates, your group's experience and what you want to see, and we'll design the trip around you. <a href='#' data-mail='Private trip inquiry'>Email to start</a>.")}
          <h2 style="margin:48px 0 20px">In the water</h2>
          {q("Do I need to be a certified diver?", "For dive trips, yes. " + ph("minimum certification and logged dives") + " Some trips also work for snorkelers.")}
          {q("Can snorkelers or non-divers come?", "Some of the healthiest reef is in the shallows, so some trips can include snorkelers. " + ph("confirm which trips"))}
          {q("Why won't you share the exact dive sites?", "Because fragile reefs don't survive popularity. Publishing coordinates sends crowds, anchors and careless fins to places that can't take them. We name regions, never reefs, and we ask guests to do the same.")}
          {q("What's the reef code?", "Hands off wildlife, buoyancy before camera, small groups, local operators and no coordinates. <a href='expeditions.html#reef-code'>Read the full code</a>.")}
          <h2 style="margin:48px 0 20px">Cameras</h2>
          {q("Can I bring my own camera?", "Please do. A GoPro is ideal, and we'll help with setup before the trip and in the water.")}
          {q("When does the GoPro course open?", "It's in development. <a href='#' data-mail='GoPro course waitlist'>Join the waitlist</a> to hear first. " + ph("launch timing"))}
        </div>
        <aside class="card" style="position:sticky;top:110px">
          <img src="assets/img/flower.svg" alt="" aria-hidden="true" style="width:64px;margin-bottom:16px">
          <h3>Still wondering?</h3>
          <p>Email the question. You'll get an answer from Mitch, not a form letter.</p>
          <p class="mt-m"><a class="btn solid" href="#" data-mail="A question">Ask a question</a></p>
        </aside>
      </div>
    </section>
""")

# ------------------------------------------------------------------ 404
PAGES["404.html"] = ("Not found", "Page not found.", """
    <section class="section">
      <div class="wrap contact-card">
        <img class="seal-sm" src="assets/img/ripple.svg" alt="" aria-hidden="true">
        <span class="eyebrow">404</span>
        <h1 class="mt-s" style="font-size:clamp(36px,5vw,64px)">This page drifted off.</h1>
        <p class="lede" style="margin:18px auto 28px">Some places are hard to find on purpose. This one is just missing.</p>
        <a class="btn solid" href="index.html">Back to the surface</a>
      </div>
    </section>
""")


def build():
    for file, (title, desc, body) in PAGES.items():
        html = head(file, title, desc) + body + foot()
        if file == "404.html":
            html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n  <meta name="viewport"')
            # 404 is served from any path, so use absolute paths to the site root.
            root = BASE_URL.split("github.io")[-1] if "github.io" in BASE_URL else "/"
            for a in ('href="assets/', 'src="assets/', 'href="index.html', 'href="expeditions.html', 'href="film.html', 'href="course.html',
                      'href="story.html', 'href="partners.html', 'href="about.html', 'href="faq.html', 'src="videos.js'):
                html = html.replace(a, a.replace('="', '="' + root))
        with open(os.path.join(ROOT, file), "w") as f:
            f.write(html)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for file in PAGES:
            if file != "404.html":
                f.write(f"  <url><loc>{BASE_URL}{'' if file == 'index.html' else file}</loc></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n")
    print("built", len(PAGES), "pages")


if __name__ == "__main__":
    build()
