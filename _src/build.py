"""Static site generator for the portfolio. Run from anywhere:
    python3 /home/user/portfolio/_src/build.py
Writes index.html, about.html, resume.html and work/*.html.
"""
import os, sys, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sitedata import *      # noqa
import cases                # noqa

E = html.escape

ICONS = {
    "mail": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><rect x="1.5" y="3" width="13" height="10" rx="1.5"/><path d="m2 4 6 4.6L14 4"/></svg>',
    "linkedin": '<svg viewBox="0 0 16 16" fill="currentColor"><path d="M2.2 1h11.6c.66 0 1.2.54 1.2 1.2v11.6c0 .66-.54 1.2-1.2 1.2H2.2C1.54 15 1 14.46 1 13.8V2.2C1 1.54 1.54 1 2.2 1Zm1.9 4.9v6.6h2V5.9h-2Zm1-3.1a1.15 1.15 0 1 0 0 2.3 1.15 1.15 0 0 0 0-2.3Zm2.4 3.1v6.6h2V9.2c0-.9.2-1.7 1.3-1.7s1.1 1 1.1 1.8v3.2h2V8.9c0-1.8-.4-3.1-2.5-3.1-1 0-1.6.5-1.9 1v-.9H7.5Z"/></svg>',
    "doc": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M4 1.5h5.5L13 5v9.5H4z"/><path d="M9.5 1.5V5H13M6 8h5M6 10.5h5"/></svg>',
}


def head(title, desc, rel="", extra="", og="assets/og.jpg", path=""):
    SITE = "https://luciaaag.github.io/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="A minimal product-design portfolio website with a stacked card deck of case studies, a curved project index, a typewriter intro and a terminal footer with a small Breakout game. Case study pages walk through research, iteration and testing for mobile, wearable, TV, HMI and tangible projects.">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#000000">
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
<link rel="stylesheet" href="{rel}css/style.css">
{extra}
</head>
"""


def nav(rel, current):
    def a(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{rel}{href}"{cur}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>{label}</a>'
    return f"""<nav class="nav" aria-label="Primary">
  {a('index.html', NAME, 'name')}
  <div class="nav-center">{a('index.html', 'Works', 'works')}{a('about.html', 'About', 'about')}</div>
  <a href="mailto:{EMAIL}">Contact me</a>
</nav>"""


def dotfoot(rel):
    return f"""<footer class="dotfoot">
  <canvas data-text="{E(NAME)}" aria-label="{E(NAME)}" role="img"></canvas>
  <div class="fine"><span>© 2026 {E(NAME)} · {E(LOCATION)}</span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
</footer>"""


# ------------------------------------------------------------------ home
def build_home():
    cards, labs, majors, minors, dots = [], [], [], [], []
    for i, p in enumerate(PROJECTS):
        k = p["key"]
        cards.append(f"""<div class="card-wrap" data-href="{p['href']}" aria-hidden="{'false' if i == 0 else 'true'}">
      <div class="card {p['theme']}" role="link" aria-label="Open {E(p['name'])} case study" tabindex="-1">
        <div class="base" style="background:{p['base']}"></div>
        <div class="media"><img src="assets/{k}/cover.webp" alt="" decoding="async" {'fetchpriority="high"' if i == 0 else 'loading="eager"'}></div>
        <div class="blur"></div>
        <div class="copy"><div class="copy-in">
          <div class="head"><img src="assets/{k}/icon.png" alt=""><h2>{E(p['name'])}</h2></div>
          <p>{E(p['desc'])}</p>
        </div></div>
        <span class="view">View case study <svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 8 8 2M3.5 2H8v4.5"/></svg></span>
        <div class="dim"></div>
      </div>
    </div>""")
        labs.append(f'<div class="lab"><button type="button" aria-label="Show {E(p["name"])}"><span>{E(p["name"])}</span></button></div>')
        majors.append('<span class="tick major" aria-hidden="true"></span>')
        minors.append('<span class="tick minor" aria-hidden="true"></span>')
        dots.append(f'<button aria-label="Go to {E(p["name"])}"></button>')

    site_js = json.dumps(dict(email=EMAIL, linkedin=LINKEDIN, bio=BIO_SHORT,
                              projects=[dict(key=p["key"], name=p["name"], kind=p["kind"], href=p["href"]) for p in PROJECTS]))
    boot = """<script>(function(){var r=document.documentElement,s='playing';try{if(sessionStorage.getItem('intro-seen'))s='seen'}catch(e){}if(matchMedia('(prefers-reduced-motion: reduce)').matches)s='seen';r.dataset.intro=s})();</script>"""
    page = head(f"{NAME} — {ROLE}", BIO_SHORT, "", boot) + f"""<body class="home">
<h1 class="sr-only">{E(NAME)}, {E(ROLE)}</h1>

<div class="intro" aria-hidden="true">
  <div class="intro-surface">
    <div class="intro-line"><span class="intro-type"></span><span class="caret"></span>
      <span class="intro-note">Press any key to skip</span></div>
  </div>
</div>

