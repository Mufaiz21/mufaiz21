import random, sys, os
OUT = sys.argv[1]
random.seed(21)
L = "#c6ff00"   # lime accent
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace"

def save(name, s):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)

# ───────────────────────── HERO ─────────────────────────
W, H, HZ = 1200, 460, 300  # width, height, horizon y
p = []
p.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#000"/><stop offset="0.75" stop-color="#0b1500"/><stop offset="1" stop-color="#1a2a00"/>
  </linearGradient>
  <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#f4ffb0"/><stop offset="0.5" stop-color="{L}"/><stop offset="1" stop-color="#3d6b00"/>
  </linearGradient>
  <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#050a00"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#000" stop-opacity="1"/><stop offset="0.35" stop-color="#000" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{L}" stop-opacity="0.35"/><stop offset="1" stop-color="{L}" stop-opacity="0"/>
  </radialGradient>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft"><feGaussianBlur stdDeviation="2"/></filter>
  <mask id="sunmask">
    <rect width="{W}" height="{H}" fill="#fff"/>''')
# synthwave sun stripes (gaps grow toward horizon)
for i, (y, h) in enumerate([(228, 3), (243, 5), (258, 7), (272, 9), (286, 11)]):
    p.append(f'    <rect x="0" y="{y}" width="{W}" height="{h}" fill="#000"><animate attributeName="y" values="{y};{y-6};{y}" dur="4s" repeatCount="indefinite"/></rect>')
p.append('''  </mask>
  <clipPath id="above"><rect width="1200" height="300"/></clipPath>
</defs>
<style>
  .t{font-family:''' + FONT + ''';font-weight:900;letter-spacing:6px}
  .m{font-family:''' + MONO + '''}
  .g1{animation:g1 5s infinite steps(1)}
  .g2{animation:g2 5s infinite steps(1)}
  @keyframes g1{0%,88%,100%{transform:translate(0,0);opacity:0}89%{transform:translate(-6px,2px);opacity:.8}91%{transform:translate(5px,-2px);opacity:.8}93%{transform:translate(-3px,0);opacity:.6}95%{opacity:0}}
  @keyframes g2{0%,88%,100%{transform:translate(0,0);opacity:0}89%{transform:translate(6px,-1px);opacity:.8}91%{transform:translate(-5px,3px);opacity:.8}93%{transform:translate(3px,0);opacity:.6}95%{opacity:0}}
  .blink{animation:bl 1.2s infinite}
  @keyframes bl{50%{opacity:0}}
  .scan{animation:sc 6s linear infinite}
  @keyframes sc{from{transform:translateY(-40px)}to{transform:translateY(480px)}}
</style>
<rect width="1200" height="460" fill="url(#sky)"/>''')
# stars
for _ in range(110):
    x, y = random.uniform(0, W), random.uniform(0, HZ - 20)
    r = random.choice([0.6, 0.8, 1, 1.3, 1.8])
    d = random.uniform(1.5, 5)
    b = random.uniform(0, 5)
    o = random.uniform(0.3, 1)
    c = random.choice(["#fff", "#fff", "#e8ffb0", L])
    p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" opacity="{o:.2f}"><animate attributeName="opacity" values="{o:.2f};0.1;{o:.2f}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')
# shooting stars
for b, y0 in [(1, 40), (4.5, 90)]:
    p.append(f'''<line x1="0" y1="0" x2="-90" y2="-30" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity="0">
  <animateTransform attributeName="transform" type="translate" values="{random.randint(500,1100)} {y0};{random.randint(200,500)} {y0+110}" dur="7s" begin="{b}s" repeatCount="indefinite" keyTimes="0;1"/>
  <animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.05;0.12;1" dur="7s" begin="{b}s" repeatCount="indefinite"/>
