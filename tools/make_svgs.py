#!/usr/bin/env python3
"""Generate the animated README SVGs for the AlgoProfessor Examination Reform Policy.

Indian flag palette only: saffron #FF9933, white #FFFFFF, India green #138808, navy #000080.
Run from the repository root:  python3 tools/make_svgs.py
"""
import base64, math, os
from xml.sax.saxutils import escape as X

S, W, G, N = "#FF9933", "#FFFFFF", "#138808", "#000080"
DN = "#00004D"  # deeper shade of the flag navy, used only for gradients
FONT = "'Times New Roman', Times, 'Liberation Serif', 'TeX Gyre Termes', serif"
OUT = "assets/svg"
os.makedirs(OUT, exist_ok=True)
LOGO = base64.b64encode(open("assets/algoprofessor-logo.png", "rb").read()).decode()

DATA = [
    ("A", "Skill Mastery Labs", S, N, [
        ("Weekly problem sets, auto-graded", 8, "Harvard CS50"),
        ("Competency checkpoints, re-attempt", 7, "Olin College"),
        ("Live coding &amp; debugging practical", 5, "Industry interview"),
        ("Code-explain viva", 5, "Oxford / Cambridge")]),
    ("B", "Kaggle &amp; Open Competitions", W, N, [
        ("Valid submissions in 2+ competitions", 5, "Kaggle / Zindi / AIcrowd"),
        ("Leaderboard percentile band", 5, "Private leaderboard"),
        ("Public notebook / write-up", 5, "Open-science review")]),
    ("C", "Industry Skill Evaluation", N, W, [
        ("Employer-rated live industry problem", 6, "U. Waterloo co-op"),
        ("Reflective log &amp; self-assessment", 4, "Waterloo FRTF")]),
    ("D", "Hackathon &amp; Product Development", G, W, [
        ("Proposal &amp; milestone report", 5, "Stanford CS229/230"),
        ("Problem framing &amp; user validation", 5, "Olin; MIT 2.009"),
        ("Working prototype / MVP demo", 15, "MIT 2.009"),
        ("Tests, CI, deployment, README", 8, "CS50 + DevOps"),
        ("Responsible-AI review", 5, "Model cards; NIST AI RMF"),
        ("Launch pitch to industry jury", 5, "MIT 2.009 launch"),
        ("Individual oral defence", 7, "Aalborg PBL exam")]),
]

STYLE = """<style>
 .in{animation:in .8s ease-out backwards}
 @keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
 .pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.4) backwards}
 @keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:scale(1)}}
 .grow{transform-box:fill-box;transform-origin:left center;animation:grow 1.6s cubic-bezier(.3,.7,.3,1) backwards}
 @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
 .pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.2s ease-in-out infinite}
 @keyframes pulse{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.07)}}
 .march{stroke-dasharray:8 7;animation:march 1.1s linear infinite}
 @keyframes march{to{stroke-dashoffset:-15}}
 .draw{stroke-dasharray:3000;stroke-dashoffset:3000;animation:draw 3s ease-out forwards}
 @keyframes draw{to{stroke-dashoffset:0}}
 text{font-family:%s}
</style>""" % FONT

def svg(w, h, body, label, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{N}"/>'
            f'<stop offset="1" stop-color="{DN}"/></linearGradient><clipPath id="card"><rect width="{w}" height="{h}" rx="16"/></clipPath>{defs}</defs>{STYLE}<g clip-path="url(#card)">{body}</g></svg>')

def tricolour(w, y, h=8, x=0):
    t = w / 3
    return (f'<rect x="{x}" y="{y}" width="{t}" height="{h}" fill="{S}"/>'
            f'<rect x="{x+t}" y="{y}" width="{t}" height="{h}" fill="{W}"/>'
            f'<rect x="{x+2*t}" y="{y}" width="{t}" height="{h}" fill="{G}"/>')

def save(name, s):
    open(os.path.join(OUT, name), "w").write(s)
    print("wrote", name, len(s), "bytes")

