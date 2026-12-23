"""Shared site data: identity, links and the project index.
Edit here, then run:  python3 _src/build.py
"""

NAME = "Lucia Guan"
ROLE = "Product Designer"
EMAIL = "sumitanp76@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/lucia-guan-7532b72b1/"
LOCATION = "Milan, Italy"

BIO_SHORT = ("Product designer and Digital & Interaction Design MSc student at Politecnico di Milano. "
             "I design end-to-end, from research and flows to tested, high-fidelity interfaces.")

# order = order on the home deck
PROJECTS = [
    dict(key="oico", name="OICO", kind="Cross-device TV ecosystem · TV + mobile",
         desc="A connected TV kit and companion app that turns passive viewing into time shared with people far away.",
         theme="dark", base="#160b06", focus="0%", card_focus="0%", tag="2026 · TV + Mobile"),
    dict(key="twinkly", name="Twinkly", kind="Smart-lights app and flows · Internship",
         desc="Internship work for Twinkly: a concept for a new desktop and mobile app, plus onboarding, consent and profile flows.",
         theme="dark", base="#120a24", tag="2026 · Internship"),
    dict(key="noi", name="NOI Creative", kind="Agency website, motion design · Internship",
         desc="Website redesign for NOI Creative: two directions, the shipped motion-led site and a pixel-mosaic journal.",
         theme="dark", base="#000000", tag="2026 · Live"),
    dict(key="flowy", name="Flowy", kind="AI focus companion · iOS + watchOS",
         desc="An AI-assisted focus companion that helps people with ADHD capture tasks, start sooner and recover from distraction.",
         theme="dark", base="#050a14", tag="2025 · Mobile + Wearable", focus="8%", card_focus="4%"),
    dict(key="mico", name="MICO", kind="Recipe app + kitchen companion · iOS + IoT",
         desc="A recipe app and a gesture-controlled kitchen companion that let beginners cook without touching their phone.",
         theme="light", base="#fffcf8", tag="2025 · Mobile + IoT"),
    dict(key="entanglement", name="Entanglement", kind="Podcast + interactive web player · Web",
         desc="A podcast series on digital art and a web player where episodes, artworks and transcript move together on one map.",
         theme="dark", base="#1a1a1c", tag="2025 · Web + Audio"),
    dict(key="anescape", name="AnEscape", kind="Kids wearable + game + apps · Wearable",
         desc="A fitness band, a movement game and two apps that teach children to move more and to care about endangered animals.",
         theme="dark", base="#2f4a2a", tag="2025 · Wearable + App"),
    dict(key="stepwise", name="StepWise", kind="Product-service system · rehab + app",
         desc="A home stair-rehabilitation service that keeps post-stroke recovery going after patients leave the hospital.",
         theme="light", base="#ece9e4", tag="2024 · Service + App"),
    dict(key="huo", name="Huo", kind="Embodied interaction · tangible",
         desc="Interactive candles that quietly keep conversation alive around a shared table.",
         theme="dark", base="#0a0807", tag="2025 · Tangible"),
    dict(key="cubi", name="Cubì", kind="Phygital learning toy · AR + Unity",
         desc="Magnetic blocks, AR and small playable worlds that keep children's creations alive after they are taken apart.",
         theme="dark", base="#2c3a22", tag="2025 · AR + Physical"),
]
# taken off the site; content and images are kept, delete a key here to bring a project back
HIDDEN = {"anescape", "stepwise"}
PROJECTS = [p for p in PROJECTS if p["key"] not in HIDDEN]
for p in PROJECTS:
    p["href"] = f"work/{p['key']}.html"

# home grid: outcome-led headline, platform filters, year, context
EXTRA = {
    "twinkly": ("A clearer app and first-run journey for a smart-lights brand, now live on iOS and Android.", ["Mobile", "Web", "Brand"], "2026", "Internship"),
    "noi": ("A motion-led studio website: two directions, one chosen and shipped.", ["Web"], "2026", "Internship · Live"),
    "flowy": ("Helping people with ADHD start tasks sooner and recover from distraction.", ["Mobile", "Wearable"], "2025", "iOS + watchOS"),
    "mico": ("Following a recipe on your phone without touching it.", ["Mobile", "Physical"], "2025", "iOS + IoT"),
    "oico": ("Turning a passive TV into a social hub, tested over five prototype rounds.", ["TV", "Mobile", "Physical"], "2026", "TV + companion app"),
    "entanglement": ("A web player where audio, artworks and transcript move on one map.", ["Web"], "2025", "Responsive web"),
    "anescape": ("A wearable game that gets kids moving and caring about endangered animals.", ["Wearable", "Mobile"], "2025", "Solo project"),
    "stepwise": ("Keeping stroke rehabilitation going at home, as a hospital service.", ["Service", "Mobile", "Physical"], "2024", "Service design"),
    "huo": ("Candles that respond to a conversation and keep phones off the table.", ["Physical"], "2025", "Tangible"),
    "cubi": ("Letting children keep playing with what they build, through AR.", ["Physical"], "2025", "AR + Unity"),
}
# small line under each project name in the home sidebar
LABEL = {
    "twinkly": "Mobile & Web Product",
    "noi": "Web Design",
    "flowy": "AI Product Envisioning",
    "mico": "HCI & IoT Design",
    "oico": "TV & IoT Product",
    "entanglement": "Event & Web Design",
    "huo": "Embodied Interaction",
    "cubi": "AR & Metaverse",
}
FILTERS = ["Mobile", "Web", "Wearable", "TV", "Service", "Physical"]
for p in PROJECTS:
    p["headline"], p["cats"], p["year"], p["ctx"] = EXTRA[p["key"]]
    p["label"] = LABEL[p["key"]]