<div class="home-scroll">
  <div class="sheet">
    <div class="rail appear" style="--appear-delay:65ms">
      <nav class="dial" aria-label="Projects">
        {''.join(m + l for m, l in zip(majors, labs))}
        {''.join(minors)}
        <span class="marker" aria-hidden="true"></span>
      </nav>
      <div class="dots">{''.join(dots)}</div>
    </div>
    <div class="main">
      {nav('', 'works')}
      <div class="stage appear" style="--appear-delay:0ms">
        <div class="deck">
          {''.join(cards)}
          <div class="deck-shadow"></div>
        </div>
        <div class="socials appear" style="--appear-delay:180ms">
          <a href="mailto:{EMAIL}" aria-label="Email">{ICONS['mail']}</a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{ICONS['linkedin']}</a>
          <a href="resume.html" aria-label="Resume">{ICONS['doc']}</a>
        </div>
      </div>
    </div>
  </div>
  <div class="home-spacer"></div>
  <footer class="term" aria-label="Terminal">
    <div class="term-in">
      <div class="term-head">~/lucia-guan $</div>
      <canvas aria-label="Breakout game"></canvas>
      <div class="term-out" aria-live="polite"></div>
      <div class="term-status"><b>Ready</b></div>
      <label class="term-box"><span class="p">→</span><input type="text" placeholder="Run breakout" aria-label="Terminal command" autocomplete="off" spellcheck="false"></label>
      <div class="term-hint">breakout · lucia-guan · enter to run · type help</div>
    </div>
  </footer>
</div>

<script>window.SITE={site_js};</script>
<script src="js/common.js"></script>
<script src="js/home.js"></script>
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
    </div>

    <p class="lbl rv">Experience</p>
    {entries(EXPERIENCE)}
    <p class="lbl rv">Workshops</p>
    {entries(WORKSHOPS)}
    <p class="lbl rv">Education</p>
    {entries(EDUCATION)}
    <p class="lbl rv">Recognition</p>
    {entries(AWARDS)}
    <p class="lbl rv">Toolkit</p>
    <div class="prose rv"><p>Figma, prototyping and design systems · user interviews, surveys, usability testing (SUS, UEQ, SEQ) · Adobe CC · Rhino, Blender, KeyShot · Unity, Arduino, C++ · Premiere, CapCut.</p>
    <p>Languages: Italian and Mandarin (native), English (professional, TOEIC 810), Spanish (basic).</p></div>

    <p class="lbl rv">Also made</p>
    {arch}

    <div class="rule"></div>
    <div class="links rv">
      <a href="mailto:{EMAIL}">{ICONS['mail']}Mail</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">{ICONS['linkedin']}LinkedIn</a>
      <a href="resume.html">{ICONS['doc']}Resume</a>
    </div>
  </div>

  <div class="ring-stage" aria-label="Photographs and process images">
    <div class="ring">{ring}</div>
  </div>
</main>
{dotfoot('')}
<script src="js/common.js"></script>
<script src="js/about.js"></script>
</body>
</html>
"""
    open(os.path.join(OUT, "about.html"), "w").write(page)


# ------------------------------------------------------------------ resume (printable)
def build_resume():
    def rows(items):
        return "\n".join(f"""<div class="entry"><h3>{E(t)}</h3><p class="org">{E(org)} <span>· {E(yr)}</span></p>{f'<p class="d">{E(d)}</p>' if d else ''}</div>""" for t, org, yr, d in items)
    page = head(f"Resume — {NAME}", BIO_SHORT, "", path="resume.html", extra="""<style>
@media print { body{background:#fff} .page{border-radius:0;padding:0} .nav,.printbtn{display:none} .col{margin:0;width:100%} .about-h{margin-top:0} .entry{break-inside:avoid} }
.rs-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 3rem;width:min(52rem,100%)} .rs-top{display:flex;justify-content:space-between;align-items:flex-end;width:min(52rem,100%);margin-top:7rem}
.rs-top .c{font-size:.8125rem;color:var(--corpo);text-align:right;line-height:1.6} .printbtn{font-size:.8125rem;color:var(--corpo);border-bottom:1px solid var(--line)}
@media (max-width:767px){.rs-grid{grid-template-columns:1fr}.rs-top{flex-direction:column;align-items:flex-start;gap:1rem;margin-top:4rem}.rs-top .c{text-align:left}}
</style>""") + f"""<body>
<main class="page" style="padding-bottom:5rem">
  {nav('', '')}
  <div class="col" style="width:auto;margin-left:14%">
    <div class="rs-top"><div><h1 class="about-h" style="margin:0 0 .4rem">{E(NAME)}</h1><p style="margin:0;color:var(--corpo);font-size:.9375rem">{E(ROLE)} · MSc Digital & Interaction Design, Politecnico di Milano</p></div>
      <div class="c">{E(LOCATION)} · open to relocate<br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{LINKEDIN}">{LINKEDIN.replace('https://www.', '')}</a><br><a class="printbtn" href="#" onclick="print();return false">Save as PDF ↓</a></div></div>
    <div class="prose" style="width:min(52rem,100%);margin-top:2rem"><p>Product designer working end-to-end — research, flows, prototyping and testing — across mobile, wearable, TV and physical products. Available for a full-time summer internship in 2027.</p></div>
    <div class="rs-grid">
      <div><p class="lbl">Experience</p>{rows(EXPERIENCE)}<p class="lbl">Workshops</p>{rows(WORKSHOPS)}</div>
      <div><p class="lbl">Education</p>{rows(EDUCATION)}<p class="lbl">Recognition</p>{rows(AWARDS)}
        <p class="lbl">Selected projects</p>{rows([(p['name'], p['kind'], p['tag'].split(' ')[0], '') for p in PROJECTS])}
        <p class="lbl">Skills</p><div class="prose"><p>Figma · prototyping · design systems · user interviews · surveys · usability testing (SUS, UEQ, SEQ, PREMO) · journey mapping · service blueprints · Adobe CC · Rhino · Blender · KeyShot · Unity · Arduino</p><p>Italian, Mandarin (native) · English (TOEIC 810) · Spanish (basic)</p></div></div>
    </div>
  </div>
</main>
<script src="js/common.js"></script>
</body>
</html>
"""
    open(os.path.join(OUT, "resume.html"), "w").write(page)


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
{dotfoot('../')}
<script src="../js/common.js"></script>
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