# ---------------------------------------------------------------- 1. banner
def banner():
    w, h = 1000, 240
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    # waving tricolour ribbons in the background
    for i, c in enumerate((S, W, G)):
        y = 150 + i * 18
        b += (f'<path d="M0 {y} Q250 {y-26} 500 {y} T1000 {y}" stroke="{c}" stroke-width="10" fill="none" opacity=".22">'
              f'<animate attributeName="d" dur="{5+i}s" repeatCount="indefinite" values="'
              f'M0 {y} Q250 {y-26} 500 {y} T1000 {y};M0 {y} Q250 {y+26} 500 {y} T1000 {y};M0 {y} Q250 {y-26} 500 {y} T1000 {y}"/></path>')
    # pulsing rings
    for r, d in ((70, 0), (46, 1.2)):
        b += (f'<circle cx="955" cy="40" r="{r}" fill="none" stroke="{S}" stroke-width="2" opacity=".3">'
              f'<animate attributeName="r" values="{r-12};{r+12};{r-12}" dur="5s" begin="{d}s" repeatCount="indefinite"/></circle>')
    # logo card
    b += (f'<g class="pop"><rect x="28" y="38" width="214" height="136" rx="12" fill="{W}" stroke="{S}" stroke-width="3"/>'
          f'<image x="42" y="46" width="186" height="118" xlink:href="data:image/png;base64,{LOGO}"/></g>')
    # title with typing reveal
    b += (f'<text x="270" y="64" font-size="17" font-weight="bold" fill="{S}" letter-spacing="3" class="in">ALGOPROFESSOR AI R&amp;D SOLUTIONS · HYDERABAD</text>'
          f'<g clip-path="url(#tc)"><text x="268" y="118" font-size="42" font-weight="bold" fill="{W}">Examination Reform Policy '
          f'<tspan fill="{S}">2</tspan><tspan fill="{W}">0</tspan><tspan fill="{G}">26</tspan></text></g>'
          f'<rect x="268" y="128" width="0" height="4" fill="{S}"><animate attributeName="width" values="0;600;600" keyTimes="0;.4;1" dur="7s" repeatCount="indefinite"/></rect>'
          f'<text x="270" y="162" font-size="20" font-style="italic" fill="{W}" class="in" style="animation-delay:.6s">Skill-first assessment · Hackathon end-exam · Kaggle · Industry evaluation</text>'
          f'<text x="270" y="190" font-size="18" fill="{S}" class="in" style="animation-delay:1s">100 marks, all earned through demonstrated skill</text>')
    b += tricolour(w, h - 10, 10)
    defs = (f'<clipPath id="tc"><rect x="268" y="70" height="62" width="0">'
            f'<animate attributeName="width" values="0;700;700" keyTimes="0;.4;1" dur="7s" repeatCount="indefinite"/></rect></clipPath>')
    save("banner.svg", svg(w, h, b, "AlgoProfessor Examination Reform Policy 2026", defs))

# ---------------------------------------------------------------- 2. author card
def author():
    w, h = 1000, 140
    b = (f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="14" fill="{W}"/>'
         f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="14" fill="none" stroke="{N}" stroke-width="3" stroke-dasharray="2300" stroke-dashoffset="2300">'
         f'<animate attributeName="stroke-dashoffset" values="2300;0;0" keyTimes="0;.4;1" dur="8s" repeatCount="indefinite"/></rect>'
         f'<g transform="translate(76,70)"><circle r="44" fill="{N}"/>'
         f'<circle r="44" fill="none" stroke="{S}" stroke-width="3"><animate attributeName="r" values="44;60" dur="2.4s" repeatCount="indefinite"/>'
         f'<animate attributeName="opacity" values=".9;0" dur="2.4s" repeatCount="indefinite"/></circle>'
         f'<text y="11" text-anchor="middle" font-size="30" font-weight="bold" fill="{S}">SS</text></g>'
         f'<text x="148" y="44" font-size="15" fill="{G}" font-weight="bold" letter-spacing="2">POLICY AUTHOR</text>'
         f'<g clip-path="url(#ty)"><text x="148" y="80" font-size="30" font-weight="bold" fill="{N}">Dr S Satyanarayana <tspan font-size="20" fill="{S}">Ph.D., PDF(AI), FARSC</tspan></text></g>'
         f'<text x="148" y="110" font-size="17" fill="{N}" class="in" style="animation-delay:1.2s">Founder, CEO &amp; Chief Agentic AI Scientist, AlgoProfessor · ceo@algoprofessor.com</text>')
    b += tricolour(300, 124, 6, 690)
    defs = (f'<clipPath id="ty"><rect x="148" y="50" height="40" width="0"><animate attributeName="width" values="0;0;620;620" keyTimes="0;.08;.45;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>')
    save("policy_author.svg", svg(w, h, b, "Policy author: Dr S Satyanarayana", defs))

