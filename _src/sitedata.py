"""Shared site data: identity, links and the project index.
Edit here, then run:  python3 _src/build.py
"""

NAME = "Lucia Guan"
ROLE = "Product Designer"
EMAIL = "sumitanp76@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/lucia-guan"  # TODO: replace with your exact profile URL
LOCATION = "Milan, Italy"

BIO_SHORT = ("Product designer and Digital & Interaction Design MSc student at Politecnico di Milano. "
             "I design end-to-end, from research and flows to tested, high-fidelity interfaces.")

# order = order on the home deck
PROJECTS = [
    dict(key="twinkly", name="Twinkly", kind="Smart-lights app, flows + brand · Internship",
         desc="Internship work for Twinkly: a new desktop and mobile app, onboarding and consent flows, and the Twinkly Pop brand.",
         theme="dark", base="#120a24", tag="2026 · Internship"),
    dict(key="noi", name="NOI Creative", kind="Agency website, motion design · Internship",
         desc="Website redesign for NOI Creative: two directions, the shipped motion-led site and a pixel-mosaic journal.",
         theme="dark", base="#000000", tag="2026 · Live"),
    dict(key="flowy", name="Flowy", kind="AI focus companion · iOS + watchOS",
         desc="An AI-assisted focus companion that helps people with ADHD capture tasks, start sooner and recover from distraction.",
         theme="dark", base="#0d0f14", tag="2025 · Mobile + Wearable"),
    dict(key="mico", name="MICO", kind="Recipe app + kitchen companion · iOS + IoT",
         desc="A recipe app and a gesture-controlled kitchen companion that let beginners cook without touching their phone.",
         theme="light", base="#fffcf8", tag="2025 · Mobile + IoT"),
    dict(key="oico", name="OICO", kind="Cross-device TV ecosystem · TV + mobile",
         desc="A connected TV kit and companion app that turns passive viewing into time shared with people far away.",
         theme="dark", base="#121010", tag="2026 · TV + Mobile"),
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
for p in PROJECTS:
    p["href"] = f"work/{p['key']}.html"
