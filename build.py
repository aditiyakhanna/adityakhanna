import pathlib, shutil
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

SITE = "https://adityakhanna.onrender.com/"
md = MarkdownIt("commonmark", {"html": True}).enable("table").use(anchors_plugin, max_level=3)
out = pathlib.Path("public")
shutil.copytree("static", out, dirs_exist_ok=True) if pathlib.Path("static").exists() else out.mkdir(exist_ok=True)

urls = []
for f in pathlib.Path("content").glob("*.md"):
    text = f.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ")
    url = f"{SITE}/" if f.stem == "index" else f"{SITE}/{f.stem}.html"
    urls.append(url)
    (out / f"{f.stem}.html").write_text(
        f'<!doctype html><html lang="en"><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{title}</title><link rel="canonical" href="{url}">'
        f'<body style="max-width:46rem;margin:auto;padding:1rem;font-family:sans-serif">'
        f'{md.render(text)}</body></html>', encoding="utf-8")

(out / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