# ---------------------------------------------------------------- 3. stats
def stats():
    items = [("100", "Marks from skill"), ("4", "Components"), ("16", "Graded elements"), ("24h", "Hackathon end-exam"),
             ("6+", "Top-university models"), ("8", "Operating rules"), ("0", "Written-exam marks")]
    w, cw, gap = 1000, 132, 9
    b = ""
    cols = [S, W, G]
    for i, (n, l) in enumerate(items):
        x = 6 + i * (cw + gap)
        c = cols[i % 3]
        b += (f'<g class="pop" style="animation-delay:{i*.15:.2f}s"><rect x="{x}" y="10" width="{cw}" height="108" rx="12" fill="{N}" stroke="{c}" stroke-width="3"/>'
              f'<rect x="{x}" y="10" width="{cw}" height="8" rx="4" fill="{c}"/>'
              f'<text x="{x+cw/2}" y="70" text-anchor="middle" font-size="40" font-weight="bold" fill="{S if c!=S else W}">{n}</text>'
              f'<text x="{x+cw/2}" y="100" text-anchor="middle" font-size="13.5" fill="{W}">{l}</text></g>')
    save("stats_animated.svg", svg(w, 128, b, "100 marks, 4 components, 16 graded elements, 24-hour hackathon, 6+ universities benchmarked, 8 rules, 0 written-exam marks"))

# ---------------------------------------------------------------- 4. marks donut
def donut():
    w, h = 1000, 420
    cx, cy, r, sw = 230, 215, 130, 62
    C = 2 * math.pi * r
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    b += f'<text x="40" y="50" font-size="26" font-weight="bold" fill="{W}" class="in">How the 100 marks are split</text>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{W}" stroke-opacity=".08" stroke-width="{sw}"/>'
    off = 0
    for i, (k, name, col, tc, items) in enumerate(DATA):
        tot = sum(it[1] for it in items)
        ln = C * tot / 100
        b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" '
              f'stroke-dasharray="0 {C:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})">'
              f'<animate attributeName="stroke-dasharray" from="0 {C:.1f}" to="{ln-3:.1f} {C-ln+3:.1f}" dur="1s" begin="{.3+i*.45:.2f}s" fill="freeze"/></circle>')
        if col == N:  # outline the navy slice so it reads on the navy background
            b += (f'<circle cx="{cx}" cy="{cy}" r="{r+sw/2}" fill="none" stroke="{W}" stroke-width="1.5" opacity="0" '
                  f'stroke-dasharray="{C*(r+sw/2)/r*tot/100:.1f} 9999" stroke-dashoffset="{-off*(r+sw/2)/r:.1f}" transform="rotate(-90 {cx} {cy})">'
                  f'<animate attributeName="opacity" to=".7" dur=".3s" begin="{.3+i*.45+.8:.2f}s" fill="freeze"/></circle>')
        mid = (off + ln / 2) / C * 2 * math.pi - math.pi / 2
        tx, ty = cx + r * math.cos(mid), cy + r * math.sin(mid) + 8
        b += (f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="22" font-weight="bold" fill="{tc}" opacity="0">{tot}'
              f'<animate attributeName="opacity" to="1" dur=".4s" begin="{.9+i*.45:.2f}s" fill="freeze"/></text>')
        off += ln
    b += (f'<g class="pulse"><text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="54" font-weight="bold" fill="{W}">100</text>'
          f'<text x="{cx}" y="{cy+36}" text-anchor="middle" font-size="16" fill="{S}" letter-spacing="3">MARKS</text></g>')
    # legend with growing bars
    for i, (k, name, col, tc, items) in enumerate(DATA):
        tot = sum(it[1] for it in items)
        y = 110 + i * 72
        b += (f'<g class="in" style="animation-delay:{.4+i*.45:.2f}s"><rect x="450" y="{y-20}" width="26" height="26" rx="5" fill="{col}" stroke="{W}" stroke-width="1.5"/>'
              f'<text x="490" y="{y}" font-size="21" font-weight="bold" fill="{W}">{k}. {name}</text>'
              f'<text x="960" y="{y}" text-anchor="end" font-size="24" font-weight="bold" fill="{S}">{tot}</text></g>'
              f'<rect x="490" y="{y+12}" width="470" height="10" rx="5" fill="{W}" opacity=".1"/>'
              f'<rect class="grow" style="animation-delay:{.5+i*.45:.2f}s" x="490" y="{y+12}" width="{470*tot/50:.0f}" height="10" rx="5" fill="{col}" stroke="{W}" stroke-width=".8"/>')
    b += tricolour(w, h - 8, 8)
    save("marks_split_animated.svg", svg(w, h, b, "Marks split: A Skill Mastery Labs 25, B Kaggle 15, C Industry 10, D Hackathon 50"))

