#!/usr/bin/env python3
"""Generates every HTML page with a shared header, drawer and footer.
Edit content in tools/pages.py and content/updates.json, then run: npm run build"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://www.example.org"  # PLACEHOLDER: set the real domain before launch
EMAIL, PHONE, TEL = "cedratsecretariat@gmail.com", "+234 906 566 7431", "+2349065667431"

NAV = [
    ("About", "about", "Who we are and why CeDRAT exists", [
        ("why-we-exist", "Why We Exist", "The epistemic problem we address"),
        ("vision-mission", "Vision & Mission", "Vision, mission and strategic aim"),
        ("values", "Our Values", "Five working commitments"),
        ("people", "Our People", "Director and co-founders")]),
    ("Programmes", "programmes", "Five flagship programmes and how they are funded", [
        ("left-field-research", "Left Field Research", "Working papers and reports"),
        ("policy-engagement", "Policy Engagement", "Briefs and roundtables"),
        ("public-discourse", "Public Discourse", "Webinars, podcast, op-eds"),
        ("capacity-development", "Capacity Development", "Fellowships and mentorship"),
        ("global-dialogue", "Global Dialogue", "Partnerships and symposia"),
        ("funding-model", "Funding Model", "Sources and safeguards")]),
    ("Publications", "publications", "Scholars' works and forthcoming CeDRAT research", [
        ("books", "Books", "Authored and edited volumes"),
        ("journal-articles", "Journal Articles", "Peer-reviewed writing"),
        ("working-papers", "Working Papers", "Forthcoming series"),
        ("policy-briefs", "Policy Briefs", "Forthcoming briefs")]),
    ("Impact", "impact", "How we work, for whom, and what we aim for", [
        ("our-approach", "Our Approach", "From research to public life"),
        ("target-audiences", "Target Audiences", "Who the work serves"),
        ("expected-outcomes", "Expected Outcomes", "Three-year targets")]),
    ("Get Involved", "get-involved", "Partner, apply or ask for comment", [
        ("partnerships", "Partnerships", "Universities, funders, institutions"),
        ("fellowships", "Fellowships", "Inaugural cohort, 2027/28"),
        ("media-enquiries", "Media Enquiries", "Commentary and interviews")]),
]

def e(s):
    return html.escape(s, quote=True)

def icon(name, cls="h-5 w-5"):
    svg = (ROOT / "node_modules/lucide-static/icons" / f"{name}.svg").read_text()
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r'\s(class|width|height)="[^"]*"', "", svg, count=3)
    return svg.replace("<svg", f'<svg class="{cls} shrink-0" aria-hidden="true" focusable="false"', 1)

def mark(cls="h-9 w-9"):
    """Logo: rings whose centre has been moved toward the margin."""
    return (f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">'
            '<circle cx="20" cy="20" r="18"/><circle cx="16" cy="24" r="11.5"/><circle cx="13" cy="27" r="5" fill="#9E3D1B" stroke="none"/></svg>')

class Page:
    def __init__(self, path, title, desc, body, label=None):
        self.path, self.title, self.desc, self.body = path, title, desc, body
        self.label = label or title

def rel(path):
    return "../" * path.count("/")

def header(path):
    r = rel(path)
    section = path.split("/")[0]
    out = [f'''<header class="relative z-40 border-b border-ink/15 bg-ivory">
<div class="wrap flex h-20 items-center justify-between gap-6">
<a href="{r}index.html" class="flex items-center gap-3 text-forest" aria-label="CeDRAT home">{mark()}<span class="font-display text-2xl font-semibold tracking-tight">CeDRAT</span></a>
<nav aria-label="Main" class="hidden min-[1100px]:block"><ul class="flex items-center gap-8">''']
    for label, slug, blurb, kids in NAV:
        cur = ' aria-current="true"' if section == slug else ""
        links = []
        for k, name, d in kids:
            here = ' aria-current="page"' if path == f"{slug}/{k}.html" else ""
            links.append(f'<li><a href="{r}{slug}/{k}.html"{here} class="block border-t border-ink/15 py-4 hover:text-clay aria-[current=page]:text-clay"><span class="block font-display text-xl">{e(name)}</span><span class="block text-sm text-ink-soft">{e(d)}</span></a></li>')
        out.append(f'''<li class="nav-item">
<span class="flex items-center gap-1"><a class="nav-top"{cur} href="{r}{slug}/index.html">{label}</a>
<button type="button" class="p-1" aria-expanded="false" aria-controls="p-{slug}" aria-label="Show {label} menu">{icon("chevron-down","h-4 w-4")}</button></span>
<div id="p-{slug}" class="panel absolute inset-x-0 top-full border-y border-ink/15 bg-ivory-light shadow-[0_24px_40px_-24px_rgba(12,32,21,.35)]">
<div class="wrap grid grid-cols-12 gap-8 py-8"><div class="col-span-4"><p class="d3 text-forest">{label}</p><p class="mt-3 max-w-[30ch] text-ink-soft">{blurb}</p><a class="link mt-6" href="{r}{slug}/index.html">{label} overview {icon("arrow-right","h-4 w-4")}</a></div>
<ul class="col-span-8 grid grid-cols-2 gap-x-8 self-start">{"".join(links)}</ul></div></div></li>''')
    cur = ' aria-current="page"' if section == "contact" else ""
    out.append(f'''<li><a class="nav-top"{cur} href="{r}contact/index.html">Contact</a></li></ul></nav>
<button id="menu-open" type="button" class="flex items-center gap-2 border border-ink/30 px-4 py-2 text-sm font-semibold min-[1100px]:hidden" aria-expanded="false" aria-controls="drawer">{icon("menu")} Menu</button>
</div></header>''')
    return "".join(out)

def drawer(path):
    r = rel(path)
    out = [f'''<div id="drawer" role="dialog" aria-modal="true" aria-label="Site menu" class="on-dark fixed inset-0 z-50 overflow-y-auto bg-forest-deep text-ivory min-[1100px]:hidden">
<div class="flex h-20 items-center justify-between px-5 sm:px-8"><span class="font-display text-2xl">CeDRAT</span>
<button id="menu-close" type="button" class="flex items-center gap-2 border border-ivory/40 px-4 py-2 text-sm font-semibold">{icon("x")} Close</button></div>
<nav aria-label="Mobile" class="px-5 pb-16 sm:px-8"><a class="block border-t border-ivory/20 py-4 font-display text-2xl" href="{r}index.html">Home</a>''']
    for label, slug, _, kids in NAV:
        op = " open" if path.startswith(slug + "/") else ""
        items = "".join(f'<li><a class="block py-3 text-ivory/90" href="{r}{slug}/{k}.html"' + (' aria-current="page"' if path == f"{slug}/{k}.html" else "") + f'>{e(n)}</a></li>' for k, n, _ in kids)
        out.append(f'''<details class="group border-t border-ivory/20"{op}><summary class="flex cursor-pointer list-none items-center justify-between py-4 font-display text-2xl">{label}<span class="transition-transform group-open:rotate-180">{icon("chevron-down")}</span></summary>
<ul class="pb-4 pl-4"><li><a class="block py-3 font-semibold text-ochre" href="{r}{slug}/index.html">{label} overview</a></li>{items}</ul></details>''')
    out.append(f'<a class="block border-y border-ivory/20 py-4 font-display text-2xl" href="{r}contact/index.html">Contact</a></nav></div>')
    return "".join(out)

def newsletter(uid):
    return f'''<form class="newsletter max-w-md">
<label for="{uid}" class="font-semibold">Research and event updates by email</label>
<div class="mt-2 flex"><input id="{uid}" name="email" type="email" size="10" required autocomplete="email" class="min-w-0 flex-1 border border-ivory/40 bg-transparent px-4 py-3 text-ivory placeholder:text-ivory/60" placeholder="you@example.com">
<button class="btn btn-solid on-forest">Subscribe</button></div>
<p class="mt-2 text-sm text-ivory/75">The mailing list is not yet open.</p><p role="status" class="mt-1 text-sm text-ochre"></p></form>'''

def footer(path):
    r = rel(path)
    cols = "".join(
        f'<div><h2 class="font-sans text-sm font-semibold text-ochre"><a href="{r}{slug}/index.html">{label}</a></h2><ul class="mt-4 space-y-2 text-[.95rem] text-ivory/80">'
        + "".join(f'<li><a class="hover:text-ivory hover:underline" href="{r}{slug}/{k}.html">{e(n)}</a></li>' for k, n, _ in kids)
        + "</ul></div>" for label, slug, _, kids in NAV)
    return f'''<footer class="on-dark bg-forest-deep text-ivory">
<div class="wrap py-16">
<div class="grid grid-cols-1 gap-10 border-b border-ivory/20 pb-12 lg:grid-cols-12">
<div class="lg:col-span-7"><p class="d2 max-w-[18ch]">Centre for Decolonial Research and Alternative Thought</p>
<p class="mt-5 max-w-[56ch] text-ivory/75">An independent, pro-African think tank committed to epistemic justice, the Left Field Narrative and the amplification of marginalised knowledge systems in global policy and discourse.</p></div>
<div class="space-y-6 lg:col-span-5">{newsletter("nl-footer")}
<ul class="space-y-2"><li><a class="link break-all" href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></li><li><a class="link" href="tel:{TEL}">{icon("phone")}{PHONE}</a></li></ul></div></div>
<nav aria-label="Footer" class="grid gap-10 py-12 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5">{cols}</nav>
<div class="flex flex-col gap-3 border-t border-ivory/20 pt-6 text-sm text-ivory/70 md:flex-row md:justify-between">
<p>&copy; 2026 CeDRAT. Founded May 2026, operating virtually.</p><p>Conceived by Divine Otumbere Weldone and Oyinmiebi Peter.</p>
<p class="flex gap-5"><a class="underline" href="{r}updates/index.html">News and updates</a><a class="underline" href="{r}contact/index.html">Contact</a></p></div></div></footer>'''

def render(p):
    r = rel(p.path)
    full = "CeDRAT | Centre for Decolonial Research and Alternative Thought" if p.path == "index.html" else f"{p.title} | CeDRAT"
    url = f"{SITE_URL}/{p.path}".replace("/index.html", "/")
    ld = ""
    if p.path == "index.html":
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Centre for Decolonial Research and Alternative Thought", "alternateName": "CeDRAT", "foundingDate": "2026-05", "email": EMAIL, "telephone": TEL, "url": SITE_URL + "/"}) + "</script>"
    body = p.body.replace("{R}", r)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(p.desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CeDRAT">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(p.desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/images/og-card.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14301F">
<link rel="icon" href="{r}assets/icons/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}css/styles.css">
{ld}</head>
<body>
<a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:left-3 focus:top-3 focus:z-[60] focus:bg-ink focus:px-4 focus:py-2 focus:text-ivory">Skip to content</a>
{header(p.path)}{drawer(p.path)}
<main id="main" tabindex="-1">{body}</main>
{footer(p.path)}
<button id="to-top" type="button" hidden class="fixed bottom-5 right-5 z-30 border border-ivory/40 bg-forest p-3 text-ivory shadow-lg" aria-label="Back to top">{icon("arrow-up")}</button>
<script src="{r}js/config.js" defer></script>
<script src="{r}js/components.js" defer></script>
<script src="{r}js/main.js" defer></script>
</body>
</html>
'''

if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    sys.modules["build"] = sys.modules["__main__"]
    import pages
    built = pages.all_pages()
    for p in built:
        f = ROOT / p.path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(render(p))
    urls = "".join(f"<url><loc>{SITE_URL}/{p.path.replace('index.html','')}</loc></url>\n" for p in built if p.path != "404.html")
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    (ROOT / "assets/icons/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#14301F"/><g fill="none" stroke="#F4EFE3" stroke-width="2"><circle cx="20" cy="20" r="15"/><circle cx="17" cy="23" r="9.5"/></g><circle cx="15" cy="25" r="4.5" fill="#E29B6B"/></svg>\n')
    print(len(built), "pages built")
