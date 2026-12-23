"""Case-study content. {A} = this project's asset folder, {R} = assets root.
Every section is plain HTML built with the small helpers below."""


def sec(n, label, title, inner):
    return f"""<section class="sec">
  <div class="sec-k rv"><span>{n:02d}</span><i>{label}</i></div>
  <div class="sec-b">
    <h2 class="rv">{title}</h2>
    {inner}
  </div>
</section>"""


def p(*paras):
    return "".join(f'<p class="rv">{x}</p>' for x in paras)


def fig(inner, cap="", cls="full", panel="panel"):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="fig {cls} rv"><div class="{panel}">{inner}</div>{c}</figure>'


def figs(cols, items, cls="full"):
    """items: (inner, panel_class, caption)"""
    g = "".join(f'<figure class="fig rv" style="margin:0;--d:{i*80}ms"><div class="{pc}">{inner}</div>{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'
                for i, (inner, pc, cap) in enumerate(items))
    return f'<div class="fig {cls}"><div class="grid{cols}">{g}</div></div>'


def img(src, alt="", cls=""):
    return f'<img src="{src}.webp" alt="{alt}" class="{cls}" loading="lazy" decoding="async">'


def stats(items):
    return '<div class="stats">' + "".join(f'<div class="stat rv" style="--d:{i*80}ms"><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(items)) + "</div>"


def quote(t, who):
    return f'<blockquote class="quote rv"><p>“{t}”</p><cite>{who}</cite></blockquote>'


def lst(items):
    return '<ol class="list">' + "".join(f'<li class="rv"><span>{i+1:02d}</span><div><h4>{a}</h4><p>{b}</p></div></li>' for i, (a, b) in enumerate(items)) + "</ol>"


def cards(items):
    return f'<div class="cards n{len(items)}">' + "".join(f'<div class="rv" style="--d:{i*70}ms"><b>{k}</b><h4>{a}</h4><p>{b}</p></div>' for i, (k, a, b) in enumerate(items)) + "</div>"


def ba(before, after, lb="Before", la="After"):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return f'<div class="ba rv"><div><b>{lb}</b><ul>{li(before)}</ul></div><div class="after"><b>{la}</b><ul>{li(after)}</ul></div></div>'


def flow(steps):
    return '<div class="flow rv">' + '<i>→</i>'.join(f"<span>{s}</span>" for s in steps) + "</div>"


def chips(xs):
    return '<div class="chips rv">' + "".join(f"<span>{x}</span>" for x in xs) + "</div>"


def swatches(xs):
    return '<div class="swatches rv">' + "".join(f'<span style="background:{c};color:{t}">{c}</span>' for c, t in xs) + "</div>"


def states(items):
    """items: (n, title, sensor, text) -> device screen states"""
    return '<div class="states">' + "".join(
        f'<div class="rv" style="--d:{i*80}ms"><img src="{{A}}o-photo-{n}.webp" alt="{t}" loading="lazy"><h4>{t}</h4><b>{s}</b><p>{x}</p><img class="ui" src="{{A}}o-ui-{n}.webp" alt="{t}: LED, screen and sound" loading="lazy"></div>'
        for i, (n, t, s, x) in enumerate(items)) + "</div>"


def steps(items):
    """items: (asset, caption) -> numbered photo grid"""
    return '<div class="fig full"><div class="grid4">' + "".join(
        f'<figure class="fig rv" style="margin:0;--d:{(i%4)*70}ms"><div class="panel ar-16">{img(a, c, "cover-img")}</div><figcaption><span>{i+1:02d}</span> {c}</figcaption></figure>'
        for i, (a, c) in enumerate(items)) + "</div></div>"


def icons(n):
    return '<div class="icons rv">' + "".join(f'<img src="{{A}}ic-{i}.svg" alt="" loading="lazy">' for i in n) + "</div>"


CASES = {}

# =====================================================================  FLOWY
CASES["flowy"] = dict(
    hero="flowy/hero",
    lede='A focus companion for people with ADHD. <em>Less friction to start, gentler ways to recover.</em>',
    meta=[("Role", "UX research, interaction &amp; UI design"), ("Timeline", "Sep – Dec 2025"),
          ("Team", "3 designers"), ("Context", "Google UX Design Certificate, extracurricular"),
          ("Platforms", "iOS · watchOS"), ("Methods", "Survey (n=35), interviews (n=5), persona, journey map, prototyping, testing")],
    tldr=[("Problem", "For people with ADHD the phone is both the tool and the distraction. Productivity apps add steps, notifications and guilt."),
          ("Insight", "Intent gets lost in the seconds between “I should do this” and actually recording it. Every extra tap is a chance to drift."),
          ("Solution", "A phone + watch system: voice capture anywhere, AI task breakdown, an immersive focus mode and stress-aware nudges."),
          ("My part", "Survey and interview design, synthesis, persona and journey map, information architecture, flows and the hi-fi UI.")],
    body=
    sec(1, "Context", "The phone is both the productivity tool and the distraction.",
        p("ADHD affects executive functions such as <strong>task initiation, attention regulation and time management</strong>. Digital tools promise help but often bring the opposite: more notifications, more decisions, more cognitive load.",
          "We wanted to understand where exactly attention breaks during a normal day, and design something that protects it instead of competing for it.")
        + stats([("65%", "get distracted right after unlocking their phone"), ("81%", "struggle to maintain focus during a task"), ("35", "people with ADHD surveyed via Reddit, WhatsApp and Instagram"), ("5", "in-depth interviews, online and offline")])
        + figs(2, [(img("{A}glow", "Person lit by a phone screen", "cover-img"), "panel ar-4-3", "Every unlock is an invitation to drift."),
                   (img("{A}crowd", "Blurred crowd", "cover-img"), "panel ar-4-3", "Time blindness: the day moves faster than the plan.")]))
    + sec(2, "Research", "Users don't need more tools. They need less friction.",
          p("From the survey and interviews we built an empathy map and a primary persona, <strong>Joseph, 22, a remote designer in Turin</strong>, who struggles to start large tasks, loses intent between thinking and doing, and feels guilty after procrastinating.")
          + quote("I don't need more productivity tools; I need less friction.", "Interview participant")
          + cards([("01", "Loss of intent", "Ideas vanish before they are written down — opening the phone to note something leads somewhere else."),
                   ("02", "Starting is the hardest part", "Big tasks feel overwhelming, so they are postponed until anxiety takes over."),
                   ("03", "Interruptions are expensive", "Once focus breaks, getting back into the task is slow and frustrating."),
                   ("04", "Motivation needs feedback", "External validation and visible progress keep momentum — guilt does not.")]))
    + sec(3, "Define", "How might we help people capture, start and stay with a task — without adding load?",
          p("Mapping Joseph's day from waking up to reflecting on finished work showed five moments where design can help. Each became a design principle and, later, a feature.")
          + lst([("Capture", "Reduce intention loss: record a task in one gesture, from any device, before the thought disappears."),
                 ("Simplify", "Reduce cognitive load: break big tasks into small, concrete steps."),
                 ("Focus", "Support sustained attention with a calm, immersive work mode."),
                 ("Recover", "Make it easy to resume after interruptions, without judgement."),
                 ("Reflect", "Make progress visible and reward it gently to build habits.")])
          + p('<strong>Goal statement —</strong> design a multi-device AI system that helps ADHD users capture tasks, reduce cognitive load, enter focus states, recover from interruptions and maintain long-term attention wellbeing.'))
    + sec(4, "Concept", "Phone as the hub, watch as the always-there companion.",
          p("The smartphone handles planning, AI assistance and daily task management. The watch offers real-time sensing, one-tap actions and adaptive reminders — so most interactions never require unlocking the phone at all.")
          + flow(["Thought appears", "Voice capture on watch", "AI breaks it into steps", "Start focus", "Gentle reward"])
          + fig('<div class="phones">' + img("{A}home", "Flowy home") + img("{A}tasks", "Today's tasks") + img("{A}stress", "Daily overview") + img("{A}focus", "Focus timer") + '</div>',
                "Home, today's tasks, daily overview and the immersive focus timer.", panel="panel dark"))
    + sec(5, "Features", "Five features, each mapped to one moment of friction.",
          cards([("Capture", "Multi-device voice input", "Tap the watch, say the task, done. The AI detects tasks and confirms them for you."),
                 ("Simplify", "AI task breakdown", "Choose the level of detail — 3, 6 or 10 steps — so starting always feels possible."),
                 ("Focus", "Immersive focus interface", "One step on screen, a timer, optional music. Extend, pause or finish early without penalties."),
                 ("Recover", "Stress-aware support", "The wearable notices rising stress and suggests a short reset before continuing."),
                 ("Reflect", "Gentle reward system", "Badges and a friendly companion celebrate progress instead of punishing missed goals.")])
          + figs(2, [(img("{A}watch", "Flowy on the wrist", "cover-img"), "panel ar-4-3", "Watch: quick capture and focus timer at a glance."),
                     ('<div class="phones tight" style="padding-top:8%">' + img("{A}breakdown") + img("{A}reward") + '</div>', "panel dark ar-4-3", "Step-by-step progress and a gentle stress check-in.")]))
    + sec(6, "Structure", "A small, predictable information architecture.",
          p("We kept navigation to four areas — <strong>Today, Focus, AI helper and Profile</strong> — and mirrored the most urgent actions on the watch. User flows were designed around two entry points: a sudden thought (capture) and a planned session (start task), both converging on the same focus experience and reward loop.")
          + chips(["Sign-up &amp; pairing", "Today's tasks", "Task capture", "AI breakdown", "Immersive focus", "Stress tracking", "Badges", "History", "AI companion"])
          + p("The visual system uses a calm deep-blue palette, soft gradients and generous type (Bricolage Grotesque) to lower visual noise.")
          + swatches([("#042E5D", "#fff"), ("#67BBFF", "#042E5D"), ("#7FB2E9", "#042E5D"), ("#CEE2FF", "#042E5D"), ("#95C7A4", "#042E5D"), ("#C4D161", "#042E5D")]))
    + sec(7, "Reflection", "What I'd take into a fintech product.",
          p("Designing for attention taught me that every screen spends a little of the user's focus. The best flows here were the ones with <strong>fewer decisions, clear next steps and forgiving recovery</strong> — the same principles that make money tasks feel calm instead of stressful.",
            "Next, I'd run a longitudinal diary study to see whether gentle rewards actually build habits over weeks, and A/B test the breakdown levels to find the right default.")),
)

# =====================================================================  OICO
CASES["oico"] = dict(
    hero="oico/kit-scene",
    lede='A TV kit, remote, camera and app for <em>watching together, even when apart.</em>',
    meta=[("Role", "Research, interaction design, UI, testing"), ("Timeline", "Feb – Jun 2026"),
          ("Team", "5 designers"), ("Context", "MSc Digital &amp; Interaction Design, PoliMi"),
          ("Platforms", "TV OS · iOS companion · hardware kit"), ("Methods", "Expert review, card sorting, tree testing, co-design, usability tests, A/B, SUS, UEQ, SEQ, PREMO")],
    tldr=[("Problem", "Remote workers in small apartments struggle to switch off and feel isolated, while the biggest screen at home, the TV, sits passive."),
          ("Approach", "Expert reviews of 7 TV systems, tests with 10 target users, an 87-person survey, then five prototyping phases, each one tested."),
          ("Solution", "A plug-in kit and companion app that turn any TV into a scene-aware, social hub: Work, Cinema, Relax, and co-watching with friends."),
          ("Outcome", "Final tests improved task ease (SEQ) on core flows and UEQ efficiency, dependability and perspicuity; the app showed no major usability issues.")],
    body=
    sec(1, "Context", "The living-room TV used to bring people together. Now it mostly doesn't.",
        p("Single-person households keep growing, and more people work from home in small apartments. The same room is office, cinema and living room, so it is hard to <strong>detach from work</strong>, and days pass with little real contact with anyone.",
          "Meanwhile the largest display in the home, the TV, sits passive. Video calls exist, streaming exists, but <strong>watching something together at a distance</strong> still means juggling apps, links and phones.")
        + stats([("29%", "of US households were single-person in 2022"), ("60%", "of surveyed users find current co-presence tools fragmented"), ("80%", "struggle to separate activities in multipurpose spaces")])
        + fig(img("{A}tv-room", "TV in a living room"), "The starting point: a normal TV in a normal living room."))
    + sec(2, "Research", "Three methods, one question: what do today's smart TVs get wrong?",
          p("We ran <strong>expert reviews of 7 TV ecosystems</strong> (heuristic evaluation and cognitive walkthrough), <strong>user tests with 10 remote workers</strong> followed by semi-structured interviews, and a <strong>questionnaire with 87 respondents</strong> on smart-TV habits.",
            "The insights were consistent: people want the room to adapt to their routine, want company that feels natural rather than scheduled, and want to stay in control of what others can see.")
          + fig(img("{A}db-research", "Research process"), "Research process: expert reviews → user tests (usability, hierarchical task analysis, SEQ, UEQ, PREMO) → interviews, plus a questionnaire.", panel="panel dark")
          + cards([("01", "Flexible ambience", "Use IoT to adapt the home to the user's different daily activities."),
                   ("02", "Remote social moments", "Enable meaningful co-presence and co-watching with people who are far away."),
                   ("03", "Privacy and autonomy", "Let users control their visibility status in every social feature.")])
          + chips(["Expert review", "Heuristic evaluation", "Cognitive walkthrough", "Hierarchical task analysis", "Questionnaire", "Semi-structured interviews", "Card sorting", "Tree testing", "Co-design", "Usability testing", "A/B testing", "5-second test", "SUS", "UEQ", "SEQ", "PREMO"]))
    + sec(3, "Pivot", "From a whole new TV to a kit that upgrades the one you have.",
          p("Our first direction was a complete smart TV. Technical and commercial analysis showed it would be expensive and slow to adopt. We pivoted to an <strong>external kit</strong> that plugs into any existing TV.",
            "The decision cut the cost of entry and let the experience live mostly in software, where we could iterate quickly.")
          + fig(img("{A}db-hardware", "TV stick, remote and webcam"), "The kit: a plug-and-play TV stick, a remote with a trackpad and shortcuts, and a webcam with a physical tilt-back privacy hinge.", panel="panel dark")
          + cards([("Stick", "Plug and play", "Connects to any TV through HDMI; no new screen to buy."),
                   ("Remote", "Trackpad and shortcuts", "Scene and invite shortcuts sit on top, so the main actions are one press away."),
                   ("Webcam", "Privacy by hinge", "Tilting the camera back physically covers the lens: privacy you can see.")])
          + figs(2, [(img("{A}kit-box", "OICO kit packaging", "cover-img"), "panel ar-4-3", "The kit: hub, camera, remote and lights."),
                     (img("{A}hands", "Prototype of the remote", "cover-img"), "panel ar-4-3", "Testing the physical remote prototype.")]))
    + sec(4, "Solution", "How might we help remote workers in small apartments feel less alone in their daily routines?",
          p("Our answer is OICO: an IoT ecosystem that turns the TV into the centre of the room. <strong>Scenes</strong> like Work, Cinema or Relax reshape lights, devices and the TV itself, and <strong>low-friction co-presence</strong> lets friends watch and talk together from different homes.")
          + fig(img("{A}db-solution", "OICO solution overview"), "One home, several scenes: the TV suggests what to do next, and lights and devices follow.", panel="panel dark")
          + fig('<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/0uxp0fZ4XHg" title="OICO concept video" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe></div>', "Concept video.", panel="panel dark"))
    + sec(5, "Scenes", "The whole screen changes with what you are doing.",
          p("The home dashboard adapts its colours, background and widgets to the active scene: <strong>productivity tools during working hours, immersive entertainment by evening</strong>, a calm clock at night.",
            "Creating a scene takes a few steps: pick the connected devices, set how they behave, and choose which TV widgets appear. When the scene starts, the whole room changes with it.")
          + fig(img("{A}db-scenes", "Home in four scenes"), "The same home in Work, None, Cinema and Sleep.", panel="panel dark")
          + figs(2, [(img("{A}db-scene-active", "Active scene"), "panel dark ar-1", "Active scene: what is on now, what comes next, and the devices involved."),
                     (img("{A}db-scene-create", "Create a scene"), "panel dark ar-1", "Create a scene: choose what the TV should do when the scene starts.")])
          + fig(img("{A}db-store-room", "App store on the TV"), "The app store in context: recents, entertainment, productivity and fitness.", panel="panel dark"))
    + sec(6, "Social", "Company without the effort of a call.",
          p("The social layer brings contacts, a shared events calendar and <strong>watch-together</strong> sessions into the TV itself, so inviting someone is as easy as choosing a film. Hands-free video calls on the big screen let friends share a moment without holding a phone.")
          + figs(2, [(img("{A}db-social", "Social home"), "panel dark ar-1", "Social home: contacts, events calendar, pending invites and suggestions."),
                     (img("{A}db-friend", "Friend profile"), "panel dark ar-1", "A friend's page: what you will watch together next, and pending invites.")])
          + fig(img("{A}db-call", "Video call on the TV"), "Hands-free video call on the TV, with the webcam on top of the screen.", panel="panel dark")
          + fig(img("{A}tv-social", "Home with social widgets"), "The home screen keeps friends close: the next cinema event, what to keep watching, and who is online.", panel="panel ink"))
    + sec(7, "Companion", "The phone does what the remote does badly.",
          p("Research showed that <strong>typing on a TV is the biggest source of friction</strong>. The companion app takes it away: onboarding, adding contacts and sending co-watching invites happen on the phone. It also controls ambience and devices, and works as the store for compatible lights and accessories.",
            "It uses the same warm, low-light visual language as the TV (Work Sans, amber accents on dark).")
          + fig(img("{A}db-app-screens", "Companion app screens"), "Companion app: calls, screen mirroring, device detail and pairing a new device.", panel="panel dark")
          + fig('<div class="phones trio">' + img("{A}app-ambience", "Ambience") + img("{A}app-ac", "Climate control") + img("{A}app-shop", "Shop") + '</div>', "Ambience, device control and shop.", panel="panel dark")
          + fig(img("{A}db-app-hand", "Companion app in hand"), "Home: mirroring, remote control, contacts and the next shared event.", panel="panel dark"))
    + sec(8, "Iteration", "Five phases, each one built on the last test.",
          p("We moved from information architecture to lo-fi, mid-fi, hi-fi and the final product, <strong>testing mostly with target users</strong> at every step: open card sorting and unmoderated tree testing for the IA, participatory prototyping and A/B tests for early drafts, then usability tests with SEQ, PREMO and UEQ.",
            "Two problems kept recurring: <strong>ambiguous labelling</strong> and a <strong>lack of confirmation</strong> after actions like starting a scene or sending an invite.")
          + fig(img("{A}db-process", "Prototyping process"), "Prototyping process: methods and number of participants in each phase.", panel="panel dark")
          + ba(["Labels described technology, not intent", "Actions gave no visible confirmation", "Scene and invite buried in menus", "A call button users rarely needed"],
               ["Labels rewritten around what people want to do", "Clear feedback after every state change", "Scene and invite shortcuts moved to the top of the remote", "Call button removed, simplifying the remote"]))
    + sec(9, "Validation", "Measured improvements, not just better-looking screens.",
          p("Target users tested the complete ecosystem with heuristic and usability evaluations, and we compared the results with the legacy smart TVs tested during research.")
          + fig(img("{A}db-metrics", "PREMO and SEQ results"), "PREMO emotions and SEQ task ease: final OICO tests (yellow) against the research-phase tests (grey).", panel="panel dark")
          + lst([("Task ease (SEQ)", "Core tasks became easier: screen mirroring, downloading an app and setting a timer all improved."),
                 ("Emotion (PREMO)", "More positive emotions overall; the one spike in boredom pointed us to onboarding pace."),
                 ("Experience (UEQ)", "Improvements across scales, especially efficiency, dependability and perspicuity."),
                 ("Companion app", "Validated with no major usability issues across Ambience, Social, Shop and device control.")])
          + fig(img("{A}kit-scene2", "OICO kit next to a TV"), "Final concept: the kit upgrades any TV into a shared space."))
    + sec(10, "Reflection", "What I learned.",
          p("The pivot was the most valuable decision of the project: it came from looking at cost and adoption, not just user desirability. Working in a team of five, I learned to <strong>let metrics settle debates</strong>: SEQ and UEQ results made design discussions faster and kinder.",
            "Team: Diana Berselli, Diletta B. Canè, Lucia Guan, Vittorio Paltrinieri, Denny Shu.")),
)

# =====================================================================  BARSETTO
CASES["barsetto"] = dict(
    hero="barsetto/cover",
    lede='A coffee machine touchscreen that <em>remembers how each person likes their coffee.</em>',
    meta=[("Role", "Solo — research, IA, interaction &amp; UI"), ("Timeline", "Jun – Sep 2025"),
          ("Team", "Personal project"), ("Type", "HMI · embedded touchscreen"),
          ("Display", "Wide 8:3 touchscreen"), ("Methods", "Competitive analysis, task analysis, wireframing, grid system, usability walkthroughs")],
    tldr=[("Problem", "Coffee machine interfaces hide powerful options behind cryptic icons and deep menus, so most people only ever press one button."),
          ("Approach", "Mapped the brewing task step by step, defined three principles, explored two concepts on a strict grid."),
          ("Solution", "Profiles, card-based coffee browsing and big, tactile sliders — every adjustment visible before you brew."),
          ("Craft", "A modular grid and component set designed for an unusual wide display and touch at arm's length.")],
    body=
    sec(1, "Context", "Great machine, confusing screen.",
        p("Modern bean-to-cup machines can make dozens of drinks, but their interfaces often feel like settings menus. People share one machine with different tastes, and the screen rarely helps them get the coffee they actually want.")
        + figs(2, [('<div style="padding:8% 18%">' + img("{A}machine", "Barsetto machine") + '</div>', "panel", "The machine and its wide touchscreen."),
                   (img("{A}machine-side", "Barsetto machine", "cover-img"), "panel ar-1", "")]))
    + sec(2, "Principles", "Three principles for a screen you use half-awake.",
          lst([("Understand", "Clearly see what the machine is doing and what each option will change."),
               ("Anticipate", "Remember people and their favourites, so the right coffee is the first thing on screen."),
               ("Organise", "A multi-level, card-based classification: Classic, Barista and My Brew, instead of one long list.")])
          + flow(["Select profile", "Browse coffee cards", "Customise", "Save as favourite", "Brew"]))
    + sec(3, "Structure", "A grid built for an 8:3 display.",
          p("The wide, short display made standard mobile patterns fail. I built a <strong>modular grid</strong> with fixed card sizes, then explored two layout concepts in wireframes before moving to visual design.")
          + fig(img("{A}grid", "Grid system"), "Grid system and card modules.", panel="panel")
          + figs(2, [(img("{A}wire-1"), "panel", "Concept A: dashboard."), (img("{A}wire-2"), "panel", "Concept B: card morphology.")]))
    + sec(4, "Profiles", "Start from the person, not the menu.",
          p("The first screen asks <strong>who is brewing</strong>. Each profile keeps recent drinks and favourites, so the most common coffee is always one tap away.")
          + fig(img("{A}ui-profiles", "Profile selection"), "Profile selection with friendly avatars.", panel="panel ink ui-wide")
          + fig(img("{A}ui-home", "Home"), "Home: My Brew, Favourite, Classic, On Tap and Barista.", panel="panel ink ui-wide"))
    + sec(5, "Customise", "Every adjustment is visible and reversible.",
          p("Strength, size, dose and milk ratio use large sliders and segmented controls designed for touch at arm's length. Defaults are always one tap away, and the result can be saved as a favourite.")
          + fig('<div class="ui-stack">' + img("{A}ui-strength", "Strength and size") + img("{A}ui-dose", "Dose and milk ratio") + img("{A}ui-adjust", "Barista adjustments") + '</div>',
                "Coffee strength and size · dose and milk ratio · barista adjustments.", panel="panel ink")
          + figs(2, [(img("{A}ui-types"), "panel ink ui-wide", "Classic coffee types."), (img("{A}ui-menu"), "panel ink ui-wide", "Quick menu: intensity and size.")]))
    + sec(6, "Reflection", "Small screen, big lesson.",
          p("Designing an embedded HMI meant respecting hardware constraints — screen ratio, viewing distance, wet hands. It made me much more disciplined about <strong>hierarchy and defaults</strong>: when there's no room for everything, you decide what matters most.")),
)

# =====================================================================  STEPWISE
CASES["stepwise"] = dict(
    hero="stepwise/cover",
    lede='A home stair-training service that <em>keeps post-stroke recovery going after discharge.</em>',
    meta=[("Role", "User research, design strategy, interaction design"), ("Timeline", "Jan – Jun 2024"),
          ("Team", "3 designers"), ("Context", "Service Design Methodology, PoliMi"),
          ("Deliverables", "Product, app, therapist dashboard, service blueprint"), ("Methods", "Field study, interviews, stakeholder map, journey, blueprint")],
    tldr=[("Problem", "After discharge, most stroke patients continue rehab at home — without equipment, guidance or confidence on stairs."),
          ("Research", "Field study at San Zhi Rehabilitation Hospital, Changsha; interviews with patients, caregivers and therapists."),
          ("Solution", "Modular training stairs with light guidance and a haptic handrail, rented through the hospital and connected to an app."),
          ("Value", "Continuity of care: therapists follow progress remotely, caregivers know how to help, patients train safely.")],
    body=
    sec(1, "Context", "Recovery doesn't end at the hospital door. Support often does.",
        p("Most post-stroke rehabilitation happens at home, and climbing stairs is one of the hardest daily activities to regain. At home, patients lose professional feedback and the fear of falling makes them avoid practice.")
        + stats([("80%", "continue rehabilitation at home after discharge"), ("85%", "of stroke survivors experience gait disorders"), ("6+ mo", "of rehabilitation typically needed"), ("60%", "have difficulty climbing stairs")])
        + figs(2, [(img("{A}hospital", "Rehabilitation hospital", "cover-img"), "panel ar-4-3", "Field study, San Zhi Rehabilitation Hospital, Feb 2024."),
                   (img("{A}stakeholders", "Stakeholder map", "fit-card"), "panel pad ar-4-3", "Stakeholder map around the patient.")]))
    + sec(2, "Insight", "The hospital-to-home transition is where continuity breaks.",
          p("Interviews with patients, families and therapists pointed to the same moment: discharge. In hospital there is equipment and feedback; at home, there is uncertainty.")
          + quote("Professional feedback boosts confidence. Fear of falling limits independent practice.", "Key insight from interviews")
          + cards([("Patient", "Wants independence", "But is afraid of falling and unsure if they're doing it right."),
                   ("Caregiver", "Wants to help", "But doesn't know how much support is the right amount."),
                   ("Therapist", "Wants continuity", "But has no visibility on what happens after discharge.")]))
    + sec(3, "Requirements", "Six requirements for safe training at home.",
          lst([("Safe training", "Physical stability and fall prevention come first."),
               ("Real-time guidance", "Clear cues on where and when to step."),
               ("Progress tracking", "Visible improvement to keep motivation up."),
               ("Remote clinical support", "Therapists can follow and adjust the plan."),
               ("Caregiver participation", "Families get a clear, helpful role."),
               ("Home adaptability", "Fits real homes, from small flats to houses.")]))
    + sec(4, "Solution", "A product, an app and a service — designed together.",
          p("Modular steps with <strong>LED gait nodes</strong> show where to place each foot; a <strong>haptic handrail</strong> gives support and feedback. The kit is rented through the hospital at discharge, and the app connects patient, caregiver and therapist.")
          + fig(img("{A}stairs", "StepWise stairs"), "Modular training stairs with guidance lights and handrail.", panel="panel")
          + figs(2, [(img("{A}handrail", "Haptic handrail", "cover-img"), "panel ar-16", "Textured handrail with haptic feedback."),
                     (img("{A}box", "Storage box", "cover-img"), "panel ar-16", "Steps fold into a compact box for small homes.")]))
    + sec(5, "App", "One app, three roles.",
          p("Patients see today's session and real-time weight distribution; caregivers get a hub with simple instructions; therapists use a dashboard to review sessions and adjust plans remotely.")
          + fig('<div class="screens">' + img("{A}s-home") + img("{A}s-session") + img("{A}s-active") + img("{A}s-done") + img("{A}s-progress") + '</div>', "Home · session · active training · completion · progress.", panel="panel")
          + fig(img("{A}dashboard", "Therapist dashboard"), "Therapist dashboard for remote follow-up.", panel="panel"))
    + sec(6, "Service", "Designing the whole journey, not just the touchpoints.",
          p("A storyboard and service blueprint described every step from discharge to recovery — who does what, which touchpoint is involved and what happens behind the scenes.")
          + fig(img("{A}storyboard", "Service storyboard"), "Storyboard: from hospital discharge to independent training at home.", panel="panel")
          + p("The <strong>service blueprint</strong> follows the patient through four phases (hospital, transition, home rehabilitation, follow-up) and lays out, for each step, the physical evidence, what the patient does, what caregivers and hospital staff do on stage, and the backstage actions and support systems that make it work.")
          + fig('<a href="{A}blueprint.webp" target="_blank" rel="noopener">' + img("{A}blueprint", "Service blueprint") + '</a>', "Service blueprint: hospital phase → transition plan → home rehabilitation → follow-up and optimisation. Open for full size.", panel="panel")
          + p("The <strong>business model canvas</strong> makes the service viable: the kit is rented rather than sold, hospitals and community rehabilitation centres are the main channels, and revenue comes from equipment rental, hospital partnerships, healthcare funding and insurance reimbursement, and subscription-based programmes.")
          + fig('<a href="{A}bmc.webp" target="_blank" rel="noopener">' + img("{A}bmc", "Business model canvas") + '</a>', "Business model canvas: partners, activities, resources, value proposition, relationships, channels, segments, costs and revenue. Open for full size.", panel="panel")
          + figs(3, [(img("{A}illu-1", "", "cover-img"), "panel ar-1", ""), (img("{A}illu-2", "", "cover-img"), "panel ar-1", ""), (img("{A}illu-4", "", "cover-img"), "panel ar-1", "")]))
    + sec(7, "Reflection", "Service thinking for product design.",
          p("StepWise showed me that the most important design work often sits between touchpoints — in handovers, roles and trust. It's how I now approach any product with multiple actors, whether a patient and a therapist or a customer and a support team.")),
)

# =====================================================================  HUO
CASES["huo"] = dict(
    hero="huo/cover",
    lede='Interactive candles that <em>keep conversation alive</em> around a shared table.',
    meta=[("Role", "Research, concept, interaction design, prototyping"), ("Timeline", "Sep – Dec 2025"),
          ("Team", "5 designers"), ("Context", "Embodied Interaction Design Studio, PoliMi"),
          ("Tech", "Arduino, LED rings, sensors"), ("Methods", "Field observation, estrangement &amp; role-play workshops, prototype tests A/B/C")],
    tldr=[("Problem", "At shared meals, one phone on the table can trigger a chain reaction of disengagement."),
          ("Insight", "Conversation behaves like fire: it needs attention from everyone, and listening is part of keeping it alive."),
          ("Solution", "Small personal candles that respond to the group's conversation with subtle, collective light."),
          ("Learning", "Three prototype rounds moved us from alarms and blowing to calm breathing light and natural gestures.")],
    body=
    sec(1, "Research", "Watching dinners, then making them strange.",
        p("We observed shared meals and ran workshops using <strong>estrangement, role-play and non-verbal exercises</strong> to make familiar table behaviours visible.")
        + cards([("Insight 01", "Chain reaction", "When one person disengages, others follow quickly."),
                 ("Insight 02", "Table geometry", "Long tables split into small groups — so we needed multiple small devices, not one centrepiece."),
                 ("Insight 03", "Phones as signals", "A phone on the table signals conditional presence, even when unused.")]))
    + sec(2, "Concept", "Conversation as fire.",
          p("Fire needs tending; it brings people together and reacts to them. Each person gets a candle. Light reflects the <strong>group's</strong> balance of conversation, while a private layer gives subtle personal feedback.")
          + fig(img("{A}candle-wide", "Huo candle glowing"), "", panel="panel dark")
          + figs(3, [(img("{A}candle", "", "cover-img"), "panel ar-3-4", "State 1 — warm white"), (img("{A}candle-hand", "", "cover-img"), "panel ar-3-4", "Protect the flame"), (img("{A}hand-glow", "", "cover-img"), "panel ar-3-4", "Listening gesture")]))
    + sec(3, "Iteration", "What didn't work — and what we changed.",
          p("Testing prototypes A, B and C with real groups challenged our assumptions. Blowing to interact felt forced; early versions were too focused on visualising data; alarm-like feedback made people anxious.")
          + ba(["Alarm-like blinking when someone talked too much", "Individual feedback that singled people out", "Blowing as the main interaction", "Listening ignored as “not participating”"],
               ["Slow breathing animation, softer and calmer", "Collective, multi-candle responses", "Natural gestures: a hand near the candle", "Listening counts as participation — “It feels like a toast.”"])
          + lst([("The candle became a social object", "People passed it, toasted with it, talked about it."),
                 ("Listening is participation", "We changed the logic so attentive listeners keep the flame alive.")]))
    + sec(4, "Prototype", "From foam to working light.",
          p("We prototyped the form, the electronics and the light behaviour in parallel: diffusers, LED rings, proximity sensing and a shared base that keeps four candles in sync.")
          + figs(3, [(img("{A}assembly", "", "cover-img"), "panel ar-3-4", "Assembly"), (img("{A}white", "", "cover-img"), "panel ar-3-4", "Diffuser tests"), (img("{A}base", "", "cover-img"), "panel ar-3-4", "Four candles on the base")])
          + fig(img("{A}two"), "Light states from warm white to orange-red, with personal feedback.", panel="panel dark"))
    + sec(5, "Reflection", "Designing behaviour, not just objects.",
          p("Huo taught me to design feedback that <strong>nudges without judging</strong>. The best version was the quietest one — a lesson I'd bring to notifications and alerts in any digital product.")),
)

# =====================================================================  CUBI
CASES["cubi"] = dict(
    hero="cubi/ar-table",
    lede='Magnetic blocks, AR and playful worlds that <em>keep children\'s creations alive.</em>',
    meta=[("Role", "Research, concept, gameplay &amp; AR design, prototyping"), ("Timeline", "Sep 2025 – Jan 2026"),
          ("Team", "5 designers"), ("Context", "Virtual and Physical Prototyping, Prof. M. Bordegoni, PoliMi"),
          ("Tech", "Rhino, Unity, Vuforia, Polycam → glTF"), ("Methods", "Desk research, user interviews, prototype test with a 7-year-old")],
    tldr=[("Problem", "Children spend hours building, then have to take creations apart. Photos keep the look but lose the play."),
          ("Insight", "Neither parents nor children want digital to replace physical play — it should extend it."),
          ("Solution", "Build with magnetic blocks, scan the model, then play with it in AR or in small metaverse worlds with quizzes."),
          ("Learning", "Kids loved playing with their own creations; scanning was slow and needed adults — automation matters.")],
    body=
    sec(1, "Context", "What happens to a creation after it's taken apart?",
        p("Children build something they're proud of, but there's no space to keep it — so it gets dismantled and forgotten. Parents want to preserve those memories but can't keep every model.",
          "<strong>How might we preserve children's creativity while extending its educational value?</strong>")
        + figs(2, [(img("{A}blocks", "Magnetic blocks with image cards", "cover-img"), "panel ar-4-3", "Seven modular magnetic pieces plus image cards."),
                   (img("{A}ar-hands", "AR on a phone", "cover-img"), "panel ar-4-3", "A scanned animal comes back to life in AR.")]))
    + sec(2, "System", "Build. Scan. Play.",
          flow(["Build with blocks", "Scan with the app", "3D model in collection", "AR mode", "Metaverse worlds"])
          + p("Scanned models are exported as glTF and imported into Unity, so every child's own animal becomes the character. AR mode is triggered by image cards; metaverse mode offers themed worlds — Forest, Glacier, Desert, Island — with quizzes and collectible knowledge cards.")
          + figs(2, [(img("{A}ui-home"), "panel", "Home: AR World, Metaverse, My Models."), (img("{A}ui-worlds"), "panel", "Choose your world.")])
          + figs(2, [(img("{A}ui-quiz"), "panel", "Quizzes inside the worlds."), (img("{A}ui-collection"), "panel", "Collection of unlocked animals.")]))
    + sec(3, "Worlds", "Low-poly worlds designed for curiosity.",
          figs(2, [(img("{A}w-forest", "", "cover-img"), "panel ar-16", "Hidden Forest"), (img("{A}w-glacier", "", "cover-img"), "panel ar-16", "Glacier"),
                   (img("{A}w-island", "", "cover-img"), "panel ar-16", "Island"), (img("{A}w-desert", "", "cover-img"), "panel ar-16", "Desert")]))
    + sec(4, "Build", "Making the physical-to-digital pipeline work.",
          p("The hardest part was the workflow: scanning, converting, importing and adding interactive behaviour had to feel effortless for a child. We designed the blocks in Rhino, built AR and metaverse experiences in Unity, and used Vuforia for image recognition.")
          + fig(img("{A}unity", "Unity development"), "Prototyping AR in Unity with image targets.", panel="panel"))
    + sec(5, "Testing", "What a 7-year-old taught us.",
          lst([("Play beats scanning", "Making their own animal jump, dance and move was the highlight — far more than the scan itself."),
               ("Scanning is a barrier", "It took too long and needed an adult. Automation is crucial when designing for children."),
               ("Technology should disappear", "The best moments were when the child forgot about the phone and focused on the story.")]))
    + sec(6, "Reflection", "Technology with a clear purpose.",
          p("Cubì changed how I think about AR: not adding content on top of reality, but extending something people already love. Every digital interaction had to earn its place — preserving creativity, encouraging exploration, extending learning.")),
)

# =====================================================================  MICO
CASES["mico"] = dict(
    hero="mico/hero",
    lede='A recipe app and a mushroom-shaped kitchen companion. <em>Cook from your phone without touching it.</em>',
    meta=[("Role", "Research, concept, UI design, product design, coding"), ("Timeline", "Sep – Dec 2025"),
          ("Team", "3 designers"), ("Context", "IoT Design, MSc Digital &amp; Interaction Design, PoliMi"),
          ("Platforms", "iOS app · Arduino device"), ("Tools", "Figma, ProtoPie, Arduino, VS Code, Rhino, KeyShot")],
    tldr=[("Problem", "Beginners cook from recipes on their phone, but wet, oily hands make touchscreens hard to use, so every step breaks the flow."),
          ("Question", "How might we help kitchen novices follow mobile recipes in a more natural, comfortable way while cooking?"),
          ("Solution", "A recipe app paired with MICO, a small device that moves steps with a hand wave, runs timers with one press and watches air quality."),
          ("My part", "Research and concept, the app's flows and hi-fi UI, the device's screen states and part of the Arduino code.")],
    body=
    sec(1, "Context", "The phone is the cookbook, and hands are never clean.",
        p("More and more novice cooks learn from their phone. It is quick and visual, and it shows each step. But while cooking, hands are covered in water, oil or flour. <strong>Scrolling, unlocking or starting a timer means stopping, wiping and touching the screen</strong>, and the flow breaks every time.",
          "Our primary users are <strong>cooking beginners</strong>. We looked at how they actually follow guidance in a real kitchen, not at how recipe apps assume they do.")
        + figs(2, [(img("{A}hand", "MICO held in a hand", "cover-img"), "panel ar-4-3", "MICO: palm-sized, sits next to the stove."),
                   (img("{A}u-7", "Cooking pasta", "cover-img"), "panel ar-4-3", "Real conditions: busy hands, hot pans, little attention to spare.")]))
    + sec(2, "Concept", "Plan on the phone, cook with gestures.",
          p("We split the job between two surfaces. <strong>The app</strong> handles everything that needs reading and choosing: cuisine, recipe, portions and ingredients. <strong>MICO</strong> takes over once cooking starts. It turns the current step into something you can control from a distance, without touching anything.")
          + flow(["Choose a cuisine", "Pick a recipe", "Start cooking", "Wave to change step", "Press to time", "Air check", "Share &amp; stats"])
          + figs(2, [('<div style="padding:7% 30% 0">' + img("{A}hello", "MICO app welcome screen") + '</div>', "panel ar-4-3", "Entry point: choose a cuisine, then a recipe."),
                     (img("{A}kitchen", "MICO on a kitchen counter", "cover-img"), "panel ar-4-3", "Once the pan is on, MICO takes over: no touching the phone.")]))
    + sec(3, "App UI", "An interface designed to be read from half a metre away.",
          p("The app covers the whole journey: choose a cuisine, browse and select a dish, check ratings and portions, save recipes, follow the steps with a built-in timer, get air-quality warnings, share the finished dish, and review a monthly summary. Four tabs (<strong>Home, Search, Saved and Profile</strong>) keep navigation predictable.",
            "Because the phone stands on the counter during cooking, the cooking screens carry <strong>one step at a time</strong>: a large photo, short instructions and a step tracker that shows what is done, what is current and what comes next.")
          + fig(img("{A}screens", "MICO app screens"), "Key screens: ingredients, step-by-step cooking, browsing, completion and monthly stats.")
          + figs(3, [(img("{A}d-ingr", "Ingredients and start cooking", "cover-img"), "panel ar-3-4", "Recipe detail: portions, effort, calories and cost at a glance, with one clear call to action."),
                     (img("{A}d-step", "Cooking step screen", "cover-img"), "panel ar-3-4", "Cooking mode: one step per screen and a progress tracker that marks completed steps."),
                     (img("{A}d-done", "Recipe completed screen", "cover-img"), "panel ar-3-4", "Completion: a small celebration, then share or finish.")])
          + cards([("01", "One decision per screen", "While cooking, the only question is “what's next?”. Everything else waits until the dish is done."),
                   ("02", "Readable at a distance", "Large type, high-contrast headings and big photos work from the counter, not only in the hand."),
                   ("03", "Status before detail", "Time, difficulty and rating show on every card, so choosing a recipe takes seconds."),
                   ("04", "Close the loop", "Sharing and a monthly activity and air-quality summary turn single meals into a habit.")]))
    + sec(4, "Screen ↔ device", "Every app state has a matching state on MICO.",
          p("MICO's 1.3-inch OLED screen, LED ring and speaker are a second, tiny interface. We designed its states like UI components: <strong>each one has a trigger, a screen, an LED pattern and a sound</strong>, and the app reflects the same state. You can keep cooking without looking at the phone at all.")
          + states([(1, "Change step", "HC-SR04 ultrasonic sensor", "Hand at 9 cm → next step. Hand at 4 cm → previous step."),
                    (2, "Start / stop timer", "Push button", "Press to start the timer for the current step. It also carries over to the next one."),
                    (3, "Air alarm", "MQ-2 gas sensor", "Bad-air value above 450 triggers a warning on the screen, the LEDs and the app."),
                    (4, "Stop air alarm", "MQ-2 gas sensor", "Press to silence. MICO rechecks for 60 s, then returns to the step or raises the alarm again.")]))
    + sec(5, "Design system", "Warm, friendly and consistent across two very different screens.",
          p("We wanted the brand to feel like a small kitchen companion, not a gadget. A rounded wordmark and a mushroom mascot set the tone. A warm terracotta, a deep cocoa brown and a cream background work on the phone and translate well to the monochrome OLED. One icon set (pot, cloche, pan, utensils, timer, alerts) is shared by the app and the device screen.")
          + figs(2, [('<div style="padding:16% 12%">' + img("{A}logo", "MICO wordmark") + '</div>', "panel ar-4-3", "Wordmark, set in Dongle."),
                     (img("{A}mascot", "MICO mascot", "cover-img"), "panel ar-4-3", "Mascot and app icon character.")])
          + icons([2, 3, 4, 5, 6, 7, 8, 9, 10, 13])
          + swatches([("#D4705B", "#fff"), ("#492C30", "#fff"), ("#FFFCF8", "#492C30")]))
    + sec(6, "In use", "A full recipe, from choosing to sharing.",
          p("We tested the complete flow in a real kitchen. Planning happens on the phone. Once the pan is on, every interaction moves to MICO, until the meal is ready and the app takes over again for sharing and statistics.")
          + steps([("{A}u-1", "Choose the desired cuisine."), ("{A}u-2", "Pick a recipe from the ones available."),
                   ("{A}u-3", "Move to the next step with a gesture."), ("{A}u-4", "Press the button to time a step."),
                   ("{A}u-5", "Air warning: press to stop it and open the window."), ("{A}u-6", "MICO rechecks the air, then cooking continues."),
                   ("{A}u-7", "Finish the recipe, share and enjoy."), ("{A}u-8", "Check monthly statistics on the profile page.")]))
    + sec(7, "Build", "From sketches to a working prototype.",
          p("We explored the character through quick sketches, then iterated the shell in 3D prints until the screen, sensors and button sat where hands naturally go. Inside: an Arduino UNO R4 WiFi, an SH1106 OLED, an HC-SR04 distance sensor, an MQ-2 gas sensor, an RGB LED strip, a DFPlayer with speaker and a push button. The app prototype was built in ProtoPie and talks to the device.")
          + fig(img("{A}sketches", "Character sketches", "mult"), "Character and screen-face sketches.", panel="panel pad")
          + figs(3, [(img("{A}p-print", "First 3D-printed shell", "cover-img"), "panel ar-3-4", "v1: first printed shell to test proportions."),
                     (img("{A}p-white", "White prototype", "cover-img"), "panel ar-3-4", "Finishing: sanding and painting the shell."),
                     (img("{A}p-wiring", "Electronics inside", "cover-img"), "panel ar-3-4", "Wiring the sensors, LEDs and speaker.")])
          + fig(img("{A}exploded", "Exploded view"), "Exploded view: shell, electronics and the OLED face.", panel="panel dark")
          + chips(["Arduino UNO R4 WiFi", "SH1106 OLED 128×64", "HC-SR04", "MQ-2", "RGB LED ×10", "DFPlayer + speaker", "Push button", "ProtoPie"]))
    + sec(8, "Reflection", "Designing an interface you mostly don't touch.",
          p("MICO taught me to design <strong>states, not screens</strong>. The same moment (“step 4, timer running”, “bad air”) had to be clear on a phone, on a 128×64 display, in light and in sound. Keeping those states consistent was the real design system.",
            "Next, I'd test gesture distances with more people and kitchens, and add a voice fallback for steps that need both hands for longer.")),
)

# =====================================================================  ENTANGLEMENT
def episodes(items):
    return '<div class="eps rv">' + "".join(
        f'<div><span>{n}</span><i>{k}</i><h4>{t}</h4><em>{m}</em><b class="dots">{"".join(f"<s style=background:{c}></s>" for c in cs)}</b></div>'
        for n, k, t, m, cs in items) + "</div>"


G, B, P = "#3ce3a6", "#5b8cff", "#f1a3f0"
CASES["entanglement"] = dict(
    hero="entanglement/laptop",
    lede='A podcast and an interactive website for exploring digital art. <em>Listen, read and navigate one connected map.</em>',
    meta=[("Role", "Concept, podcast format, website UI &amp; interaction"), ("Timeline", "Sep – Dec 2025"),
          ("Team", "Group work"), ("Context", "Digital Art, MSc Digital &amp; Interaction Design, PoliMi"),
          ("Platforms", "Responsive web (p5.js) · Spotify · Apple Podcasts"), ("Tools", "Figma, Illustrator, VS Code, p5.js")],
    tldr=[("Brief", "Create a podcast and a brand that help people explore digital art in a more creative, immersive way."),
          ("Concept", "Entanglement: in physics, linked particles keep affecting each other at any distance. We used it to connect human, non-human and quantum art."),
          ("Solution", "Nine episodes in three thematic sections, and a web player where episodes, artworks and transcript move together on a 3D map of the series."),
          ("Focus here", "The website: information architecture, panel system, audio-synced content and the interaction model.")],
    body=
    sec(1, "Concept", "One series, three territories, everything connected.",
        p("We wanted a podcast that does more than talk about art. Each episode moves between two territories, and the brand visualises these links: <strong>pixel lettering, glowing dots and figures rendered in three signal colours</strong>, one per section.",
          "The audience: digital natives, design and art students, curators and creative coders interested in post-internet art and the philosophy of technology.")
        + '<div class="secs rv">'
        + "".join(f'<div style="--c:{c}"><img src="{{A}}{f}.webp" alt="" loading="lazy"><h4>{t}</h4><p>{d}</p></div>' for f, t, d, c in [
            ("f-identities", "Encoded identities", "Digital media redefine the way we see and narrate human cultures.", G),
            ("f-nonhuman", "Non-human art", "Non-anthropocentric artworks that investigate natural systems and their intersection with technology.", B),
            ("f-quantum", "Quantum art", "Practices that embody indeterminacy, algorithms and computation, blurring human and non-human realities.", P)])
        + "</div>")
    + sec(2, "Structure", "Nine episodes, each a bridge between two sections.",
          p("Six core episodes of 20–25 minutes walk from human to quantum, each pairing two sections. Three longer specials (30–40 minutes) are interviews with Olia Lialina, Domenico Quaranta and Paula Gaetano Adi. A single host narrates, with interviews woven in where an artist's voice adds insight.")
          + episodes([("01", "Human — Human", "Mirrors &amp; masks", "20–25 min", [G, G]),
                      ("02", "Human — Non-human", "The empathy engine", "20–25 min", [G, B]),
                      ("03", "Non-human — Non-human", "Nature as source code", "20–25 min", [B, B]),
                      ("04", "Non-human — Quantum", "Matter thinking", "20–25 min", [B, P]),
                      ("05", "Quantum — Quantum", "Ghosts in the algorithm", "20–25 min", [P, P]),
                      ("06", "Quantum — Human", "The observer effect", "20–25 min", [P, G]),
                      ("07", "Special · interview", "Archeology of the user", "with Olia Lialina", [P, G]),
                      ("08", "Special · interview", "Curating the invisible", "with Domenico Quaranta", [G, G]),
                      ("09", "Special · interview", "The collaborative earth", "with Paula Gaetano Adi", [G, B])]))
    + sec(3, "Website", "A listening interface, not a list of links.",
          p("Podcast sites usually stop at a play button. Ours turns each episode into a space to explore: <strong>the series is a 3D cloud of dots you can drag and rotate</strong>. Artworks discussed in the episode light up as the audio reaches them.",
            "The layout is a small window system: episodes on the left, the artwork in focus, the live transcript on the right and a persistent player at the bottom. Every panel can be collapsed, so the map can take over.")
          + fig('<div class="browser"><i><b></b><b></b><b></b><span>at-tom.github.io/ENTANGLEMENT-webplayer</span></i>'
                '<video class="mv" src="{A}site-demo.mp4" poster="{A}site-demo-poster.webp" muted loop playsinline preload="none"></video></div>',
                'The live web player: hover a dot for the artwork’s details, drag to rotate the map, hover an episode to light up its two sections, then press play and the artwork window follows the narration. <a href="https://at-tom.github.io/ENTANGLEMENT-webplayer/" target="_blank" rel="noopener">Try it live</a>.', panel="panel grey pad")
          + fig(img("{A}mock-desk", "Web player on a laptop and a phone", "cover-img"), "One player for desktop and mobile.", panel="panel ar-3-2")
          + fig(img("{A}site", "Entanglement website"), "The full layout: episodes, map, artwork, transcript and audio in one view.", panel="panel grey")
          + figs(3, [(img("{A}ui-episodes", "Episode list"), "panel grey pad ar-3-4", "Episode list: number, sections and title, with colour-coded dots."),
                     (img("{A}ui-artwork", "Artwork window"), "panel grey pad ar-3-4", "Artwork window: updates when the narration mentions a new work."),
                     (img("{A}ui-transcript", "Transcript panel"), "panel grey pad ar-3-4", "Transcript: read along, or skim before listening.")])
          + fig(img("{A}ui-player", "Audio player"), "Player: episode tag, play/pause, time and a scrubber marked with chapter points.", panel="panel grey slim"))
    + sec(4, "Interaction", "Audio is the timeline, everything else follows.",
          cards([("01", "Timestamp-driven content", "Each artwork and section change is tied to a timestamp, so the map, the artwork window and the transcript stay in sync with what you hear."),
                 ("02", "Direct manipulation", "Drag to rotate the dot cloud, scroll to zoom, hover a dot for details. Exploring feels physical, not like browsing a menu."),
                 ("03", "Collapsible panels", "Panels minimise to their title bar, so people choose between reading, looking and just listening."),
                 ("04", "Works on mobile", "On small screens, panels re-stack and touch gestures replace hover, so the same map can be explored on a phone.")])
          + figs(2, [(img("{A}ui-mesh", "Dot cloud"), "panel grey pad ar-4-3", "The map: dots glow as the narration moves through the series."),
                     (img("{A}mock-mobile", "Mobile web player", "cover-img"), "panel ar-4-3", "On mobile the panels stack: artwork, episode list and the event poster, with the player always at the bottom.")]))
    + sec(5, "Identity &amp; launch", "From a web player to a live event.",
          p("The pixel-dot lettering and the three signal colours carry the brand beyond the screen. To launch the series we planned a <strong>live-coding performance at Spazio Maiocchi in Milan</strong> (18.12.25), with the episode figures projected at room scale.")
          + fig(img("{A}ev-launch", "Live-coding launch event", "cover-img"), "Launch event concept: the identity projected at room scale.", panel="panel ar-3-2")
          + figs(2, [(img("{A}posters-wall", "Event posters on a wall", "cover-img"), "panel ar-4-3", "Posters for the launch, one colour pairing per episode."),
                     (img("{A}poster-pillar", "Event poster on a pillar", "cover-img"), "panel ar-4-3", "In context, in the venue.")])
          + fig(img("{A}tote", "Entanglement tote bag", "cover-img"), "Merchandise for the launch event.", panel="panel ar-3-2"))
    + sec(6, "Reflection", "What a podcast taught me about interface design.",
          p("Designing around audio meant the interface had to <strong>support attention instead of competing for it</strong>. The best decisions were about restraint: one accent colour per section, panels that disappear when not needed, and a single timeline that drives everything.",
            "Next, I'd test how people move between listening and reading, and simplify the first-time experience: right now the map is beautiful but needs a short onboarding.")),
)

# =====================================================================  ANESCAPE
CASES["anescape"] = dict(
    hero="anescape/hero",
    lede='A fitness band, a game and two apps that teach children <em>to move more and to care about endangered animals.</em>',
    meta=[("Role", "Solo project: research, concept, product &amp; UI design, testing"), ("Timeline", "Sep 2024 – Jan 2025"),
          ("Users", "Children 6–10 and their parents"), ("Context", "Final synthesis lab, BSc Industrial Product Design, PoliMi"),
          ("Platforms", "Wearable · parent app · learning app"), ("Theme", "Play4SustainableFuture · UN SDG 15.7")],
    tldr=[("Brief", "Design an educational game that raises children's awareness of the 2030 Agenda goals for sustainable development."),
          ("Insight", "Children learn best by doing. Asking them to “be” the animal builds empathy faster than any lesson about poaching."),
          ("Solution", "A band with a detachable body: a movement game guided by vibration rhythms, a learning centre about each animal and a health app for parents."),
          ("Tested", "A playtest with 2nd–4th graders at a primary school in Milan shaped the removable body and the animal profiles.")],
    body=
    sec(1, "Context", "Play first, then the lesson.",
        p("The brief asked for a game around the UN Sustainable Development Goals. I focused on <strong>Goal 15.7: ending the poaching and trafficking of protected species</strong>. It is a hard topic for children, so the approach was to combine play with learning and build empathy, not fear.",
          "At the same time, many children of 6–10 move less than they should. A wearable could turn both problems into one daily habit: <strong>move like an animal to save it</strong>.")
        + figs(2, [(img("{A}research", "Research board"), "panel pad ar-4-3", "Empathy mapping with children and animals."),
                   (img("{A}watch-app", "Band and app", "cover-img"), "panel ar-4-3", "The band and its companion app.")]))
    + sec(2, "System", "Four touchpoints, one story.",
          cards([("01", "Fitness tracker", "Tracks daily steps, heart rate and activity, with a simple face children can read at a glance."),
                 ("02", "Game mode", "“Escape the poacher”: a movement-based game where each animal needs a different way of moving."),
                 ("03", "Healthy app", "Syncs data to the parents' phone for real-time health monitoring and weekly advice."),
                 ("04", "Learning centre", "Animal facts, photos, videos and stories about anti-poaching, built around each animal's profile.")])
          + fig(img("{A}process"), "Design process: research, problem statements, goals, iteration and final concept.", panel="panel pad"))
    + sec(3, "Game mode", "The band becomes the animal, the rhythm tells you how to move.",
          p("When game mode starts, the child “becomes” an animal such as a kangaroo or a sea turtle, and has to escape the poacher. <strong>Each animal needs a specific movement</strong> (jumping, tiptoeing, sprinting), and the band guides it with vibration patterns: quick pulses for a red panda, slow heavy beats for an elephant.",
            "Following the rhythm makes the game fun, and builds coordination and body awareness along the way. Children can play alone or compete with friends.")
          + fig(img("{A}rhythm", "Vibration rhythm"), "Vibration as the interface: the rhythm sets the movement.", panel="panel pad")
          + fig(img("{A}modes", "Game cards"), "Storytelling, animal roles and multiplayer mode.", panel="panel pad"))
    + sec(4, "App UI", "Two apps, two audiences.",
          p("<strong>For parents</strong>, the app is a calm health assistant. It shows real-time steps, heart rate, sleep and activity, lets them set goals for exercise, bedtime and play time, and sends a weekly report with simple advice such as “try more jumping activities this week”. The interface uses soft cards, one metric each, so it can be read in seconds.",
            "<strong>For children</strong>, the learning centre is a playful space to discover wild animals. Each animal has its own profile with photos, sounds and facts about its life and the threats it faces, plus fairy tales, videos and an immersive view of the animal's world.")
          + figs(3, [(img("{A}app-hand", "Parent app"), "panel pad ar-3-4", "Parent app: health indicators at a glance."),
                     (img("{A}goals", "Goal settings"), "panel pad ar-3-4", "Goal settings: exercise, bed time, play time."),
                     (img("{A}steps", "Steps chart"), "panel pad ar-3-4", "Steps by day, week and month.")])
          + fig('<div style="padding:0 16%">' + img("{A}widgets", "Health widgets") + '</div>', "One metric per card: heart rate, report, bed time, exercise and stress.", panel="panel pad")
          + figs(2, [(img("{A}learn-devices", "Learning centre on phone and tablet"), "panel pad ar-4-3", "Learning centre on phone and tablet."),
                     (img("{A}learn-cards", "Learning centre content"), "panel pad ar-4-3", "Meet the animal, videos, fairy tales and an immersive view.")]))
    + sec(5, "Product", "A band with a body that comes off.",
          p("The tracker has a <strong>removable body</strong>: detached from the strap, it hooks onto other parts of the body depending on the animal being played. Inside: screen, PCB with sensors, battery, vibration motor, motion sensor, NFC and charging.")
          + fig(img("{A}tracker", "Fitness tracker exploded view"), "Exploded view and hook system.", panel="panel pad"))
    + sec(6, "Testing", "Children changed the product.",
          p("I ran a playtest with children from 2nd, 3rd and 4th grade at a primary school in Milan, observing their reactions and collecting feedback. Three findings became new tasks:")
          + cards([("01", "Removable", "Children wanted to move the “animal” to other parts of the body, which led to the detachable body."),
                   ("02", "Add more photos", "They often asked to see more photos of the animals, so the learning centre puts images first."),
                   ("03", "Take care", "Many were moved and treated the “animals” like their own pets. Care became part of the game.")])
          + fig(img("{A}playtest", "Playtest materials and sessions"), "Playtest materials and sessions.", panel="panel pad"))
    + sec(7, "Reflection", "Designing for two users at once.",
          p("AnEscape had two very different users: <strong>a child who wants to play and a parent who wants reassurance</strong>. Splitting the experience into a playful band and a calm parent app let each one stay simple. Testing with real children was the turning point: their behaviour, not my assumptions, defined the final product.")),
)


# =====================================================================  TWINKLY (internship)
def phones(names, n=None, cap_alt="", cls=""):
    n = n or len(names)
    return f'<div class="screens n{n}">' + "".join(img("{A}" + x, cap_alt, cls) for x in names) + "</div>"


POP = [("#0B0B0F", "#F7F3EA"), ("#FF3EA5", "#0B0B0F"), ("#C6F432", "#0B0B0F"), ("#9B5CF6", "#0B0B0F"), ("#F7F3EA", "#0B0B0F")]

CASES["twinkly"] = dict(
    hero="twinkly/hero",
    lede='Five months of product design for Twinkly, the Milan smart-lights brand: <em>a new app for desktop and mobile, the flows every new user passes through, and an identity for a new product line.</em>',
    meta=[("Role", "UI/UX Design Intern · NOI Creative"), ("Client", "Twinkly S.r.l., Milan"),
          ("Timeline", "Jul 2026 – present"), ("Team", "NOI Creative design team, with Twinkly's marketing, product and tech leads"),
          ("Platforms", "Desktop · iOS · Android · Web · Packaging"), ("Methods", "Competitive analysis, IA, user flows, UI, components, brand identity")],
    tldr=[("Context", "Twinkly makes app-controlled LED lights. Its app had grown feature by feature, and each new need, from sign-up to marketing, was solved in isolation."),
          ("Work", "Twinkly Prime (a concept for a new desktop and mobile app), email verification, marketing consent, the user profile, a 10th-anniversary concept and the Twinkly Pop brand."),
          ("Approach", "Map the whole journey first, then design each screen as one step in it: fewer dead ends, clearer choices, one visual language."),
          ("My part", "Research, flows, wireframes and hi-fi UI across all workstreams, inside Twinkly's own design system, plus the full Twinkly Pop brand book. The new app is now live on the App Store and Google Play.")],
    body=
    sec(1, "Context", "One brand, many small journeys that did not yet connect.",
        p("Twinkly's lights are mapped by the phone camera, so every effect follows the real shape of a tree, a wall or a room. The product is magical; the software around it had grown in layers. New users met a long sign-up, a consent screen written like a contract, and a profile page that said nothing about them.",
          "At NOI Creative I worked on Twinkly as our main client, in weekly cycles with their marketing and product teams and regular alignment calls with the CTO and developers. The work came in parallel streams, so I treated them as <strong>one journey</strong>: discover, sign up, verify, agree, set up, create, share.")
        + cards([("01", "Twinkly Prime", "A concept for a new desktop and mobile app: home, devices, scenes, a community feed and an AI studio."),
                 ("02", "Onboarding flows", "Account creation, email verification for new and returning users, and the marketing-consent step, in the current app's design system."),
                 ("03", "Profile", "A profile that reflects what people create with their lights, not just their account details."),
                 ("04", "Brand", "Twinkly Pop: identity, packaging, app skin and website for a new entry-level line.")])
        + fig(img("{A}tree-room", "Twinkly Prime on a tablet next to a lit Christmas tree", "cover-img"), "Twinkly Prime in context (concept): the app sits next to the lights it controls.", panel="panel ar-16"))
    + sec(2, "Twinkly Prime", "A home for people who own more than one light.",
          p("<strong>Prime is a concept for a new direction, not the shipped app.</strong> It explores a new visual language for Twinkly, so it looks different from the onboarding and profile screens below, which were designed inside the current app's design system. What actually shipped is shown in <em>Launched</em>. Twinkly's newest live feature, AI Studio, has since moved the same way, with a violet gradient instead of the app's usual coral: a sign that the more expressive direction Prime proposed is where the product is heading.",
            "Power users run many devices across rooms, and the mobile app made them jump between lists. Prime is a <strong>desktop-first</strong> app built around five places, always one click away in a quiet left rail:")
          + flow(["Home", "Devices", "Scenes", "Feed", "AI Studio"])
          + p("The interface stays dark and neutral so the only strong colour on screen comes from the effects themselves. Gradients in the background are tinted by the scene that is playing, so the app <strong>feels lit by your own lights</strong>.")
          + fig(img("{A}prime-wall", "Twinkly Prime mobile screens: devices, effects and mood scenes", "cover-img"), "Prime on mobile: devices grouped by room, full-screen effect previews (Wave, Sparkle, Sunset) and mood scenes over the mapped tree.", panel="panel ar-16")
          + fig(img("{A}d-home", "Prime home dashboard"), "Home: next event, the last setup shared, recent activity, storage and gallery in one glance.")
          + figs(2, [(img("{A}d-devices", "Devices overview"), "panel", "Devices: every light as a card, with power, layout and what is playing now."),
                     (img("{A}d-device", "Single device with scheduler"), "panel", "One device: power and brightness on top, a playlist scheduler and per-object controls below.")])
          + figs(2, [(img("{A}d-gallery", "Gallery of effects"), "panel", "Gallery: every effect you own, plus how often your best ones were shared."),
                     (img("{A}d-setup", "My setups and create a post"), "panel", "My setups: turn a photo of your lights into a post without leaving the app.")]))
    + sec(3, "Scenes", "From five steps on a list to one clear flow.",
          p("A scene is a mood across several devices: “Gaming” on the wall and the desk strip, “Sunset” on the tree. Before, users had to set each device separately. I designed a single flow that works the same on mobile and desktop: <strong>pick devices, choose an effect, name it</strong>.")
          + fig(phones(["s1", "s2", "s3", "s4"]), "Mobile: mood scenes → select devices (filtered by type) → choose effect → name and save.", panel="panel dark")
          + fig(img("{A}d-scene", "Create a scene on desktop"), "Desktop: the same three decisions in one panel, with the scene preview always visible.")
          + fig(img("{A}scenes-room", "Scenes changing a room", "cover-img"), "The same room under two scenes, controlled from the desktop app.", panel="panel ar-16"))
    + sec(4, "Feed &amp; AI Studio", "Making the lights social, and effects easier to create.",
          p("Twinkly owners already share photos of their setups on social media. The <strong>Feed</strong> brings that inside the app, and every post links to the effects and products used, so inspiration turns into one tap to try it at home.",
            "<strong>AI Studio</strong> answers the most common block: “I don't know how to make an effect.” Users describe a mood in words or with a reference image, get a first effect, and keep iterating in the same conversation. Every result is saved to a history so nothing gets lost.")
          + figs(2, [(img("{A}d-feed", "Feed on desktop"), "panel", "Feed: trending, following and my feed."),
                     (img("{A}community", "Community posts", "cover-img"), "panel ar-16", "Community cards: likes, share, and the effect behind the photo.")])
          + figs(3, [(img("{A}m-feed", "Feed on mobile"), "panel dark pad ar-3-4", "Feed on mobile."),
                     (img("{A}m-aichat", "AI Studio conversation"), "panel dark pad ar-3-4", "AI Studio: “a cozy ambience with warm colours”."),
                     (img("{A}profile", "Profile"), "panel dark pad ar-3-4", "Profile with creator badges (see 07).")])
          + figs(2, [(img("{A}d-ai", "AI Studio start"), "panel", "AI Studio: start from text, a voice note or an image."),
                     (img("{A}d-aichat", "AI Studio iteration"), "panel", "Iterate in conversation, then save to My Effects.")])
          + fig(img("{A}tablet-editor", "Prime device page on a tablet", "cover-img"), "Prime on a tablet: one device, its mapped tree, power, scheduler and objects.", panel="panel ar-16"))
    + sec(5, "Verification", "The method matters less than what happens after.",
          p("Twinkly needed email verification for both first-time and returning users, plus the email template itself. I compared how other products verify an address and found that every variant reduces to two mechanisms: <strong>a one-time code or a link</strong>. Both are mature, so the experience is decided by everything around them.")
          + cards([("01", "Code, auto-filled", "A 6-digit code with paste and auto-fill, so the user never retypes it."),
                   ("02", "Recover, don't block", "Clear “Resend” and “Change email” when the message doesn't arrive."),
                   ("03", "No extra tap", "On success, move on automatically with a short confirmation, no “Continue”."),
                   ("04", "Keep momentum", "Land on completing the profile, not back on the login screen.")])
          + figs(2, [(img("{A}web-account", "Create account on the web"), "panel", "Web: create account inside the existing shop layout."),
                     (img("{A}verify", "Mobile verification flow"), "panel pad", "Mobile: new and returning users, code entry, success and the email template.")]))
    + sec(6, "Marketing consent", "From a legal step to a reason to say yes.",
          p("Right after sign-up, the app asked users to accept emails and notifications. The original screen was one envelope icon and a paragraph. I rewrote it around <strong>what the user gets</strong> and turned it into a short, swipeable carousel of three concrete benefits, each with its own illustration.")
          + ba(["Generic copy: “stay one step ahead”", "One icon, no example of what you receive", "Feels like a terms-and-conditions step"],
               ["Three concrete benefits, one per card", "Pictures show the actual content: new effects, offers, new products", "Same honest choice: “Yes, agree” or “Maybe later”"])
          + fig(phones(["mc-old", "mc-live-1", "mc-live-2", "mc-live-3"], cap_alt="Twinkly marketing consent, before and live"), "Before → live in the app today: discover the upcoming magic · exclusive deals &amp; special offers · earlier access to new products.", panel="panel dark")
          + p("The live version keeps the structure: three swipeable cards, one benefit each, and the same two choices. The line illustrations I started from became full-colour product visuals."))
    + sec(7, "Profile", "A profile that shows what you make, and gives a reason to come back.",
          p("The old profile listed account fields. Before drawing anything I benchmarked the existing Twinkly app against smart-home apps (Philips Hue, LG ThinQ and others) and asked a simple question: <strong>why should Twinkly change its profile at all?</strong> The answers became the brief: better retention, more effect downloads, more members, a second set of lights, more sharing and referrals.",
            "So the profile had to reflect <strong>the relationship between a person and their lights</strong>, not their email address. I organised it around five pillars:")
          + cards([("01", "Identity", "Avatar, name and creator level, with account and security one tap below."),
                   ("02", "Progress", "Activity progress, achievements and a monthly review of what you lit up."),
                   ("03", "Membership", "Current plan, warranty, purchase history and the referral programme."),
                   ("04", "Support", "Help centre, contact, report a bug, request a feature, join the testing programme."),
                   ("05", "Settings", "App preferences, notifications, privacy and about, kept last and quiet.")])
          + p("<strong>Progress you can feel.</strong> Achievements are counted in things owners care about: effects created, effects downloaded, hours of light, devices connected. Each milestone unlocks something real, such as a new gradient pack or a premium effect preview, and creators move up from <em>Beginner</em> to <em>Explorer</em>, <em>Artist</em> and <em>Master</em>.")
          + flow(["Create more → unlock effects", "Share more → creator perks", "Use long-term → yearly review", "Explore → new inspiration"])
          + quote("This month you explored 10 new effects, created 3 playlists and lit up your home with Twinkly for 72 hours.", "Monthly reflection, written for the profile")
          + p("<strong>Completing the profile is a game, not a form.</strong> New users see how many steps are left and what they win. Each step is short (about you, what you use Twinkly for, what you want to hear about), says why it is asked, and ends with a reward effect that can be tried on the lights immediately.")
          + fig(phones(["pf-profile", "pf-left", "pf-about", "pf-reward"]), "My profile with “4 steps left” · what is left and what is done · about you, with the reason it is asked · “You did!”, the reward effect ready to try.", panel="panel dark")
          + fig(phones(["pf-newver", "pf-prefs", "pf-join"]), "“A new Twinkly is coming” invitation for existing users · preferences that shape recommendations and consent · join Twinkly.", panel="panel dark")
          + p("<strong>Live today.</strong> The shipped account page opens with identity and a level badge, then general settings, subscription and support. Settings is its own quiet page, grouped into device control, privacy and account, with marketing consent always within reach.")
          + fig(phones(["pf-live-account", "pf-live-settings"], cap_alt="Twinkly account and settings, captured from the live app"), "My Account and Settings, captured from the live app.", panel="panel dark")
          + p("All of these screens were built with Twinkly's existing design system (8px grid, colour, type, controls, FX Wizard elements), extending components only where a new pattern was needed."))
    + sec(8, "Twinkly Pop", "A louder sub-brand for an entry-level line.",
          p("Twinkly Pop is the entry line: smart, colourful lights at a pop price, with the Twinkly app inside. The audience is younger and buys in the aisle or on Amazon, so the identity had to <strong>stand out on a shelf and stay unmistakably Twinkly</strong>. I built the full brand book: logo system, colour, type, graphic elements, tone of voice, packaging, retail, app, website, social and seasonal campaigns.")
          + fig(img("{A}pop-logo", "Twinkly Pop logo"), "Master logo: the Twinkly script on top, a painted POP always in pink, lime and violet.", panel="panel")
          + p("<strong>Black stage, neon lights.</strong> Pop Black is the stage, three neons are the lights, cream is for reading. Every text pairing passes WCAG AA, from lime on black (15.3:1) to violet on black (4.9:1).")
          + swatches(POP)
          + chips(["Bowlby One · display", "Permanent Marker · stickers", "Space Grotesk · text", "Light up your world.", "Big fun. Small price.", "Make it pop."])
          + fig(img("{A}pop-box", "Twinkly Pop box"), "Packaging concept: a box that glows on the shelf, with the essentials readable from two metres.", panel="panel")
          + p("<strong>App: free to start, Premium to keep the magic.</strong> Pop owners use the same Twinkly app with a Pop skin on the first screens. The freemium flow is designed to be honest: everything unlocked for seven days, Premium features clearly marked at home, and on the last day a real choice where <strong>free stays one tap away</strong>.")
          + fig(phones(["pop-app-1", "pop-app-2", "pop-app-3", "pop-app-4"], cls="mock"), "First launch over Bluetooth, no account needed · trial offer · home with Premium features marked · end of trial.", panel="panel dark")
          + fig(img("{A}pop-web", "Twinkly Pop website hero"), "Website hero: one promise, one price, three reasons to believe.", panel="panel"))
    + sec(9, "Launched", "What shipped, and what changed on the way.",
          p("The new Twinkly app is now live on the App Store and Google Play. The screens below are <strong>the shipped product</strong>, taken from Twinkly's App Store listing, not my mock-ups. Several ideas from the work above made it through, reshaped by engineering time, the release plan and the realities of a mobile-first launch.")
          + fig(phones(["live-01", "live-02", "live-03"], cap_alt="Twinkly app as shipped"), "Mapping, the effects gallery and the community ranking, as shipped.", panel="panel dark")
          + fig(phones(["live-08", "live-07", "live-09"], cap_alt="Twinkly app as shipped"), "AI Studio, FX Wizard and device controls, as shipped.", panel="panel dark")
          + p("I also installed the live app and walked through it myself (December 2026). The first run is a welcome screen, a four-step tour (control, mapping, create, music), log-in, then pairing: choose the controller, search the network, done. Day-to-day use sits in five tabs: <strong>Controls, Gallery, Discover, Layout and Devices</strong>. Discover leads with seasonal stories (an Advent house, a “Twinkly, Twinkly, Little Star” tree), then the Top 10 ranking and effect bundles such as Frozen and Christmas.",
              "The live app speaks the same visual language as my onboarding, consent and profile screens: a dotted night-sky background, one coral primary action, a dark secondary button and white line illustrations. Those screens were designed to drop into this system without a seam.")
          + fig(phones(["app-welcome", "app-intro", "app-login", "app-done"], cap_alt="Twinkly app first run, captured from the live app"), "First run, captured from the live app: welcome · product tour · log in · “We're done!” after pairing.", panel="panel dark")
          + fig(phones(["app-choose", "app-gallery", "app-layout", "app-controls"], cap_alt="Twinkly app main screens, captured from the live app"), "Choose your controller · Gallery · Layout, with “Map Now” to improve accuracy · Controls with power, brightness and timer.", panel="panel dark")
          + figs(2, [(img("{A}app-discover", "Discover tab in the live Twinkly app"), "panel dark pad ar-3-4", "Discover, live: seasonal stories, the Top 10 ranking and effect bundles."),
                     (img("{A}app-ai", "Meet AI Studio, live Twinkly app"), "panel dark pad ar-3-4", "“Meet AI Studio”, live: share a mood or a photo. The newest feature already moves to a violet gradient.")])
          + ba(["AI Studio as an open conversation, with a history of every result", "Feed: a social stream of photos of people's setups", "Profile with creator levels, achievements and rewards", "Desktop-first Prime with a left rail"],
               ["AI Studio starts from a mood: “What's the mood today?” with chips (Chill, Romantic, Energetic, Christmas), a picture or a prompt", "Community became a ranking: Top 10 effects, weekly, monthly and Hall of Fame, downloadable in one tap", "Sharing moved to the effect itself: send by link or publish to the community", "Mobile-first release, with five tabs: Controls, Gallery, Discover, Layout, Devices"],
               lb="My design", la="Shipped")
          + p("The biggest lesson is in the right-hand column. The shipped app keeps the <strong>intent</strong> of each idea (start from a feeling, learn from other owners, share what you make) but chooses the cheapest form that delivers it. A ranking needs no moderation; mood chips need no blank page. That is a trade-off I would now propose myself, earlier.")
          + figs(3, [(img("{A}live-04", "Share effects"), "panel dark pad ar-3-4", "Share by link or to the community."),
                     (img("{A}live-05", "Paint light with a flick"), "panel dark pad ar-3-4", "Flick the phone to cast light."),
                     (img("{A}live-06", "All lights as one"), "panel dark pad ar-3-4", "All lights playing as one display.")])
          + p('<small style="color:var(--sub)">Shipped screenshots: Twinkly app, App Store listing, 2026. © Twinkly S.r.l.</small>'))
    + sec(10, "Reflection", "Designing inside a real product.",
          p("Working for a live brand meant designing with constraints I never had at university: legal copy, existing components, developer effort, marketing calendars. The most useful habit I built was <strong>tracing every screen back to the journey around it</strong>. The consent screen, the verification step and the profile are small on their own; together they decide how a new owner feels in their first ten minutes.",
            "Seeing the app ship taught me the second habit: <strong>design the intent, then offer the cheapest version of it</strong>, so the idea survives the roadmap.")),
)


# ---------------- NOI Creative website ----------------
def vid(name, url="noicreative.com", cls=""):
    return (f'<div class="browser {cls}"><i><b></b><b></b><b></b><span>{url}</span></i>'
            f'<video class="mv" src="{{A}}{name}.mp4" poster="{{A}}{name}-poster.webp" muted loop playsinline preload="none"></video></div>')


def shot(name, url, alt):
    return f'<div class="browser"><i><b></b><b></b><b></b><span>{url}</span></i><div class="scrollshot"><img src="{{A}}{name}.webp" alt="{alt}" loading="lazy" decoding="async"></div></div>'


def bimg(name, url, alt):
    return f'<div class="browser"><i><b></b><b></b><b></b><span>{url}</span></i><img src="{{A}}{name}.webp" alt="{alt}" loading="lazy" decoding="async"></div>'


def mosaic(n=23):
    order = list(range(n)) + [0]
    return '<div class="mosaic">' + "".join(
        f'<div class="tile"><img src="{{A}}tiles/t{k:02d}a.webp" alt="" loading="lazy"><img src="{{A}}tiles/t{k:02d}b.webp" alt="" loading="lazy"></div>'
        for k in order) + '</div>'


CASES["noi"] = dict(
    hero="noi/hero",
    lede='A new website for NOI Creative, the Milan and Shanghai industrial-design studio I intern at: <em>two directions, one chosen and now live at noicreative.com, built around motion that comes from the brand’s own pixel mark.</em>',
    meta=[("Role", "Web designer · UI/UX Design Intern"), ("Client", "NOI Creative (in-house)"),
          ("Timeline", "Autumn 2026 · live"), ("Team", "Founders, design team and web developer"),
          ("Platform", "Responsive web · Webflow + GSAP"), ("Methods", "Benchmarking, IA, art direction, UI, motion specs, prototyping")],
    tldr=[("Context", "NOI's old site undersold ten years of award-winning product work and gave no sense of the studio behind it."),
          ("Work", "Two full homepage directions, the shipped site (home, work, services, about, flow, case pages) and a new journal now in design."),
          ("Approach", "Let the products carry the page; use one blue and the pixel “N” of the logo as the only graphic devices, and make them move."),
          ("Outcome", "Direction A was chosen and is live. The journal’s pixel-mosaic concept was approved as the next phase.")],
    body=
    sec(1, "Context", "A studio that designs objects needed a site that moves like one.",
        p("NOI Creative is an international design agency founded by former Samsung, Whirlpool and LAYER designers, with studios in Milan and Shanghai. Its products win iF and Red Dot awards, but the old website was a static grid of images: it showed <strong>what</strong> NOI made, never <strong>how</strong> they think.",
          "I was asked to redesign the site end to end. The brief from the founders was short: feel international, put the products first, and make the studio’s process visible. I set myself one more rule: <strong>every animation has to come from the brand</strong>, not from a template.")
        + cards([("01", "Home", "A statement, the work, the three services, the clients and their words, in one scroll."),
                 ("02", "Work", "An index of 30+ cases that you browse by scrolling, plus a template for each case page."),
                 ("03", "Studio", "About, services and the FLOW collection: who NOI are and how they work."),
                 ("04", "Journal", "A new space for process, materials and people, in design as the next phase.")])
        + fig(vid("intro"), "The shipped intro: the pixel “N” assembles, a blue wipe, then the headline sets itself line by line.", panel="panel stage"))
    + sec(2, "Two directions", "Same content, two very different voices.",
          p("I benchmarked a dozen agency and product sites, from editorial black layouts to research-led consultancies, and pulled two directions to test with the founders. Both use the same sitemap and assets; they differ in <strong>tone, type and motion</strong>.")
          + figs(2, [(shot("pA-home", "Direction A · We build bridges", "Direction A homepage"), "panel stage", "<b>A — “We build bridges to global success.”</b> Black, large grotesk type, product renders floating at different depths, one electric blue."),
                     (shot("pB-home", "Direction B · Research-led", "Direction B homepage"), "panel stage", "<b>B — “Great research needs impactful communication.”</b> Quieter: a file-to-product hero metaphor and an asymmetric project grid on white.")])
          + p("We chose <strong>A</strong>. It matched how NOI sells itself to international brands: confident, product-first, with motion that could feel premium without hiding the work. B’s idea of showing the journey from data to object moved into the services page.")
          + fig(shot("pA-blog", "Direction A · Blog", "Direction A blog page"), "Direction A carried through to inner pages: blog and articles with the same type scale and blue accents.", panel="panel stage"))
    + sec(3, "Motion system", "Four moves, used everywhere.",
          p("Instead of animating each section differently, I defined a small motion vocabulary and specified it for development: timing, easing and what triggers each move.")
          + lst([("Pixel build", "The logo is made of squares, so loaders, page transitions and hovers assemble and dissolve in the same grid."),
                 ("Type that sets itself", "Headlines enter word by word and spread to their final layout, so the statement is read, not just seen."),
                 ("Depth on scroll", "Product images drift at different speeds over large type, giving a sense of objects in space."),
                 ("One blue", "#0a5cff is the only colour accent: links, numbers, active states and the transition wipe.")])
          + figs(2, [(bimg("live-hero2", "noicreative.com", "Homepage headline spread"), "panel stage", "The headline after its spread: words drift apart as you start to scroll."),
                     (bimg("live-services", "noicreative.com/services", "Services hero"), "panel stage", "Same rule on every page: a two-colour statement, then the content.")]))
    + sec(4, "Shipped: home", "The homepage as one continuous story.",
          p("Each block answers one question a client has, in order: <strong>what do you make</strong> (work), <strong>what can you do for me</strong> (services), <strong>who trusts you</strong> (clients and quotes).")
          + fig(vid("works"), "Our work: cases drift past the title at different speeds; hovering a product opens its case.", panel="panel stage")
          + figs(2, [(vid("services"), "panel stage", "Services: a three-step accordion that opens as you scroll, each with its own short definition."),
                     (vid("whyus"), "panel stage", "Clients as a moving logo strip, then “Why us?”: testimonial cards that fan out like a deck.")]))
    + sec(5, "Shipped: studio pages", "Showing the people and the process, not just the portfolio.",
          p("The old site never showed a face. On About, sketches, prototypes and portraits slide over the titles so the page <strong>feels like a studio wall</strong>. Services turns NOI’s three offers into 3D blue pixel objects, one for each audience. FLOW, NOI’s own product collection, slows everything down into a gallery.")
          + figs(2, [(vid("about", "noicreative.com/about"), "panel stage", "About: process photos layer over the headline as you scroll."),
                     (vid("team", "noicreative.com/about"), "panel stage", "The team: portraits pass in parallax, then open roles as a numbered list.")])
          + figs(2, [(vid("svc3d", "noicreative.com/services"), "panel stage", "Services: the pixel N rebuilt in glass for enterprises, start-ups and marketing."),
                     (vid("flow", "noicreative.com/flow"), "panel stage", "FLOW collection: one object at a time, in black and white, with a filmstrip index.")]))
    + sec(6, "Shipped: work", "Thirty cases, browsable in one scroll.",
          p("The work index stays fixed in the centre while cases scroll past in two columns, so you always know which category you are in. Each case page follows the same template: <strong>hero, story, details, impact, quote, next project</strong>.")
          + figs(2, [(vid("cases", "noicreative.com/case-studies"), "panel stage", "Work index: categories stay pinned, cases flow past with year and title."),
                     (vid("case", "noicreative.com/case-studies/aurora"), "panel stage", "Case template (Aurora): pixel transition in, title spread over the product, then the story.")]))
    + sec(7, "Next: the journal", "Designing a blog that feels like the studio.",
          p("NOI wanted to share process, materials and people. I explored eight concepts, from a bookshelf of categories to a photo collage, and kept refining towards the one that best fit the brand: <strong>a pixel mosaic</strong>, where categories are blue tiles among studio photos.")
          + figs(4, [(img("{A}bl-shelf", "Bookshelf concept", "cover-img top"), "panel ar-16", "Bookshelf"),
                     (img("{A}bl-collage", "Collage concept", "cover-img top"), "panel ar-16", "Collage"),
                     (img("{A}bl-editorial", "Editorial concept", "cover-img top"), "panel ar-16", "Editorial"),
                     (img("{A}bl-pixelcover", "Pixel cover concept", "cover-img top"), "panel ar-16", "Pixel cover")])
          + figs(4, [(img("{A}bl-behind", "Behind the pixels", "cover-img top"), "panel ar-16", "Behind the pixels"),
                     (img("{A}bl-ideas", "Ideas in pixels", "cover-img top"), "panel ar-16", "Ideas in pixels"),
                     (img("{A}bl-notes", "NOI notes", "cover-img top"), "panel ar-16", "NOI / Notes"),
                     (img("{A}bl-mind", "What's on our mind", "cover-img top"), "panel ar-16", "What’s on our mind")])
          + p("The chosen mosaic is interactive: hover a tile and it, and its neighbours, flip to a blue category state in a short ripple. Try it below; it runs on the tiles exported from my Figma components.")
          + fig(mosaic(), "Live demo of the mosaic hover, built from the Figma tile components (default and hover states).", panel="panel stage")
          + fig(f'<div class="browser"><i><b></b><b></b><b></b><span>Journal · article hover</span></i><video class="mv" src="{{A}}pixel-hover.mp4" poster="{{A}}pixel-poster.webp" muted loop playsinline preload="none"></video></div>',
                "Article hover: the cover is covered by blue pixels in 1.5 s and cleared in 1.5 s, the same grid as the logo. 12 keyframes from Figma.", panel="panel stage")
          + figs(2, [(bimg("b8", "Journal · concept", "Journal index with mosaic"), "panel stage", "Journal index: search and categories on the left, the mosaic as the entry point."),
                     (bimg("bl-final", "Journal · concept", "Journal list"), "panel stage", "Below the mosaic: a featured story and two secondary ones, with category filters.")]))
    + sec(8, "Reflection", "What designing for motion taught me.",
          p("Designing a site whose main material is motion meant I could not hand over static frames. I learned to <strong>spec motion like a component</strong>: trigger, duration, easing and what it reveals, with keyframes in Figma so the developer could match them.",
            "It also taught me restraint. Every idea had to pass one test: does this help a client understand NOI faster? The pixel and the blue passed; many prettier effects did not. For Revolut, that is the habit I would bring: <strong>motion that explains, in a system that scales</strong>.",
            'The site is live at <a href="https://www.noicreative.com" target="_blank" rel="noopener">noicreative.com</a>. Shown with NOI Creative’s permission; product images belong to NOI and its clients.')),
)