# ---------------------------------------------------------------- 5. assessment scheme detail
def scheme():
    w = 1000
    rows = sum(len(d[4]) for d in DATA)
    h = 90 + rows * 34 + len(DATA) * 46 + 30
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    b += f'<text x="40" y="50" font-size="26" font-weight="bold" fill="{W}" class="in">Marks architecture: every element and its source</text>'
    y, delay = 80, 0.2
    for k, name, col, tc, items in DATA:
        tot = sum(it[1] for it in items)
        b += (f'<g class="in" style="animation-delay:{delay:.2f}s"><rect x="30" y="{y}" width="940" height="36" rx="8" fill="{col}" stroke="{W}" stroke-width="1.5"/>'
              f'<text x="46" y="{y+25}" font-size="20" font-weight="bold" fill="{tc}">{k}. {name}</text>'
              f'<text x="954" y="{y+25}" text-anchor="end" font-size="20" font-weight="bold" fill="{tc}">{tot} marks</text></g>')
        y += 46; delay += .25
        for lab, m, src in items:
            b += (f'<g class="in" style="animation-delay:{delay:.2f}s"><text x="50" y="{y+18}" font-size="17" fill="{W}">{lab}</text>'
                  f'<text x="700" y="{y+18}" font-size="15" font-style="italic" fill="{S}">{src}</text></g>'
                  f'<rect x="400" y="{y+8}" width="270" height="12" rx="6" fill="{W}" opacity=".08"/>'
                  f'<rect class="grow" style="animation-delay:{delay+.1:.2f}s" x="400" y="{y+8}" width="{270*m/15:.0f}" height="12" rx="6" fill="{G if col!=G else S}"/>'
                  f'<text x="958" y="{y+19}" text-anchor="end" font-size="18" font-weight="bold" fill="{W}" class="pop" style="animation-delay:{delay+.3:.2f}s">{m}</text>')
            y += 34; delay += .12
    b += tricolour(w, h - 8, 8)
    save("assessment_scheme_animated.svg", svg(w, h, b, "Marks architecture with every element, marks and the university practice it is adapted from"))

