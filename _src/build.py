"""Static site generator for the portfolio. Run from anywhere:
    python3 /home/user/portfolio/_src/build.py
Writes index.html, about.html, resume.html and work/*.html.
"""
import os, sys, json, html, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sitedata import *      # noqa
import cases                # noqa

E = html.escape


def ver(rel_path):
    """Short content hash so browsers fetch a fresh copy after every change."""
    with open(os.path.join(OUT, rel_path), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

ICONS = {
    "mail": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><rect x="1.5" y="3" width="13" height="10" rx="1.5"/><path d="m2 4 6 4.6L14 4"/></svg>',
    "linkedin": '<svg viewBox="0 0 16 16" fill="currentColor"><path d="M2.2 1h11.6c.66 0 1.2.54 1.2 1.2v11.6c0 .66-.54 1.2-1.2 1.2H2.2C1.54 15 1 14.46 1 13.8V2.2C1 1.54 1.54 1 2.2 1Zm1.9 4.9v6.6h2V5.9h-2Zm1-3.1a1.15 1.15 0 1 0 0 2.3 1.15 1.15 0 0 0 0-2.3Zm2.4 3.1v6.6h2V9.2c0-.9.2-1.7 1.3-1.7s1.1 1 1.1 1.8v3.2h2V8.9c0-1.8-.4-3.1-2.5-3.1-1 0-1.6.5-1.9 1v-.9H7.5Z"/></svg>',
    "doc": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M4 1.5h5.5L13 5v9.5H4z"/><path d="M9.5 1.5V5H13M6 8h5M6 10.5h5"/></svg>',
}


def head(title, desc, rel="", extra="", og="assets/og.jpg", path=""):
    SITE = "https://luciaguan.com/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Product designer portfolio for Lucia Guan: a filterable grid of case studies across mobile, web, wearable, TV, service and physical products, each with research, iteration and testing.">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#f7f7f5">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lucia Guan">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="{rel}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{rel}fonts/inter-opsz.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}css/style.css?v={ver('css/style.css')}">
{extra}
</head>
"""


def nav(rel, current):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{rel}{href}"{cur}>{label}</a>'
    return f"""<nav class="nav" aria-label="Primary">
  <a class="nav-name" href="{rel}index.html"><span class="mono-mark">LG</span>{NAME}</a>
  <div class="nav-center">{a('index.html', 'Work', 'works')}{a('about.html', 'About', 'about')}</div>
  <div class="nav-r"><button class="kbar-btn" type="button" aria-label="Open quick menu"><kbd>⌘K</kbd></button><a class="nav-cta" href="mailto:{EMAIL}">Contact</a></div>
</nav>"""


def contact_block(rel):
    return f"""<section class="contact rv" aria-label="Contact">
    <p class="k">Contact</p>
    <h2>Let’s make something people actually use.</h2>
    <div class="c-acts">
      <button class="btn dark copy-mail" type="button" data-mail="{EMAIL}">{ICONS['mail']}<span>Copy email</span></button>
      <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">{ICONS['linkedin']}LinkedIn</a>
    </div>
  </section>"""


def footer(rel):
    return f"""<footer class="foot">
  <span>© 2026 {E(NAME)}</span>
  <span>{E(LOCATION)} · <span class="clock" data-tz="Europe/Rome">--:--</span></span>
  <a href="#top" class="totop">Back to top ↑</a>
</footer>
<script>window.SITE={json.dumps(dict(email=EMAIL, linkedin=LINKEDIN, rel=rel, projects=[dict(key=p['key'], name=p['name'], kind=p['kind'], href=p['href']) for p in PROJECTS]))};</script>"""


# ------------------------------------------------------------------ home
ARROW = '<svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 8 8 2M3.5 2H8v4.5"/></svg>'


def build_home():
    deck, idx, dots = [], [], []
    for i, p in enumerate(PROJECTS):
        k = p["key"]
        deck.append(f"""<div class="card-wrap" data-href="{p['href']}" data-cats="{' '.join(p['cats'])}" aria-hidden="{'false' if i == 0 else 'true'}">
      <div class="card {p['theme']}" role="link" aria-label="Open {E(p['name'])} case study" tabindex="-1">
        <div class="base" style="background:{p['base']}"></div>
        <div class="media"><img src="assets/{k}/cover.webp" alt="" decoding="async" {'fetchpriority="high"' if i == 0 else 'loading="eager"'}></div>
        <div class="blur"></div>
        <div class="copy"><div class="copy-in">
          <div class="head"><img src="assets/{k}/icon.png" alt=""><h2>{E(p['name'])}</h2></div>
          <p>{E(p['desc'])}</p>
        </div></div>
        <span class="view">View case study {ARROW}</span>
        <div class="dim"></div>
      </div>
    </div>""")
        idx.append(f"""<li><button type="button" aria-label="Show {E(p['name'])}"><i></i><span class="ix-n">{i+1:02d}</span><span class="ix-t">{E(p['name'])}</span><span class="ix-k">{E(' · '.join(p['cats']))} · {E(p['year'])}</span></button></li>""")
        dots.append(f'<button aria-label="Go to {E(p["name"])}"></button>')
    counts = {f: sum(f in p["cats"] for p in PROJECTS) for f in FILTERS}
    chips = f'<button class="chip on" data-f="all" aria-pressed="true">All <i>{len(PROJECTS)}</i></button>' + "".join(
        f'<button class="chip" data-f="{f}" aria-pressed="false">{f} <i>{counts[f]}</i></button>' for f in FILTERS if counts[f])

    page = head(f"{NAME} — {ROLE}", BIO_SHORT, "") + f"""<body class="home2">
<main class="page">
  {nav('', 'works')}
  <section class="opening" aria-label="Introduction">
    <div class="op-in">
      <p class="op-l1">Hi, I'm Lucia.</p>
      <p class="op-l1">I design how products feel to use.</p>
      <p class="op-l2">User experience and product design, across mobile, web and connected devices.</p>
    </div>
    <button class="op-hint" type="button">See my work <span>↓</span></button>
  </section>
  <section class="deckwrap" aria-label="Featured projects">
    <nav class="ix appear" aria-label="Projects" style="--appear-delay:80ms">
      <p class="ix-count"><b>01</b> / <i>{len(PROJECTS):02d}</i></p>
      <ol>{''.join(idx)}</ol>
      <p class="ix-hint">Scroll or use ← → to browse</p>
    </nav>
    <div class="stage appear">
      <div class="deck">
        {''.join(deck)}
        <div class="deck-shadow"></div>
      </div>
      <div class="dots">{''.join(dots)}</div>
      <a class="deck-more" href="about.html">More about me →</a>
    </div>
  </section>

  <section class="how" aria-label="How I work">
    <div class="hw-head rv"><h2>How I work</h2><p>A product design process I adapt to the problem, from the first interview to the shipped release.</p></div>
    <ol class="hw-steps">
      <li class="hw-row rv">
        <span class="hw-n">01</span>
        <div class="hw-main"><p class="hw-k">Understand</p><h3>Research before screens</h3><p>I start with the people, not the interface. Surveys and interviews give me scale; field visits show what people actually do, which is rarely what they say.</p></div>
        <div class="hw-side"><ul class="hw-tags"><li>Surveys</li><li>Interviews</li><li>Field observation</li><li>Stakeholder maps</li></ul><p class="hw-proof"><b>In practice</b>87 survey responses for OICO; a field study in a rehab hospital in Changsha for StepWise.</p></div>
      </li>
      <li class="hw-row rv">
        <span class="hw-n">02</span>
        <div class="hw-main"><p class="hw-k">Define</p><h3>Frame the problem, agree on what success looks like</h3><p>I turn findings into problem statements, journeys and an information architecture the team can argue with. I also pick the measures up front, so we know what “better” means before we design.</p></div>
        <div class="hw-side"><ul class="hw-tags"><li>Problem statements</li><li>Journey maps</li><li>Service blueprints</li><li>Card sorting</li><li>Tree testing</li></ul><p class="hw-proof"><b>In practice</b>OICO's IA came from open card sorting and unmoderated tree testing, not from opinion.</p></div>
      </li>
      <li class="hw-row rv">
        <span class="hw-n">03</span>
        <div class="hw-main"><p class="hw-k">Prototype</p><h3>Match the fidelity to the question</h3><p>Paper for flows, Figma and ProtoPie for interaction, Arduino when the product has a body. The goal is to learn the next thing quickly, not to polish early.</p></div>
        <div class="hw-side"><ul class="hw-tags"><li>Paper</li><li>Figma</li><li>ProtoPie</li><li>Arduino</li><li>3D printing</li></ul><p class="hw-proof"><b>In practice</b>For MICO, every device state had a trigger, a screen, an LED pattern and a sound, specified like UI components.</p></div>
      </li>
      <li class="hw-row rv">
        <span class="hw-n">04</span>
        <div class="hw-main"><p class="hw-k">Test &amp; iterate</p><h3>Let evidence decide</h3><p>I test each round with real users and standard measures, compare against the previous round, and change what the data points to.</p></div>
        <div class="hw-side"><ul class="hw-tags"><li>Usability tests</li><li>A/B tests</li><li>SEQ</li><li>UEQ</li><li>SUS</li><li>PREMO</li></ul><p class="hw-proof"><b>In practice</b>OICO went through five tested phases; final tests improved task ease and UEQ efficiency, dependability and perspicuity.</p></div>
      </li>
      <li class="hw-row rv">
        <span class="hw-n">05</span>
        <div class="hw-main"><p class="hw-k">Ship &amp; systematise</p><h3>Make the simple version real</h3><p>Fewer steps, clearer choices, one visual language. I document components and states so the design survives handoff and scales past the first release.</p></div>
        <div class="hw-side"><ul class="hw-tags"><li>Design systems</li><li>Specs &amp; handoff</li><li>Edge states</li><li>Brand consistency</li></ul><p class="hw-proof"><b>In practice</b>The Twinkly Prime app work and NOI Creative's new website are live.</p></div>
      </li>
    </ol>
    <h2 class="hw-sub rv">Working with people</h2>
    <ul class="hw-people">
      <li class="rv" style="--d:0ms"><h3>Run the process</h3><p>Most of my projects are team projects of three to five designers across research, interaction and prototyping. I plan around test checkpoints, so each phase ends with evidence the next one can build on.</p></li>
      <li class="rv" style="--d:70ms"><h3>Let data settle debates</h3><p>Shared metrics like SEQ and UEQ turn taste arguments into decisions. On OICO they made design discussions faster and kinder.</p></li>
      <li class="rv" style="--d:140ms"><h3>Facilitate</h3><p>As a teaching assistant at POLI.design I reviewed student work and ran feedback sessions. In projects I've run role-play and co-design workshops, and co-designed with clinicians at IRCCS Eugenio Medea.</p></li>
      <li class="rv" style="--d:210ms"><h3>Work across functions</h3><p>At NOI Creative I design for a real client, Twinkly, alongside people who build and ship. I've also worked in an interdisciplinary team with Panasonic and across Chinese, Italian and English-speaking teams.</p></li>
    </ul>
  </section>

  {contact_block('')}
</main>
{footer('')}
<script src="js/common.js?v={ver('js/common.js')}"></script>
<script src="js/home.js?v={ver('js/home.js')}"></script>
</body>
</html>
"""
    open(os.path.join(OUT, "index.html"), "w").write(page)


# ------------------------------------------------------------------ about
EXPERIENCE = [
    ("UI/UX Design Intern", "NOI Creative, Milan", "Jul 2026 – Present",
     "Product design for Twinkly (smart lights): the Twinkly Prime desktop and mobile app, onboarding, verification and consent flows, and the Twinkly Pop brand. Designed NOI Creative’s new motion-led website, now live at noicreative.com. Also interfaces for robotics products."),
    ("Teaching Assistant", "POLI.design, Politecnico di Milano", "Sep 2024 – Dec 2025",
     "Supported design studio courses: reviewed student work, ran feedback sessions and helped translate briefs into structured design processes."),
    ("Conference Assistant", "Tsinghua University × Politecnico di Milano", "Jun 2025",
     "Supported the organisation of a joint design conference, working across Chinese, Italian and English-speaking participants."),
    ("Exhibition Designer", "Huiwang Studio · Marmomac, Verona", "Sep 2022",
     "Designed and set up an exhibition booth for the international stone and design fair."),
]
WORKSHOPS = [
    ("Interdisciplinary Design Workshop", "Panasonic × Politecnico di Milano", "2025",
     "Developed a product concept with an interdisciplinary team, from brief to presentation."),
    ("Empathy Design Workshop", "IRCCS Eugenio Medea", "2025",
     "Explored design for children's rehabilitation together with clinicians — research with care for vulnerable users."),
]
EDUCATION = [
    ("MSc, Digital and Interaction Design", "Politecnico di Milano", "2025 – 2027", ""),
    ("BSc, Industrial Product Design", "Politecnico di Milano", "2022 – 2025", ""),
    ("Google UX Design Professional Certificate", "Google · Coursera", "2025", ""),
]
AWARDS = [
    ("Premio Achille Castiglioni — Special Mention", "OspitaMI Design · exhibited at ADI Design Museum", "2025", ""),
]


def entries(items):
    out = []
    for t, org, yr, d in items:
        out.append(f"""<div class="entry rv"><h3>{E(t)}</h3><p class="org">{E(org)} <span>· {E(yr)}</span></p>{f'<p class="d">{E(d)}</p>' if d else ''}</div>""")
    return "\n".join(out)


RING = [  # (asset, caption)
    ("huo/candle-wide", "Huo prototype"), ("other/photo-1", "Seceda, Dolomites"), ("cubi/blocks", "Cubì blocks"),
    ("oico/kit-box", "OICO kit"), ("other/photo-2", "Lago di Braies"), ("stepwise/handrail", "StepWise handrail"),
    ("huo/assembly", "Assembling Huo"), ("other/model-1", "Site model"), ("flowy/watch", "Flowy watch"),
    ("cubi/ar-table", "Cubì AR"), ("huo/hand-glow", "Listening state"), ("other/photo-3", "Val di Funes"),
    ("cubi/w-island", "Island world"), ("other/threshold", "Threshold"), ("oico/hands", "OICO prototype"),
    ("stepwise/stairs", "StepWise"), ("huo/base", "Four candles"), ("other/model-2", "Studio model"),
    ("cubi/w-glacier", "Glacier world"), ("other/unreal-life", "Unreal Life"),
]

ARCHIVE = [
    ("other/unreal-life", "Unreal Life", "VR narrative game · Virtual Prototyping, PoliMi · 2024",
     "A VR life-simulation exploring choices and consequences — narrative, gameplay and VR interaction design, team of two."),
    ("other/threshold", "Threshold", "Spatial interaction · Experience Design Workshop · 2025",
     "An immersive installation where projected traces react to visitors crossing between spaces."),
    ("other/hippodamus", "Hippodamus", "Speculative architecture · personal · 2024",
     "A modular, self-building vertical city: research, narrative and construction strategy."),
    ("other/model-2", "Models & making", "Physical prototyping · 2022 – 2026",
     "Site models, wood workshop and electronics: I like to test ideas with my hands as early as possible."),
]


def entries(items):
    out = []
    for t, org, yr, d in items:
        out.append(f"""<div class="entry rv"><h3>{E(t)}</h3><p class="org">{E(org)} <span>· {E(yr)}</span></p>{f'<p class="d">{E(d)}</p>' if d else ''}</div>""")
    return "\n".join(out)


def build_about():
    ring = "\n".join(f'<figure><figcaption>{i+1:02d}</figcaption><img src="assets/{a}.webp" alt="{E(c)}" loading="lazy" decoding="async"></figure>'
                     for i, (a, c) in enumerate(RING))
    arch = entries([(t, m.rsplit(' · ', 1)[0], m.rsplit(' · ', 1)[1], d) for a, t, m, d in ARCHIVE])
    page = head(f"About — {NAME}", BIO_SHORT, path="about.html") + f"""<body class="about">
<main class="page">
  {nav('', 'about')}
  <div class="col">
    <h1 class="about-h appear">Hi, I'm Lucia.</h1>
    <div class="prose appear" style="--appear-delay:80ms">
      <p>I'm a product designer based in Milan, currently studying <strong>Digital and Interaction Design</strong> at Politecnico di Milano and working as a UI/UX design intern at NOI Creative.</p>
      <p>I started in industrial design, so I think about products as whole systems — the screen, the object, the service around it and the person using all three. Most of my work lives where digital meets physical: phone and watch, TV and remote, a touchscreen on a machine.</p>
      <p>What I enjoy most is the loop: talk to people, find the real friction, prototype quickly, test, and make it simpler. I grew up between Italy and China and work fluently in Italian, Mandarin and English.</p>
      <p>Available for a full-time summer internship in 2027.</p>
    </div>
    <div class="ab-meta appear" style="--appear-delay:120ms">
      <span>{E(LOCATION)} · open to relocate</span>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a>
      <a class="printbtn" href="#" onclick="print();return false">Save as PDF ↓</a>
    </div>

    <p class="lbl rv" id="experience">Experience</p>
    {entries(EXPERIENCE)}
    <p class="lbl rv">Workshops</p>
    {entries(WORKSHOPS)}
    <p class="lbl rv">Education</p>
    {entries(EDUCATION)}
    <p class="lbl rv">Recognition</p>
    {entries(AWARDS)}
    <p class="lbl rv">Toolkit</p>
    <div class="prose rv"><p>Figma, prototyping and design systems · user interviews, surveys, usability testing (SUS, UEQ, SEQ, PREMO) · journey mapping, service blueprints · Adobe CC · Rhino, Blender, KeyShot · Unity, Arduino, C++ · Premiere, CapCut.</p>
    <p>Languages: Italian and Mandarin (native), English (professional, TOEIC 810), Spanish (basic).</p></div>

    <p class="lbl rv">Also made</p>
    {arch}
  </div>

  <div class="ring-stage" aria-label="Photographs and process images">
    <div class="ring">{ring}</div>
  </div>
  {contact_block('')}
</main>
{footer('')}
<script src="js/common.js?v={ver('js/common.js')}"></script>
<script src="js/about.js?v={ver('js/about.js')}"></script>
</body>
</html>
"""
    open(os.path.join(OUT, "about.html"), "w").write(page)


# ------------------------------------------------------------------ resume (printable)
def build_resume():
    """resume.html now lives inside about.html; keep the old URL working."""
    open(os.path.join(OUT, "resume.html"), "w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Resume — {E(NAME)}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="about.html">
<meta http-equiv="refresh" content="0; url=about.html#experience">
<script>location.replace('about.html#experience')</script></head>
<body><a href="about.html#experience">Resume has moved to About →</a></body></html>
""")


