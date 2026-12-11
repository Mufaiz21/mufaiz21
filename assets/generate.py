import random, sys, os
OUT = sys.argv[1]
random.seed(21)
L = "#00ff41"   # matrix green
FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace"

def save(name, s):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)

# ───────────────────────── HERO (matrix rain + typed name) ─────────────────────────
W, H = 1200, 440
G = L          # matrix green
p = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="trail" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{G}" stop-opacity="0"/>
    <stop offset="0.75" stop-color="{G}" stop-opacity="0.55"/>
    <stop offset="0.97" stop-color="{G}" stop-opacity="1"/>
    <stop offset="1" stop-color="#eaffea" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vignette" cx="0.5" cy="0.48" r="0.62">
    <stop offset="0" stop-color="#000" stop-opacity="0.92"/>
    <stop offset="0.55" stop-color="#000" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#000" stop-opacity="0"/>
  </radialGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity="0.35"/></pattern>
  <filter id="glow" x="-10%" y="-40%" width="120%" height="180%">
    <feGaussianBlur stdDeviation="5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="typed"><rect x="0" y="0" height="{H}" width="0">
    <animate attributeName="width" values="{";".join(str(150 + i*47) for i in range(15))};1200" dur="1.6s" begin="0.9s" fill="freeze" calcMode="discrete"/>
  </rect></clipPath>
