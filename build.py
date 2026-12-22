import html, pathlib, shutil
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

SITE = "https://adityakhanna.onrender.com/"   # <- change to your Render address
NAME = "Exam Prep Hub"
TAGLINE = "Free study guides for India's competitive exams"

# Homepage cards. A "page" card builds from content/<page>.md; a "url" card links out.
CARDS = [
    dict(tag="MBA", color="#7c3aed", icon="📐", title="CAT 2027 Quant Formula Blueprint",
         desc="Formulas, common traps and practice questions across arithmetic, algebra, number system, geometry and modern maths.",
         page="cat-2027-quant-formula-blueprint"),
    dict(tag="Engineering", color="#0ea5e9", icon="⚙️", title="JEE Main 2027 Guide",
         desc="Session dates, paper pattern, marking scheme and preparation tips.",
         url="https://gist.github.com/aditiyakhanna/063f5285853418c2e0e1a7faaaf64802"),
    dict(tag="Government", color="#f97316", icon="🏛️", title="SSC CGL Guide",
         desc="Eligibility, exam pattern, selection process and a preparation strategy.",
         url="https://gist.github.com/aditiyakhanna/60f1b1f3f26bbaa9aef50c9506a59497"),
    dict(tag="Government", color="#f97316", icon="📋", title="Top 10 Government Exams in India",
         desc="Compare eligibility, selection processes and career options.",
         url="https://gist.github.com/aditiyakhanna/69afd2035f774ae624b68b2f42592001"),
]

CSS = """
:root{--bg:#fafaff;--fg:#1e1b3a;--muted:#5b5877;--card:#fff;--line:#e6e4f5;--a:#6d28d9;--b:#ec4899;--code:#f3f0ff}
@media(prefers-color-scheme:dark){:root{--bg:#0f0e1a;--fg:#ecebff;--muted:#a9a6c8;--card:#1a1830;--line:#2c2a4a;--a:#a78bfa;--b:#f472b6;--code:#23203f}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.7 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--a)}
header.nav{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.wrap{max-width:68rem;margin:auto;padding:0 1.25rem}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:3.6rem}
.brand{font-weight:800;text-decoration:none;color:var(--fg);font-size:1.1rem}
.brand span{background:linear-gradient(90deg,var(--a),var(--b));-webkit-background-clip:text;background-clip:text;color:transparent}
.nav a.link{text-decoration:none;color:var(--muted);font-weight:600;font-size:.95rem}
.hero{background:linear-gradient(135deg,#6d28d9,#db2777 60%,#f97316);color:#fff;padding:4.5rem 0 5rem}
.hero h1{font-size:clamp(2rem,5vw,3.4rem);line-height:1.1;margin:0 0 1rem;letter-spacing:-.02em}
.hero p{font-size:1.2rem;max-width:36rem;margin:0 0 1.6rem;opacity:.95}
.btn{display:inline-block;background:#fff;color:#6d28d9;padding:.7rem 1.3rem;border-radius:999px;font-weight:700;text-decoration:none}
.chips{margin-top:1.6rem;display:flex;gap:.6rem;flex-wrap:wrap}
.chips span{background:rgba(255,255,255,.18);padding:.3rem .8rem;border-radius:999px;font-size:.9rem;font-weight:600}
h2.sec{margin:3rem 0 1.2rem;font-size:1.6rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(16rem,1fr));gap:1.2rem;margin-bottom:3rem}
.card{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-top:5px solid var(--c);border-radius:1rem;padding:1.3rem;text-decoration:none;color:var(--fg);transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-4px);box-shadow:0 12px 28px rgba(109,40,217,.18)}
.card .ic{font-size:2rem}.card h3{margin:.5rem 0 .4rem;font-size:1.15rem;line-height:1.3}
.card p{margin:0 0 1rem;color:var(--muted);font-size:.95rem;flex:1}
.tag{align-self:flex-start;background:var(--c);color:#fff;font-size:.75rem;font-weight:700;padding:.2rem .65rem;border-radius:999px}
.note{background:var(--code);border-radius:.8rem;padding:1rem 1.2rem;color:var(--muted);font-size:.95rem;margin-bottom:3rem}
article{max-width:48rem;margin:2.5rem auto 4rem;padding:0 1.25rem}
article h1{font-size:clamp(1.9rem,4vw,2.6rem);line-height:1.15;letter-spacing:-.02em;margin:.2rem 0 1rem;background:linear-gradient(90deg,var(--a),var(--b));-webkit-background-clip:text;background-clip:text;color:transparent}
article h2{margin-top:2.6rem;padding-bottom:.3rem;border-bottom:3px solid var(--line)}
article h3{margin-top:1.8rem;color:var(--a)}
article ul,article ol{padding-left:1.4rem}article li{margin:.3rem 0}
article table{display:block;overflow-x:auto;border-collapse:collapse}
article th,article td{border:1px solid var(--line);padding:.5rem .8rem;text-align:left}
article th{background:var(--code)}
article details{background:var(--card);border:1px solid var(--line);border-radius:.8rem;padding:.8rem 1.1rem}
article summary{cursor:pointer;font-weight:700}
article code{background:var(--code);padding:.1rem .35rem;border-radius:.3rem}
.back{display:inline-block;margin-top:2rem;text-decoration:none;font-weight:600}
footer{border-top:1px solid var(--line);padding:2rem 0;color:var(--muted);font-size:.9rem;text-align:center}
"""

