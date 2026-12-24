"""Builds assets/banner-dark.svg and assets/banner-light.svg (stdlib only).
Adapted from github.com/LondheShubham153/LondheShubham153 (Apache-2.0); modified for Ishit Atwal.
Edit NAME, TAGLINES or CHIPS below, then run: python3 scripts/build_banner.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME, INITIALS = "Ishit Atwal", "IA"
TAGLINES = [
    "Cloud &amp; DevOps Engineer",
    "AWS · Docker · Kubernetes · Terraform",
    "CI/CD Automation with Jenkins &amp; GitHub Actions",
    "Building scalable and reliable systems",
]
try:
    REPOS = json.loads((ROOT / "stats.json").read_text())["repos"]
except Exception:
    REPOS = 32
CHIPS = [("AWS", "Cloud"), ("CI/CD", "Automation"), ("Terraform", "IaC"), (str(REPOS), "Public repos")]
THEMES = {
    "dark": dict(bg1="#0a0612", bg2="#1a0f33", text="#ffffff", sub="#c9b8ee", chip="#ffffff", chipo=".08", glow="#7a4fc4", n1="#a47bf0", n2="#ffc86b"),
    "light": dict(bg1="#faf7ff", bg2="#ebe1ff", text="#1b1033", sub="#5b3f99", chip="#7a4fc4", chipo=".10", glow="#b79af0", n1="#6a3fb5", n2="#b8690a"),
}

def build(theme, t):
    dur = len(TAGLINES) * 3
    tags = "\n".join(
        f'<text class="tag{" t0" if i == 0 else ""}" x="250" y="168" style="animation:cycle {dur}s infinite;animation-delay:{i*3}s">{s}</text>'
        for i, s in enumerate(TAGLINES))
    chips = ""
    for i, (v, l) in enumerate(CHIPS):
        x = 250 + i * 175
        chips += (f'<g style="animation:rise .8s {0.4+i*.12:.2f}s backwards"><rect x="{x}" y="205" width="160" height="58" rx="14" fill="{t["chip"]}" fill-opacity="{t["chipo"]}" stroke="#7a4fc4" stroke-opacity=".67"/>'
                  f'<text x="{x+80}" y="233" text-anchor="middle" class="num">{v}</text><text x="{x+80}" y="252" text-anchor="middle" class="lab">{l}</text></g>\n')
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0, 1001, 50))
    grid += "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(0, 301, 50))
    a, b = t["n1"], t["n2"]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300" role="img" aria-label="{NAME}: Cloud and DevOps Engineer">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{a}"><animate attributeName="stop-color" values="{a};{b};{a}" dur="6s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="{b}"><animate attributeName="stop-color" values="{b};{a};{b}" dur="6s" repeatCount="indefinite"/></stop></linearGradient>
<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a4fc4"/><stop offset="1" stop-color="#3a1f73"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".55"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#ffc86b" stop-opacity=".35"/><stop offset="1" stop-color="#ffc86b" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="1000" height="300" rx="20"/></clipPath>
</defs>
<style>
text{{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.name{{font-size:50px;font-weight:800;fill:url(#name)}}
.tag{{font-size:22px;font-weight:600;fill:{t['sub']};opacity:0}}
.num{{font-size:22px;font-weight:800;fill:{t['text']}}}
.lab{{font-size:12px;fill:{t['sub']};letter-spacing:1px;text-transform:uppercase}}
@keyframes cycle{{0%{{opacity:0;transform:translateY(8px)}}4%,21%{{opacity:1;transform:none}}25%,100%{{opacity:0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.t0{{opacity:1}}}}
</style>
<g clip-path="url(#c)">
<rect width="1000" height="300" fill="url(#bg)"/>
<circle cx="120" cy="140" r="220" fill="url(#g1)"><animate attributeName="cx" values="120;220;120" dur="9s" repeatCount="indefinite"/></circle>
<circle cx="900" cy="60" r="200" fill="url(#g2)"><animate attributeName="cy" values="60;140;60" dur="11s" repeatCount="indefinite"/></circle>
<g stroke="{t['glow']}" stroke-opacity=".12">{grid}</g>
<g style="animation:float 4s ease-in-out infinite"><rect x="40" y="60" width="180" height="180" rx="36" fill="url(#tile)" stroke="#a47bf0" stroke-width="2"/>
<text x="130" y="178" text-anchor="middle" font-size="80" font-weight="800" fill="#ffffff">{INITIALS}</text></g>
<text class="name" x="250" y="118" style="animation:rise .8s backwards">{NAME}</text>
{tags}
{chips}</g></svg>'''
    (ROOT / f"assets/banner-{theme}.svg").write_text(svg, encoding="utf-8")

(ROOT / "assets").mkdir(exist_ok=True)
for k, v in THEMES.items():
    build(k, v)
print("banners built")
