"""
Génère les SVG animés du profil GitHub.
Modifie les variables ci-dessous puis lance :  python generate.py
"""
import random
from xml.sax.saxutils import escape

# ====== À PERSONNALISER ======
NAME = "Aboubakar Doumbia"
SUBTITLE = "Full-Stack JavaScript Developer  ·  Abidjan"
ACCENT_1 = "#22d3ee"   # cyan
ACCENT_2 = "#a855f7"   # violet
ACCENT_3 = "#22c55e"   # vert (courbe)
# =============================

random.seed(42)
W, H = 1200, 340


def banner():
    # --- grille de points scintillants ---
    dots = []
    step = 12
    for y in range(10, H - 10, step):
        for x in range(10, W - 10, step):
            r = random.random()
            if r < 0.06:
                cls = f"tw{random.randint(1, 4)}"
                delay = round(random.uniform(0, 6), 2)
                col = random.choice([ACCENT_1, ACCENT_2, "#ffffff"])
                dots.append(f'<rect x="{x}" y="{y}" width="3" height="3" rx="0.6" fill="{col}" class="{cls}" style="animation-delay:{delay}s"/>')
            else:
                op = round(random.uniform(0.05, 0.16), 2)
                dots.append(f'<rect x="{x}" y="{y}" width="3" height="3" rx="0.6" fill="#94a3b8" opacity="{op}"/>')

    # --- courbe "data" qui monte (style graphique boursier) ---
    pts, x, y = [], 60, 270
    while x < W - 60:
        pts.append((x, y))
        x += 24
        y += random.uniform(-14, 9) - 1.2
        y = max(60, min(300, y))
    path = "M " + " L ".join(f"{px:.0f},{py:.0f}" for px, py in pts)
    area = path + f" L {pts[-1][0]:.0f},{H} L {pts[0][0]:.0f},{H} Z"
    ex, ey = pts[-1]

    # --- particules qui montent ---
    parts = []
    for i in range(28):
        px = random.randint(20, W - 20)
        dur = round(random.uniform(6, 14), 1)
        delay = round(random.uniform(0, 10), 1)
        size = round(random.uniform(1, 2.4), 1)
        col = random.choice([ACCENT_1, ACCENT_2])
        parts.append(f'<circle cx="{px}" cy="{H + 10}" r="{size}" fill="{col}" class="rise" style="animation-duration:{dur}s;animation-delay:{delay}s"/>')

    sub_w = len(SUBTITLE) * 12.2  # largeur approx. pour l'effet machine à écrire

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0b1020"/><stop offset="0.55" stop-color="#0d1117"/><stop offset="1" stop-color="#140b24"/>
  </linearGradient>
  <linearGradient id="txt" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT_1}"/><stop offset="0.5" stop-color="#ffffff"/><stop offset="1" stop-color="{ACCENT_2}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="txt2" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">
    <stop offset="0" stop-color="{ACCENT_1}"/><stop offset="1" stop-color="{ACCENT_2}"/>
  </linearGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT_3}" stop-opacity="0.28"/><stop offset="1" stop-color="{ACCENT_3}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT_1}" stop-opacity="0"/><stop offset="0.5" stop-color="{ACCENT_1}" stop-opacity="0.18"/><stop offset="1" stop-color="{ACCENT_1}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="vig" cx="0.5" cy="0.5" r="0.7">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/>
  </radialGradient>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="round"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="type"><rect x="{W/2 - sub_w/2}" y="200" height="40" width="0" class="typer"/></clipPath>