# ------------------------------------------------------------------ case studies
def build_cases():
    os.makedirs(os.path.join(OUT, "work"), exist_ok=True)
    for i, p in enumerate(PROJECTS):
        c = cases.CASES[p["key"]]
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        meta = "".join(f"<div><b>{E(k)}</b>{v}</div>" for k, v in c["meta"])
        tldr = "".join(f'<div class="rv" style="--d:{j*70}ms"><b>{E(k)}</b><p>{v}</p></div>' for j, (k, v) in enumerate(c["tldr"]))
        body = c["body"].replace("{A}", f"../assets/{p['key']}/").replace("{R}", "../assets/")
        page = head(f"{p['name']} — {NAME}", p["desc"], "../", og=f"assets/{p['key']}/og.jpg", path=f"work/{p['key']}.html") + f"""<body class="case">
<main class="page cs">
  {nav('../', '')}
  <div class="cbar" aria-label="Case study navigation">
    <a class="cb-name" href="../index.html" aria-label="Back to all work"><span class="cb-back">←</span><img src="../assets/{p['key']}/icon.png" alt="">{E(p['name'])}</a>
    <div class="cb-mid"><button class="cb-sec" type="button" aria-haspopup="true" aria-expanded="false"><span class="cb-cur">Overview</span><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.4"><path d="m2.5 4 2.5 2.5L7.5 4"/></svg></button><ol class="cb-menu" hidden></ol></div>
    <a class="cb-next" href="{nxt['key']}.html">Next: {E(nxt['name'])} →</a>
    <i class="cb-prog" aria-hidden="true"></i>
  </div>
  <header class="cs-head">
    <div class="cs-title appear"><img src="../assets/{p['key']}/icon.png" alt=""><h1>{E(p['name'])}</h1></div>
    <p class="cs-lede appear" style="--appear-delay:50ms">{c['lede']}</p>
    <div class="cs-meta appear" style="--appear-delay:90ms">{meta}</div>
  </header>
  <div class="cs-hero appear" style="--appear-delay:160ms"><img src="../assets/{c['hero']}.webp" alt="{E(p['name'])} hero" fetchpriority="high"></div>
  <div class="tldr">{tldr}</div>
  {body}
  <section class="next rv">
    <div class="k"><span>Next project</span><a href="../index.html">All works ↗</a></div>
    <a class="card-link {nxt['theme']}" href="{nxt['key']}.html">
      <img class="bg" src="../assets/{nxt['key']}/cover.webp" alt="" loading="lazy" style="object-position:center {nxt.get('focus', '55%')}">
      <div class="blur"></div>
      <div class="copy"><img src="../assets/{nxt['key']}/icon.png" alt=""><div><h3>{E(nxt['name'])}</h3><p>{E(nxt['kind'])}</p></div></div>
    </a>
  </section>
</main>
{footer('../')}
<script src="../js/common.js?v={ver('js/common.js')}"></script>
</body>
</html>
"""
        open(os.path.join(OUT, "work", f"{p['key']}.html"), "w").write(page)


def favicon():
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#000"/><text x="16" y="21.5" text-anchor="middle" font-family="Inter,Arial" font-size="14" font-weight="600" fill="#fff" letter-spacing="-0.5">LG</text></svg>')


if __name__ == "__main__":
    favicon(); build_home(); build_about(); build_resume(); build_cases()
    print("built:", sorted(os.listdir(OUT)), sorted(os.listdir(os.path.join(OUT, "work"))))