def page(title, desc, url, body, home=False):
    t = html.escape(title if home else f"{title} | {NAME}")
    d = html.escape(desc)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="{'website' if home else 'article'}"><meta property="og:url" content="{url}">
<style>{CSS}</style></head><body>
<header class="nav"><div class="wrap"><a class="brand" href="/"><span>{NAME}</span></a><a class="link" href="/#guides">Guides</a></div></header>
{body}
<footer><div class="wrap">© 2026 {NAME}. Exam dates and rules change, so check the official exam website before acting.</div></footer>
</body></html>"""

def card(c):
    href = f"/{c['page']}.html" if "page" in c else c["url"]
    ext = "" if "page" in c else ' target="_blank" rel="noopener"'
    return (f'<a class="card" style="--c:{c["color"]}" href="{href}"{ext}><span class="ic">{c["icon"]}</span>'
            f'<h3>{html.escape(c["title"])}</h3><p>{html.escape(c["desc"])}</p>'
            f'<span class="tag">{c["tag"]}</span></a>')

md = MarkdownIt("commonmark", {"html": True}).enable("table").use(anchors_plugin, max_level=3)
out = pathlib.Path("public")
out.mkdir(exist_ok=True)
if pathlib.Path("static").exists():
    shutil.copytree("static", out, dirs_exist_ok=True)

home = f"""<section class="hero"><div class="wrap"><h1>{NAME}</h1><p>{TAGLINE}. Formulas, exam patterns and preparation plans in plain language.</p>
<a class="btn" href="#guides">Browse guides</a>
<div class="chips"><span>CAT</span><span>JEE Main</span><span>SSC CGL</span><span>Govt. exams</span></div></div></section>
<main class="wrap"><h2 class="sec" id="guides">Study guides</h2><div class="grid">{''.join(card(c) for c in CARDS)}</div>
<div class="note">New guides are added as exam notifications come out.</div></main>"""
urls = [f"{SITE}/"]
(out / "index.html").write_text(page(f"{NAME}: {TAGLINE}", TAGLINE + " covering CAT, JEE Main, SSC CGL and other government exams.", f"{SITE}/", home, True), encoding="utf-8")

for c in CARDS:
    if "page" not in c:
        continue
    text = pathlib.Path("content", c["page"] + ".md").read_text(encoding="utf-8")
    url = f"{SITE}/{c['page']}.html"
    urls.append(url)
    body = f'<article>{md.render(text)}<a class="back" href="/">← All guides</a></article>'
    title = text.splitlines()[0].lstrip("# ").strip()
    (out / f"{c['page']}.html").write_text(page(title, c["desc"], url, body), encoding="utf-8")

(out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
(out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