# ---------------------------------------------------------------- 6. semester journey
def journey():
    w, h = 1000, 340
    steps = [("Skill labs", "weekly"), ("Kaggle", "competitions"), ("Industry", "problem"), ("Proposal", "&amp; milestone"),
             ("24-hour", "hackathon"), ("Launch &amp;", "oral defence"), ("UGC", "grade")]
    xs = [80 + i * 140 for i in range(7)]
    ys = [210, 160, 210, 160, 210, 160, 210]
    path = f"M{xs[0]} {ys[0]} " + " ".join(f"C{xs[i-1]+70} {ys[i-1]} {xs[i]-70} {ys[i]} {xs[i]} {ys[i]}" for i in range(1, 7))
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    b += f'<text x="40" y="50" font-size="26" font-weight="bold" fill="{W}" class="in">How a semester runs</text>'
    b += f'<path d="{path}" fill="none" stroke="{W}" stroke-opacity=".25" stroke-width="4" class="draw"/>'
    b += f'<path d="{path}" fill="none" stroke="{S}" stroke-width="3" class="march"/>'
    cols = [S, W, G]
    for i, (a, c2) in enumerate(steps):
        col = cols[i % 3]
        hl = i == 4
        rr = 40 if hl else 32
        b += (f'<g class="pop" style="animation-delay:{.4+i*.3:.2f}s">'
              f'<circle cx="{xs[i]}" cy="{ys[i]}" r="{rr}" fill="{N}" stroke="{col}" stroke-width="{5 if hl else 3}"/>'
              f'<text x="{xs[i]}" y="{ys[i]+9}" text-anchor="middle" font-size="{26 if hl else 22}" font-weight="bold" fill="{S if col!=S else W}">{i+1}</text></g>'
              f'<text x="{xs[i]}" y="{ys[i]+(62 if ys[i]==210 else -64)}" text-anchor="middle" font-size="16" font-weight="bold" fill="{W}" class="in" style="animation-delay:{.6+i*.3:.2f}s">{a}</text>'
              f'<text x="{xs[i]}" y="{ys[i]+(82 if ys[i]==210 else -46)}" text-anchor="middle" font-size="14" fill="{S}" class="in" style="animation-delay:{.6+i*.3:.2f}s">{c2}</text>')
        if hl:
            b += (f'<circle cx="{xs[i]}" cy="{ys[i]}" r="40" fill="none" stroke="{S}" stroke-width="2">'
                  f'<animate attributeName="r" values="40;58" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle>')
    # travelling students along the path
    for d, c in ((0, S), (2.3, W), (4.6, G)):
        b += (f'<circle r="7" fill="{c}" stroke="{N}" stroke-width="2"><animateMotion dur="7s" begin="{2.5+d}s" repeatCount="indefinite" path="{path}"/></circle>')
    b += tricolour(w, h - 8, 8)
    save("semester_journey_animated.svg", svg(w, h, b, "Semester journey: skill labs, Kaggle, industry problem, proposal, 24-hour hackathon, launch and oral defence, UGC grade"))