</line>''')
# halo + sun
p.append(f'<ellipse cx="600" cy="{HZ}" rx="420" ry="230" fill="url(#halo)"/>')
p.append(f'<g clip-path="url(#above)"><circle cx="600" cy="{HZ}" r="125" fill="url(#sun)" mask="url(#sunmask)" filter="url(#glow)"/></g>')
# mountains silhouettes
def ridge(seed, base, amp, col, op):
    random.seed(seed)
    pts = [(0, base)]
    x = 0
    while x < W:
        x += random.randint(40, 90)
        y = base - random.randint(0, amp)
        if 420 < x < 780: y = base - random.randint(0, amp // 4)
        pts.append((x, y))
    pts += [(W, HZ), (0, HZ)]
    return f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{col}" opacity="{op}" stroke="{L}" stroke-opacity="0.35" stroke-width="1"/>'
p.append(ridge(3, HZ, 70, "#0a1200", 1))
p.append(ridge(9, HZ, 40, "#000", 1))
random.seed(5)
# floor
p.append(f'<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#floor)"/>')
p.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="{L}" stroke-width="2" filter="url(#glow)"/>')
# vertical grid lines from vanishing point
for i in range(-14, 15):
    xb = 600 + i * 110
    p.append(f'<line x1="600" y1="{HZ}" x2="{xb}" y2="{H+400}" stroke="{L}" stroke-width="1.2" opacity="0.55"/>')
# moving horizontal lines (perspective): y = HZ + k/(t) ; animate with acceleration
N = 8
for i in range(N):
    p.append(f'<line x1="0" x2="{W}" y1="{HZ}" y2="{HZ}" stroke="{L}" stroke-width="1.4"><animate attributeName="y1" values="{HZ+1};{H+5}" dur="2.4s" begin="-{i*2.4/N:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.7 0 1 1"/><animate attributeName="y2" values="{HZ+1};{H+5}" dur="2.4s" begin="-{i*2.4/N:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.7 0 1 1"/><animate attributeName="opacity" values="0.2;1" dur="2.4s" begin="-{i*2.4/N:.2f}s" repeatCount="indefinite"/></line>')
p.append(f'<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#fade)"/>')
# title
p.append(f'''<g text-anchor="middle">
  <text x="600" y="128" class="t" font-size="92" fill="{L}" opacity=".9" filter="url(#glow)">MUFAIZ BASHIR</text>
  <text x="600" y="128" class="t g1" font-size="92" fill="#00e5ff">MUFAIZ BASHIR</text>
  <text x="600" y="128" class="t g2" font-size="92" fill="#ff2bd6">MUFAIZ BASHIR</text>
  <text x="600" y="128" class="t" font-size="92" fill="#fff">MUFAIZ BASHIR</text>
  <text x="600" y="172" class="m" font-size="19" fill="{L}" letter-spacing="7" font-weight="700">BLOCKCHAIN  ·  AI SYSTEMS  ·  FULL-STACK</text>
</g>''')
# HUD corners + labels
for x, y, sx, sy in [(24, 24, 1, 1), (1176, 24, -1, 1), (24, 436, 1, -1), (1176, 436, -1, -1)]:
    p.append(f'<path d="M{x} {y+28*sy} V{y} H{x+28*sx}" fill="none" stroke="{L}" stroke-width="2.5"/>')
p.append(f'''<g class="m" font-size="12" fill="{L}" opacity=".85">
  <text x="44" y="46">SYS://MUFAIZ21</text>
  <text x="1156" y="46" text-anchor="end">BUILD 2026.12</text>
  <text x="44" y="424"><tspan class="blink">●</tspan> STATUS: SHIPPING</text>
  <text x="1156" y="424" text-anchor="end">C · C++ · PYTHON · SOLIDITY · TS</text>