</defs>
<style>
  .m{{font-family:'JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace}}
  .rain text{{font-family:Consolas,'Courier New',monospace;font-size:15px;font-weight:700}}
  .col{{animation:fall linear infinite}}
  @keyframes fall{{from{{transform:translateY(-560px)}}to{{transform:translateY({H+40}px)}}}}
  .cur{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
  .flick{{animation:fl 7s infinite}} @keyframes fl{{0%,93%,100%{{opacity:1}}94%{{opacity:.55}}95%{{opacity:1}}97%{{opacity:.75}}}}
  .fade{{opacity:0;animation:in .6s ease-out forwards}} @keyframes in{{to{{opacity:1}}}}
</style>
<rect width="{W}" height="{H}" fill="#010401"/>
<g class="rain">''']
CHARS = "0123456789ABCDEF<>/{}[]=+*#$%&"
for c in range(64):
    x = 6 + c * 18.8
    n = random.randint(14, 30)
    text = "".join(random.choice(CHARS) for _ in range(n))
    tsp = "".join(f'<tspan x="{x:.0f}" dy="18">{ch}</tspan>' for ch in text.replace("&", "＆").replace("<", "‹").replace(">", "›"))
    dur = random.uniform(4.5, 11)
    delay = -random.uniform(0, dur)
    op = random.choice([0.35, 0.5, 0.7, 0.9])
    p.append(f'<g class="col" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s" opacity="{op}"><text fill="url(#trail)">{tsp}</text></g>')
p.append(f'''</g>
<rect width="{W}" height="{H}" fill="url(#vignette)"/>
<g class="m flick">
  <text x="150" y="118" font-size="17" fill="{G}" opacity=".85">root@mufaiz21<tspan fill="#9fb89f">:</tspan><tspan fill="#7ad7ff">~</tspan><tspan fill="#9fb89f">$</tspan> <tspan fill="#e8ffe8">./whoami --verbose</tspan></text>
  <g filter="url(#glow)"><g clip-path="url(#typed)">
    <text x="150" y="205" font-size="80" font-weight="800" fill="{G}" textLength="705" lengthAdjust="spacingAndGlyphs">MUFAIZ UL ISLAM</text>
  </g></g>
  <rect class="cur" x="150" y="148" width="38" height="66" fill="{G}" opacity="0">
    <animate attributeName="x" values="{";".join(str(150 + i*47) for i in range(16))}" dur="1.6s" begin="0.9s" fill="freeze" calcMode="discrete"/>
    <set attributeName="opacity" to="1" begin="0.9s"/>
  </rect>
  <g class="fade" style="animation-delay:2.7s" font-size="16">
    <text x="150" y="262" fill="#9fb89f">&gt; <tspan fill="#e8ffe8">full-stack developer</tspan>  <tspan fill="{G}">//</tspan>  <tspan fill="#e8ffe8">blockchain</tspan>  <tspan fill="{G}">//</tspan>  <tspan fill="#e8ffe8">ai systems</tspan></text>
    <text x="150" y="292" fill="#9fb89f">&gt; currently building <tspan fill="{G}" font-weight="700">JurisNova</tspan>: AI that cites its sources</text>
  </g>
</g>
<rect width="{W}" height="{H}" fill="url(#scan)"/>
<g class="m" font-size="12" fill="{G}" opacity=".8">
  <rect x="18" y="18" width="{W-36}" height="{H-36}" fill="none" stroke="{G}" stroke-opacity=".35" stroke-dasharray="2 6"/>
  <text x="34" y="44">[ SESSION 0x2026 ]</text>
  <text x="{W-34}" y="44" text-anchor="end">SECURE SHELL · ENCRYPTED</text>
  <text x="34" y="{H-30}"><tspan class="cur">█</tspan> STATUS: ONLINE</text>
  <text x="{W-34}" y="{H-30}" text-anchor="end">C · C++ · PYTHON · SOLIDITY · JAVASCRIPT</text>
</g>
</svg>''')
save("hero.svg", "\n".join(p))

# ───────────────────────── TERMINAL ─────────────────────────
lines = [
    ("$", "whoami"),
    (">", "Mufaiz Ul Islam: I build systems, then take them apart to see why they work."),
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
<text x="{TW/2}" y="28" text-anchor="middle" fill="#7d8a70" font-size="13">root@mufaiz21: ~</text>''']
step = 0.0
for i, (k, s) in enumerate(lines):
    y = TOP + i * LH
    esc = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    cmd = k == "$"
    dur = max(0.25, len(s) * (0.045 if cmd else 0.012))
    width = len(s) * 9.4 + 40
    t.append(f'<clipPath id="c{i}"><rect x="20" y="{y-20}" height="28" width="0"><animate attributeName="width" from="0" to="{width:.0f}" begin="{step:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
    if cmd:
        t.append(f'<g clip-path="url(#c{i})"><text x="24" y="{y}"><tspan fill="{L}" font-weight="700">❯</tspan><tspan fill="#7ad7ff"> ~ </tspan><tspan fill="#fff">{esc}</tspan></text></g>')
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
t.append(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{step:.2f}s" dur="0.1s" fill="freeze"/><text x="24" y="{yl}"><tspan fill="{L}" font-weight="700">❯</tspan><tspan fill="#7ad7ff"> ~ </tspan></text><rect class="cur" x="64" y="{yl-15}" width="10" height="19" fill="{L}" filter="url(#gl)"/></g>')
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

# ───────────────────────── SECTION HEADERS (terminal commands) ─────────────────────────
def header(fname, num, cmd, comment):
    hw = 1200
    save(fname, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{hw}" height="64" viewBox="0 0 {hw} 64">
<rect x="1" y="1" width="{hw-2}" height="62" rx="8" fill="#020702" stroke="{L}" stroke-opacity=".3"/>
<rect x="1" y="1" width="5" height="62" rx="2" fill="{L}"/>
<text x="26" y="40" font-family="{MONO}" font-size="20" xml:space="preserve"><tspan fill="{L}" opacity=".55">[{num}]</tspan>  <tspan fill="{L}" font-weight="700">root@mufaiz21</tspan><tspan fill="#9fb89f">:</tspan><tspan fill="#7ad7ff">~</tspan><tspan fill="#9fb89f">$ </tspan><tspan fill="#f0fff0" font-weight="700">{cmd}</tspan><tspan fill="{L}"> █<animate attributeName="fill-opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></tspan></text>
<text x="{hw-26}" y="40" text-anchor="end" font-family="{MONO}" font-size="15" fill="#6f8f6f"># {comment}</text>
</svg>''')
header("h-about.svg", "0x01", "cat about.md", "who I am")
header("h-build.svg", "0x02", "./jurisnova --status", "what I'm building")
header("h-lab.svg", "0x03", "ls ~/lab", "projects")
header("h-stack.svg", "0x04", "cat stack.json", "tech arsenal")
header("h-3d.svg", "0x05", "git log --graph --3d", "contributions")
header("h-snake.svg", "0x06", "./snake --eat commits", "snake game")

# ───────────────────────── FOOTER ─────────────────────────
save("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150">
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity="0.4"/></pattern>
<filter id="gl"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect x="1" y="1" width="1198" height="148" rx="10" fill="#020702" stroke="{L}" stroke-opacity=".3"/>
<g font-family="{MONO}" font-size="18" xml:space="preserve">
  <text x="36" y="52"><tspan fill="{L}" font-weight="700">root@mufaiz21</tspan><tspan fill="#9fb89f">:</tspan><tspan fill="#7ad7ff">~</tspan><tspan fill="#9fb89f">$ </tspan><tspan fill="#f0fff0" font-weight="700">exit</tspan></text>
  <text x="36" y="86" fill="#9fb89f">&gt; thanks for visiting. <tspan fill="{L}">built in public, one commit at a time.</tspan></text>
  <text x="36" y="120" fill="#6f8f6f">&gt; connection closed<tspan fill="{L}" filter="url(#gl)"> █<animate attributeName="fill-opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></tspan></text>
</g>
<rect width="1200" height="150" rx="10" fill="url(#scan)"/>
</svg>''')
print("ok")