</defs>
<style>
  .tw1{{animation:tw 2.4s ease-in-out infinite}} .tw2{{animation:tw 3.1s ease-in-out infinite}}
  .tw3{{animation:tw 4.2s ease-in-out infinite}} .tw4{{animation:tw 5.3s ease-in-out infinite}}
  @keyframes tw{{0%,100%{{opacity:.08}}50%{{opacity:1}}}}
  .line{{stroke-dasharray:3000;stroke-dashoffset:3000;animation:draw 5s ease-out forwards, flow 3s linear 5s infinite}}
  @keyframes draw{{to{{stroke-dashoffset:0}}}}
  @keyframes flow{{0%,100%{{opacity:1}}50%{{opacity:.75}}}}
  .areaf{{opacity:0;animation:fade 1.5s ease 4s forwards}}
  .tip{{opacity:0;animation:fade .4s ease 4.9s forwards}}
  .pulse{{transform-origin:{ex:.0f}px {ey:.0f}px;opacity:0;animation:pulse 1.8s ease-out 5s infinite}}
  @keyframes pulse{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(5);opacity:0}}}}
  .name{{opacity:0;animation:pop 1.2s cubic-bezier(.2,.9,.3,1.2) .4s forwards}}
  @keyframes pop{{0%{{opacity:0;transform:translateY(18px);letter-spacing:22px}}100%{{opacity:1;transform:translateY(0);letter-spacing:2px}}}}
  .typer{{animation:typing 2.6s steps({len(SUBTITLE)}) 1.6s forwards}}
  @keyframes typing{{to{{width:{sub_w + 10}px}}}}
  .caret{{animation:caret 2.6s steps({len(SUBTITLE)}) 1.6s forwards, blink .8s step-end infinite}}
  @keyframes caret{{to{{transform:translateX({sub_w + 4}px)}}}}
  @keyframes blink{{50%{{opacity:0}}}}
  .scan{{animation:scan 6s linear infinite}}
  @keyframes scan{{from{{transform:translateX(-300px)}}to{{transform:translateX({W + 300}px)}}}}
  .rise{{opacity:0;animation-name:rise;animation-timing-function:linear;animation-iteration-count:infinite}}
  @keyframes rise{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:.9}}100%{{transform:translateY(-{H + 40}px);opacity:0}}}}
  @keyframes fade{{to{{opacity:1}}}}
  .t{{font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif}}
  .m{{font-family:'JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace}}
</style>
<g clip-path="url(#round)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g>{"".join(dots)}</g>
  <g>{"".join(parts)}</g>
  <path d="{area}" fill="url(#area)" class="areaf"/>
  <path d="{path}" fill="none" stroke="{ACCENT_3}" stroke-width="2.5" stroke-linejoin="round" class="line" filter="url(#glow)"/>
  <circle cx="{ex:.0f}" cy="{ey:.0f}" r="5" fill="{ACCENT_3}" class="tip"/>
  <circle cx="{ex:.0f}" cy="{ey:.0f}" r="5" fill="none" stroke="{ACCENT_3}" stroke-width="2" class="pulse"/>
  <rect x="0" y="0" width="260" height="{H}" fill="url(#scan)" class="scan"/>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>

  <text x="50%" y="165" text-anchor="middle" class="t name" font-size="78" font-weight="800" fill="url(#txt)" filter="url(#glow)">{escape(NAME)}</text>
  <g clip-path="url(#type)">
    <text x="{W/2 - sub_w/2}" y="228" class="m" font-size="20" fill="url(#txt2)">{escape(SUBTITLE)}</text>
  </g>
  <rect x="{W/2 - sub_w/2}" y="210" width="10" height="24" fill="{ACCENT_1}" class="caret"/>

  <text x="28" y="34" class="m" font-size="13" fill="#64748b">~/profile $ <tspan fill="{ACCENT_3}">npm run dev</tspan></text>
  <g transform="translate({W - 90},24)"><circle r="6" fill="#ff5f57"/><circle cx="20" r="6" fill="#febc2e"/><circle cx="40" r="6" fill="#28c840"/></g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#30363d"/>
</g>
</svg>'''


def divider():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="12" viewBox="0 0 1200 12">
<defs>
  <linearGradient id="g" x1="0" x2="1" spreadMethod="reflect">
    <stop offset="0" stop-color="{ACCENT_2}"/><stop offset="0.5" stop-color="{ACCENT_1}"/><stop offset="1" stop-color="{ACCENT_2}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0" dur="4s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="b"><feGaussianBlur stdDeviation="2.5"/></filter>
</defs>
<rect y="5" width="1200" height="2" rx="1" fill="url(#g)" filter="url(#b)"/>
<rect y="5" width="1200" height="2" rx="1" fill="url(#g)"/>
<circle cy="6" r="3" fill="#fff"><animate attributeName="cx" values="0;1200" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" dur="4s" repeatCount="indefinite"/></circle>
</svg>'''


if __name__ == "__main__":
    import os
    os.makedirs("assets", exist_ok=True)
    with open("assets/banner.svg", "w", encoding="utf-8") as f:
        f.write(banner())
    with open("assets/divider.svg", "w", encoding="utf-8") as f:
        f.write(divider())
    print("OK -> assets/banner.svg, assets/divider.svg")