</g>
<rect class="scan" x="0" y="0" width="1200" height="40" fill="{L}" opacity="0.04"/>
</svg>''')
save("hero.svg", "\n".join(p))

# ───────────────────────── TERMINAL ─────────────────────────
lines = [
    ("$", "whoami"),
    (">", "Mufaiz Bashir: I build systems, then take them apart to see why they work."),
    ("$", "cat ./mission.txt"),
    (">", "[JurisNova] AI legal research. Every answer cites its source, or says \"I don't know\"."),
    (">", "[Web3]      Blockchain from scratch in C. Smart contracts in Solidity."),
    (">", "[Core]      DSA in C++17. Pointers and memory in raw C."),
    ("$", "cat ./stack.json"),
    (">", "{ \"web\": [\"Next.js\",\"TypeScript\",\"Tailwind\"], \"api\": [\"FastAPI\",\"PostgreSQL\",\"pgvector\"],"),
    (">", "  \"ai\": [\"RAG\",\"hybrid search\",\"Claude\"], \"chain\": [\"Solidity\",\"Remix\"], \"ops\": [\"Docker\"] }"),
    ("$", "echo $MOTTO"),
    (">", "Concept-first projects. Never copy-paste tutorials."),
]
TW, LH, TOP = 1000, 27, 78
TH = TOP + LH * len(lines) + 40
t = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">
<defs>
  <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{L}"/><stop offset=".5" stop-color="#1f3300"/><stop offset="1" stop-color="{L}"/></linearGradient>
  <filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
  text{{font-family:{MONO};font-size:15.5px}}
  .cur{{animation:b 1s steps(1) infinite}} @keyframes b{{50%{{opacity:0}}}}
</style>
<rect x="1" y="1" width="{TW-2}" height="{TH-2}" rx="14" fill="#07090a" stroke="url(#bd)" stroke-width="2"/>
<path d="M1 15 a14 14 0 0 1 14 -14 H{TW-15} a14 14 0 0 1 14 14 V44 H1 Z" fill="#111612"/>
<circle cx="26" cy="23" r="7" fill="#ff5f57"/><circle cx="50" cy="23" r="7" fill="#febc2e"/><circle cx="74" cy="23" r="7" fill="#28c840"/>
<text x="{TW/2}" y="28" text-anchor="middle" fill="#7d8a70" font-size="13">mufaiz@dev: ~/universe</text>''']
step = 0.0
for i, (k, s) in enumerate(lines):
    y = TOP + i * LH
    esc = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    cmd = k == "$"
    dur = max(0.25, len(s) * (0.045 if cmd else 0.012))
    width = len(s) * 9.4 + 40
    t.append(f'<clipPath id="c{i}"><rect x="20" y="{y-20}" height="28" width="0"><animate attributeName="width" from="0" to="{width:.0f}" begin="{step:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
    if cmd:
        t.append(f'<g clip-path="url(#c{i})"><text x="24" y="{y}"><tspan fill="{L}" font-weight="700">❯</tspan><tspan fill="#00e5ff"> ~ </tspan><tspan fill="#fff">{esc}</tspan></text></g>')
    else:
        # colour the [tag] part
        if esc.startswith("["):
            tag, rest = esc.split("]", 1)
            body = f'<tspan fill="{L}" font-weight="700">{tag}]</tspan><tspan fill="#c9d1c0">{rest}</tspan>'
        else:
            body = f'<tspan fill="#c9d1c0">{esc}</tspan>'
        t.append(f'<g clip-path="url(#c{i})"><text x="24" y="{y}" xml:space="preserve">{body}</text></g>')
    step += dur + (0.35 if cmd else 0.15)
yl = TOP + len(lines) * LH
t.append(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{step:.2f}s" dur="0.1s" fill="freeze"/><text x="24" y="{yl}"><tspan fill="{L}" font-weight="700">❯</tspan><tspan fill="#00e5ff"> ~ </tspan></text><rect class="cur" x="64" y="{yl-15}" width="10" height="19" fill="{L}" filter="url(#gl)"/></g>')
t.append('</svg>')
save("terminal.svg", "\n".join(t))

# ───────────────────────── JURISNOVA PIPELINE ─────────────────────────
nodes = [("QUESTION", "user asks"), ("NEXT.JS", "typed UI"), ("FASTAPI", "auth + API"),
         ("HYBRID SEARCH", "pgvector + keyword"), ("CLAUDE", "grounded answer"), ("VALIDATOR", "checks citations")]
PW, PH = 1200, 330
bw, bh, gap = 162, 74, 30
x0 = (PW - (len(nodes) * bw + (len(nodes) - 1) * gap)) / 2
cy = 175
j = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">
<defs>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{L}" opacity=".13"/></pattern>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0f05"/><stop offset="1" stop-color="#000"/></linearGradient>
  <filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
  .h{{font-family:{FONT};font-weight:900}} .m{{font-family:{MONO}}}
  .pulse{{animation:p 2.4s ease-in-out infinite}} @keyframes p{{50%{{opacity:.35}}}}
</style>
<rect width="{PW}" height="{PH}" rx="18" fill="url(#bg)"/>
<rect width="{PW}" height="{PH}" rx="18" fill="url(#dots)"/>
<rect x="1" y="1" width="{PW-2}" height="{PH-2}" rx="18" fill="none" stroke="{L}" stroke-opacity=".5" stroke-width="2"/>
<text x="40" y="58" class="h" font-size="34" fill="#fff" letter-spacing="2">JURIS<tspan fill="{L}">NOVA</tspan></text>
<text x="262" y="57" class="m" font-size="15" fill="#9aa88a">// AI legal research that refuses to hallucinate</text>
<g class="m" font-size="12" text-anchor="end"><rect x="1010" y="36" width="152" height="28" rx="14" fill="{L}"/><text x="1148" y="55" fill="#000" font-weight="700">● IN DEVELOPMENT</text></g>''']
path_d = f"M{x0+bw/2:.0f} {cy} H{x0+(len(nodes)-1)*(bw+gap)+bw/2:.0f}"
j.append(f'<path id="flow" d="{path_d}" stroke="{L}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="6 6"><animate attributeName="stroke-dashoffset" from="24" to="0" dur="0.8s" repeatCount="indefinite"/></path>')
for k in range(3):
    j.append(f'<circle r="5" fill="{L}" filter="url(#gl)"><animateMotion dur="3.6s" begin="{k*1.2}s" repeatCount="indefinite"><mpath href="#flow"/></animateMotion><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.05;0.9;1" dur="3.6s" begin="{k*1.2}s" repeatCount="indefinite"/></circle>')
for i, (a, b) in enumerate(nodes):
    x = x0 + i * (bw + gap)
    last = i == len(nodes) - 1
    j.append(f'''<g>
  <rect x="{x:.0f}" y="{cy-bh/2}" width="{bw}" height="{bh}" rx="12" fill="{'#1a2600' if last else '#0b0f08'}" stroke="{L}" stroke-width="{2.5 if last else 1.5}"{' filter="url(#gl)"' if last else ''}/>
  <rect x="{x:.0f}" y="{cy-bh/2}" width="{bw}" height="{bh}" rx="12" fill="none" stroke="{L}" stroke-width="3" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="3.6s" begin="{i*0.6:.1f}s" repeatCount="indefinite" keyTimes="0;0.1;0.3"/></rect>
  <text x="{x+bw/2:.0f}" y="{cy-4}" text-anchor="middle" class="h" font-size="15" fill="{L if last else '#fff'}" letter-spacing="1.5">{a}</text>
  <text x="{x+bw/2:.0f}" y="{cy+18}" text-anchor="middle" class="m" font-size="12" fill="#8b9780">{b}</text>
  <text x="{x+bw/2:.0f}" y="{cy-bh/2-12}" text-anchor="middle" class="m" font-size="11" fill="{L}" opacity=".6">0{i+1}</text>
</g>''')
feats = ["✓ every claim linked to a source", "✓ \"insufficient evidence\" instead of guessing", "✓ reviewer workflow + eval runs", "✓ 46 tests · Postgres + pgvector"]
for i, f in enumerate(feats):
    j.append(f'<text x="{60 + (i%2)*560}" y="{268 + (i//2)*28}" class="m pulse" style="animation-delay:{i*0.6}s" font-size="13.5" fill="#c9d1c0">{f.replace(chr(34), "&quot;")}</text>')
j.append('</svg>')
save("jurisnova.svg", "\n".join(j))

# ───────────────────────── SECTION HEADERS ─────────────────────────
def header(fname, num, title):
    hw = 1200
    save(fname, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{hw}" height="70" viewBox="0 0 {hw} 70">
<defs><linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{L}"/><stop offset="1" stop-color="{L}" stop-opacity="0"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="{hw}" height="70" rx="12" fill="#050805"/>
<text x="22" y="44" font-family="{MONO}" font-size="16" fill="{L}" font-weight="700">{num}</text>
<text x="62" y="46" font-family="{FONT}" font-size="30" font-weight="900" fill="#fff" letter-spacing="3">{title}</text>
<rect x="6" y="60" width="{hw-12}" height="2" fill="url(#ln)"/>
<rect x="6" y="58" width="80" height="6" rx="3" fill="{L}" filter="url(#gl)"><animate attributeName="x" values="6;{hw-90};6" dur="6s" repeatCount="indefinite"/></rect>
</svg>''')
header("h-about.svg", "01", "WHO AM I")
header("h-build.svg", "02", "WHAT I'M BUILDING")
header("h-lab.svg", "03", "THE LAB")
header("h-stack.svg", "04", "TECH ARSENAL")
header("h-3d.svg", "05", "CONTRIBUTIONS IN 3D")
header("h-snake.svg", "06", "THE SNAKE GAME")

# ───────────────────────── FOOTER ─────────────────────────
f = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#0b1500"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1200" height="200" rx="18" fill="url(#bg)"/>''']
for k in range(3):
    f.append(f'<path fill="none" stroke="{L}" stroke-width="{2-k*0.5}" opacity="{0.9-k*0.25}"><animate attributeName="d" dur="{5+k}s" repeatCount="indefinite" values="M0 {150+k*10} C300 {110+k*10} 900 {190+k*10} 1200 {150+k*10};M0 {150+k*10} C300 {190+k*10} 900 {110+k*10} 1200 {150+k*10};M0 {150+k*10} C300 {110+k*10} 900 {190+k*10} 1200 {150+k*10}"/></path>')
f.append(f'''<text x="600" y="70" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="900" fill="#fff" letter-spacing="4">THANKS FOR VISITING</text>
<text x="600" y="102" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{L}" filter="url(#gl)">&lt;/&gt; built in public · one commit at a time</text>
</svg>''')
save("footer.svg", "\n".join(f))
print("ok")