# ---------------------------------------------------------------- 7. benchmarks hub
def benchmarks():
    w, h = 1000, 520
    cx, cy = 500, 265
    unis = [("Harvard CS50", "Problem sets · README + demo"), ("Olin College", "Competency checks · user research"),
            ("MIT 2.009", "Alpha prototype · launch pitch"), ("Stanford CS229/230", "Proposal · milestone · publishable"),
            ("U. Waterloo", "Employer competency rating"), ("Aalborg University", "Oral defence of own work"),
            ("Oxford / Cambridge", "Tutorial-style viva"), ("Responsible AI", "Model cards · NIST AI RMF")]
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    b += f'<text x="40" y="50" font-size="26" font-weight="bold" fill="{W}" class="in">Adapted from top universities</text>'
    cols = [S, W, G]
    for i, (n, d) in enumerate(unis):
        a = -math.pi / 2 + i * 2 * math.pi / len(unis)
        x, y = cx + 360 * math.cos(a), cy + 165 * math.sin(a)
        col = cols[i % 3]
        b += (f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{col}" stroke-width="2" opacity=".6" class="march"/>')
        b += (f'<g class="pop" style="animation-delay:{.5+i*.2:.2f}s"><rect x="{x-105:.0f}" y="{y-30:.0f}" width="210" height="60" rx="10" fill="{N}" stroke="{col}" stroke-width="2.5"/>'
              f'<text x="{x:.0f}" y="{y-5:.0f}" text-anchor="middle" font-size="17" font-weight="bold" fill="{W}">{n}</text>'
              f'<text x="{x:.0f}" y="{y+17:.0f}" text-anchor="middle" font-size="13" fill="{S if col!=S else W}">{d}</text></g>')
    b += (f'<g class="pulse"><circle cx="{cx}" cy="{cy}" r="74" fill="{W}" stroke="{S}" stroke-width="5"/>'
          f'<circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{G}" stroke-width="3"/>'
          f'<image x="{cx-56}" y="{cy-42}" width="112" height="72" xlink:href="data:image/png;base64,{LOGO}"/>'
          f'<text x="{cx}" y="{cy+48}" text-anchor="middle" font-size="12" font-weight="bold" fill="{N}">EXAM REFORM 2026</text></g>')
    b += f'<text x="{w/2}" y="{h-20}" text-anchor="middle" font-size="13" font-style="italic" fill="{W}" opacity=".75">Named as sources of inspiration only; no university is affiliated with or endorses this policy.</text>'
    b += tricolour(w, h - 8, 8)
    save("benchmarks_animated.svg", svg(w, h, b, "Benchmarks: Harvard CS50, Olin, MIT 2.009, Stanford, Waterloo, Aalborg, Oxford/Cambridge, Responsible AI"))

# ---------------------------------------------------------------- 8. grading & passing
def grading():
    w, h = 1000, 340
    grades = [("O", 90), ("A+", 80), ("A", 70), ("B+", 60), ("B", 55), ("C", 50), ("P", 40), ("F", 0)]
    b = f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
    b += f'<text x="40" y="50" font-size="26" font-weight="bold" fill="{W}" class="in">Passing rule &amp; UGC 10-point grading</text>'
    b += (f'<g class="pop" style="animation-delay:.3s"><rect x="40" y="76" width="430" height="70" rx="12" fill="{G}" stroke="{W}" stroke-width="2"/>'
          f'<text x="255" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="{W}">≥ 40 / 100 overall</text>'
          f'<text x="255" y="132" text-anchor="middle" font-size="15" fill="{W}">across all four components</text></g>'
          f'<text x="500" y="120" text-anchor="middle" font-size="30" font-weight="bold" fill="{S}" class="pulse">+</text>'
          f'<g class="pop" style="animation-delay:.6s"><rect x="530" y="76" width="430" height="70" rx="12" fill="{S}" stroke="{W}" stroke-width="2"/>'
          f'<text x="745" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="{N}">≥ 20 / 50 in Component D</text>'
          f'<text x="745" y="132" text-anchor="middle" font-size="15" fill="{N}">the hackathon &amp; product end-exam</text></g>')
    bw = 112
    for i, (g, lo) in enumerate(grades):
        x = 40 + i * (bw + 5)
        hh = 18 + (lo / 90) * 70 if lo else 14
        col = G if lo >= 40 else S
        b += (f'<rect x="{x}" y="{300-hh:.0f}" width="{bw}" height="{hh:.0f}" rx="6" fill="{col}" opacity=".9" '
              f'style="transform-box:fill-box;transform-origin:bottom;animation:gy .9s cubic-bezier(.3,.7,.3,1) {.9+i*.12:.2f}s backwards"/>'
              f'<text x="{x+bw/2}" y="{292-hh:.0f}" text-anchor="middle" font-size="22" font-weight="bold" fill="{W}" class="in" style="animation-delay:{1.2+i*.12:.2f}s">{g}</text>'
              f'<text x="{x+bw/2}" y="320" text-anchor="middle" font-size="14" fill="{S}">{"≥ "+str(lo) if lo else "&lt; 40"}</text>')
    b = b.replace("</text>", "</text>", 1)
    b += tricolour(w, h - 8, 8)
    s = svg(w, h, b, "Pass with at least 40 of 100 overall and 20 of 50 in Component D; UGC grades O, A+, A, B+, B, C, P, F")
    s = s.replace("</style>", " @keyframes gy{from{transform:scaleY(0)}to{transform:scaleY(1)}}\n</style>")
    save("grading_animated.svg", s)

# ---------------------------------------------------------------- 9. contact CTA
def contact():
    w, h = 1000, 150
    b = (f'<rect width="{w}" height="{h}" rx="16" fill="{W}" stroke="{N}" stroke-width="3"/>'
         + tricolour(w - 6, 3, 10, 3)
         + f'<text x="{w/2}" y="62" text-anchor="middle" font-size="26" font-weight="bold" fill="{N}" class="in">Implement this framework at your university</text>'
         f'<g class="pulse"><rect x="{w/2-190}" y="80" width="380" height="48" rx="24" fill="{S}"/>'
         f'<text x="{w/2}" y="112" text-anchor="middle" font-size="22" font-weight="bold" fill="{N}">✉ ceo@algoprofessor.com</text></g>'
         )
    save("contact_animated.svg", svg(w, h, b, "Implement this framework at your university: ceo@algoprofessor.com"))

for f in (banner, author, stats, donut, scheme, journey, benchmarks, grading, contact):
    f()

# AlgoProfessor letterhead style: 3D blocks, tricolour kept (tools/letterhead_style.py)
import sys as _sys  # noqa: E402

_sys.path.insert(0, "tools")
from letterhead_style import restyle_dir  # noqa: E402

restyle_dir(OUT, keep_colours=True)
