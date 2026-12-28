"""All page content. Facts come from the previous CeDRAT site; publication links were checked in December 2026."""
import json
from build import ROOT, NAV, EMAIL, PHONE, TEL, Page, e, icon

# ---------------------------------------------------------------- artwork and photo slots
PALETTES = {"forest": ("#14301F", "#D3A15C", "#9E3D1B"), "clay": ("#9E3D1B", "#F4EFE3", "#14301F"), "sand": ("#CFC2A6", "#14301F", "#9E3D1B")}

def _art(name, w, h, tone, label):
    """Original indigo-cloth-inspired geometry: a resist-dye grid with an off-centre ring system."""
    bg, line, accent = PALETTES[tone]
    cells, s = [], 100
    for y in range(0, h, s):
        for x in range(0, w, s):
            k = (x // s * 3 + y // s * 5) % 4
            cx, cy = x + 50, y + 50
            if k == 0: cells.append("".join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for r in (10, 24, 38)))
            elif k == 1: cells.append("".join(f'<path d="M{x+i} {y+8}V{y+92}"/>' for i in range(14, 90, 12)))
            elif k == 2: cells.append(f'<path d="M{x+8} {y+92}L{cx} {y+8}L{x+92} {y+92}Z M{x+28} {y+80}L{cx} {y+38}L{x+72} {y+80}Z"/>')
            else: cells.append("".join(f'<circle cx="{x+i}" cy="{y+j}" r="3"/>' for i in (20, 50, 80) for j in (20, 50, 80)))
    ox, oy = int(w * .28), int(h * .68)
    rings = "".join(f'<circle cx="{ox}" cy="{oy}" r="{r}"/>' for r in range(60, int(max(w, h) * .5), 46))
    note = f'<rect x="0" y="{h-54}" width="{w}" height="54" fill="{bg}"/><text x="24" y="{h-20}" fill="{line}" font-family="sans-serif" font-size="19">{e(label)}</text>' if label else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice"><rect width="{w}" height="{h}" fill="{bg}"/>'
           f'<g fill="none" stroke="{line}" stroke-width="1.6" opacity=".45">{"".join(cells)}</g><circle cx="{ox}" cy="{oy}" r="150" fill="{bg}"/>'
           f'<g fill="none" stroke="{line}" stroke-width="2.5" opacity=".9">{rings}</g><circle cx="{ox}" cy="{oy}" r="42" fill="{accent}"/>{note}</svg>')
    (ROOT / f"assets/images/{name}.svg").write_text(svg)

def photo(name, brief, cls="aspect-[4/3]", tone="forest", w=800, h=600):
    """Drop assets/images/<name>.jpg in place and rebuild to replace the artwork automatically."""
    if (ROOT / f"assets/images/{name}.jpg").exists():
        src, alt = f"{name}.jpg", brief
    else:
        _art(name, w, h, tone, "Photograph to follow")
        src, alt = f"{name}.svg", f"Geometric artwork standing in for a photograph of {brief[0].lower() + brief[1:]}"
    return f'<img src="{{R}}assets/images/{src}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" class="w-full object-cover {cls}">'

# ---------------------------------------------------------------- shared blocks
ARROW = icon("arrow-right", "h-4 w-4")

def a(href, text, cls="link"):
    ext = ' rel="noopener"' if href.startswith("http") else ""
    pre = "" if href.startswith(("http", "mailto", "tel")) else "{R}"
    return f'<a class="{cls}" href="{pre}{href}"{ext}>{text} {icon("arrow-up-right" if ext else "arrow-right","h-4 w-4")}</a>'

def crumbs(trail):
    lis = ['<li><a class="hover:underline" href="{R}index.html">Home</a></li>']
    for name, href in trail[:-1]:
        lis.append(f'<li aria-hidden="true">/</li><li><a class="hover:underline" href="{{R}}{href}">{e(name)}</a></li>')
    lis.append(f'<li aria-hidden="true">/</li><li aria-current="page">{e(trail[-1][0])}</li>')
    return f'<nav aria-label="Breadcrumb"><ol class="flex flex-wrap gap-2 text-sm opacity-80">{"".join(lis)}</ol></nav>'

def mast(trail, h1, lede, style="ivory", aside=""):
    tone = {"ivory": "bg-ivory", "forest": "on-dark bg-forest text-ivory", "clay": "on-dark bg-clay text-ivory-light", "sand": "bg-ivory-dark"}[style]
    if aside:
        grid = f'<div class="mt-10 grid gap-10 lg:grid-cols-12 lg:items-end"><div class="lg:col-span-7"><h1 class="d1">{h1}</h1><p class="lede mt-8 max-w-[38ch]">{lede}</p></div><div class="lg:col-span-5">{aside}</div></div>'
    else:
        grid = f'<h1 class="d1 mt-10 max-w-[16ch]">{h1}</h1><div class="mt-8 grid lg:grid-cols-12"><p class="lede lg:col-span-7 lg:col-start-6">{lede}</p></div>'
    return f'<section class="{tone} border-b border-ink/15"><div class="wrap pb-14 pt-8 lg:pb-20">{crumbs(trail)}{grid}</div></section>'

def split(title, content, tone="", extra=""):
    """Heading held to the left, reading column to the right."""
    return f'<section class="{tone}"><div class="wrap band grid gap-8 lg:grid-cols-12"><div class="lg:col-span-4"><h2 class="d3">{title}</h2>{extra}</div><div class="lg:col-span-7 lg:col-start-6">{content}</div></div></section>'

def paras(*ps, cls="prose-c"):
    return f'<div class="{cls}">' + "".join(f"<p>{p}</p>" for p in ps) + "</div>"

def rows(items, head="h3"):
    """items: (title, text, side-note)"""
    return "<ul>" + "".join(
        f'<li class="grid gap-2 border-t border-current/25 py-6 md:grid-cols-12 md:gap-8"><{head} class="d3 md:col-span-5">{t}</{head}><div class="md:col-span-7"><p>{d}</p>' + (f'<p class="mt-2 text-sm font-semibold opacity-75">{n}</p>' if n else "") + "</div></li>"
        for t, d, n in items) + "</ul>"

def cta(title, text, buttons, tone="bg-clay text-ivory-light"):
    btns = "".join(f'<a class="btn {"bg-ivory text-ink hover:bg-ink hover:text-ivory" if i == 0 else "btn-line"}" href="{{R}}{h}">{t} {ARROW}</a>' for i, (t, h) in enumerate(buttons))
    return f'<section class="on-dark {tone}"><div class="wrap grid gap-8 py-16 lg:grid-cols-12 lg:items-end lg:py-20"><div class="lg:col-span-7"><h2 class="d2 max-w-[18ch]">{title}</h2><p class="mt-5 max-w-[54ch]">{text}</p></div><div class="flex flex-wrap gap-4 lg:col-span-5 lg:justify-end">{btns}</div></div></section>'

def target(n, text):
    return f'<div class="border-t-2 border-current pt-4"><p class="font-display text-7xl font-light leading-none">{n}</p><p class="mt-3 max-w-[24ch]">{text}</p><p class="mt-3"><span class="status !border-current !text-current">Target, years 1 to 3</span></p></div>'

# ---------------------------------------------------------------- programmes
PROGS = [("left-field-research", "Left Field Research", "Research on contemporary global issues through the Left Field Narrative and decolonial approaches."),
         ("policy-engagement", "Policy Engagement", "Research distilled into briefs, position papers and roundtables for those who decide."),
         ("public-discourse", "Public Discourse", "Webinars, a podcast, commentary and a sustained digital presence."),
         ("capacity-development", "Capacity Development", "Fellowships, mentorship and open resources for the next generation of thinkers."),
         ("global-dialogue", "Global Dialogue", "Partnerships of equals across Africa, Asia, Latin America and the Caribbean.")]

def prog_nav(current):
    lis = "".join(f'<li><a href="{{R}}programmes/{s}.html" class="block whitespace-nowrap border-b-2 py-4 text-sm font-semibold {"border-clay text-clay" if s == current else "border-transparent hover:border-ink"}"' + (' aria-current="page"' if s == current else "") + f'>{n}</a></li>' for s, n, _ in PROGS)
    return f'<nav aria-label="Programmes" class="border-b border-ink/15 bg-ivory-light"><ul class="wrap flex gap-7 overflow-x-auto">{lis}</ul></nav>'

def prog_index_rows():
    return "<ul>" + "".join(f'<li><a class="row-link items-baseline" href="{{R}}programmes/{s}.html"><h3 class="d2 md:col-span-6">{n}</h3><p class="md:col-span-5">{d}</p><span class="hidden justify-self-end md:block">{icon("arrow-right","h-7 w-7")}</span></a></li>' for s, n, d in PROGS) + "</ul>"

def prog(slug, name, desc, content, lede, style):
    trail = [("Programmes", "programmes/index.html"), (name, "")]
    body = mast(trail, name, lede, style) + prog_nav(slug) + content + cta("Work with this programme", "Researchers, institutions, funders and practitioners are invited to get in touch.", [("Contact CeDRAT", "contact/index.html"), ("All programmes", "programmes/index.html")], "bg-forest text-ivory")
    return Page(f"programmes/{slug}.html", name, desc, body)

# ---------------------------------------------------------------- publications
PUBS = [
    ("books", "2024", "Complex Solutions to Local Problems: Constructed Narratives and External Intervention in Somalia’s Crisis", "Jude Cocodia", "Anthem Press", "Book", "https://anthempress.com/politics-and-international-relations/complex-solutions-to-local-problems-pdf"),
    ("books", "2023", "African Security in the Anthropocene", "Hussein Solomon and Jude Cocodia (editors)", "Springer Nature", "Edited volume", "https://www.springer.com/book/9783031251504"),
    ("books", "2021", "Exploring the Confluence Between Terrorism and Identity in Africa", "Jude Cocodia", "Palgrave Macmillan", "", ""),
    ("books", "2018", "Peacekeeping in the African Union: Building Negative Peace", "Jude Cocodia", "Routledge", "Book", "https://www.routledge.com/9781138098923"),
    ("journal-articles", "2023", "Exploring the Interface Between the African State, African Security, and the African Union in the Anthropocene Age", "Jude Cocodia", "The Anthropocene: Politik–Economics–Society–Science", "", ""),
    ("journal-articles", "2022", "Local Women and Building the Peace: Narratives from Africa", "Jude Cocodia", "Insight on Africa, Vol. 15(1)", "Journal article", "https://doi.org/10.1177/09750878221114377"),
    ("journal-articles", "2021", "Rejecting African Solutions to African Problems: The African Union and the Islamic Courts Union in Somalia", "Jude Cocodia", "African Security, Vol. 14(2)", "Journal article", "https://library.au.int/node/878297"),
    ("commentary", "2025", "Why a State of Emergency in Rivers State is a Bad Idea", "Divine Otumbere Weldone", "CDD West Africa", "Commentary", "https://www.cddwestafrica.org/blog/why-a-state-of-emergency-in-rivers-state-is-a-bad-idea/"),
    ("working-papers", "Forthcoming", "CeDRAT Working Paper Series", "CeDRAT", "CeDRAT Press. First issue announced for the last quarter of 2026", "Quarterly series", ""),
    ("policy-briefs", "Forthcoming", "CeDRAT Policy Briefs and Position Papers", "CeDRAT", "Policy Engagement Programme", "Briefs", ""),
]
CATS = [("books", "Books"), ("journal-articles", "Journal Articles"), ("working-papers", "Working Papers"), ("policy-briefs", "Policy Briefs"), ("commentary", "Commentary")]

def pub_row(p, head="h3"):
    cat, year, title, author, venue, kind, url = p
    soon = year == "Forthcoming"
    when = '<span class="status">Forthcoming</span>' if soon else f'<span class="font-display text-3xl font-light">{year}</span>'
    link = f'<a class="link mt-3" href="{url}" rel="noopener">View record<span class="sr-only">: {e(title)}</span> {icon("arrow-up-right","h-4 w-4")}</a>' if url else ""
    return (f'<li data-cat="{cat}" class="grid gap-3 border-t border-ink/25 py-8 md:grid-cols-12 md:gap-8"><div class="md:col-span-2">{when}</div>'
            f'<div class="md:col-span-7"><{head} class="font-display text-2xl leading-snug">{e(title)}</{head}><p class="mt-2">{e(author)}</p><p class="text-ink-soft"><em>{e(venue)}</em></p>{link}</div>'
            f'<p class="text-sm font-semibold text-clay md:col-span-3 md:text-right">{kind}</p></li>')

def pub_browser(cat=None):
    data = [p for p in PUBS if cat is None or p[0] == cat]
    chips = ""
    if cat is None:
        chips = '<div role="group" aria-label="Filter by category" class="flex flex-wrap gap-2">' + "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in [("all", "All")] + CATS) + "</div>"
    return f'''<section class="bg-ivory-light"><div class="wrap py-14 lg:py-20"><h2 class="sr-only">Publication list</h2>
<div class="mb-8 flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between">{chips}
<div class="w-full lg:max-w-sm"><label for="pub-search" class="text-sm font-semibold">Search by title, author, publisher or year</label><input id="pub-search" type="search" class="field" autocomplete="off"></div></div>
<p id="pub-count" role="status" class="pb-3 text-sm text-ink-soft">{len(data)} entries</p>
<ul id="pub-list">{"".join(pub_row(p) for p in data)}</ul><p id="pub-empty" hidden class="border-t border-ink/25 py-10">No entries match. Try a shorter search or another category.</p></div></section>'''

# ---------------------------------------------------------------- people
PEOPLE = [
    ("jude-cocodia", "JC", "Prof. Jude Cocodia", "Director", "Professor of Political Science, Niger Delta University, Nigeria",
     ["Professor Cocodia holds a PhD in International Relations from the University of Nottingham, UK. His research focuses on peace, security and democracy in Africa, with additional expertise in climate politics, African security and Sino-Africa security relations.",
      "He is a MOFA Taiwan Fellow, a Visiting Scholar at the Advanced Research Centre for Humanities and Social Sciences at National Chung Hsing University (Taiwan), a Research Fellow at the University of the Free State (South Africa), a Fellow of the International Peace Research Association, and an Associate Fellow of the Higher Education Academy, UK."],
     ["Peace and security", "African politics", "Climate security", "Sino-Africa relations", "Democracy in Africa"], "Jude Cocodia"),
    ("divine-weldone", "DW", "Divine Otumbere Weldone", "Volunteer and Co-founder", "Political Scientist, Researcher and Policy Consultant, Nigeria",
     ["Divine is a political scientist with a background in research, academic writing and independent policy consultancy. His work focuses on Nigerian democracy, governance and the Niger Delta region. He has produced analytical work on democratic governance, political crises, and the intersection of security and civilian rule in Nigeria.",
      "He has worked with Nigerian non-governmental organisations, providing research support and policy analysis across governance and civic engagement. He has also published policy commentary with the Centre for Democracy and Development, West Africa, including analytical work on the 2025 Rivers State political crisis."],
     ["Nigerian politics", "Democracy", "Niger Delta", "Policy consultancy"], "Weldone"),
    ("oyinmiebi-peter", "OP", "Oyinmiebi Peter", "Volunteer and Co-founder", "Social Innovator and Policy Advocate, Nigeria",
     ["Peter holds a Master’s degree (Distinction) in Development Studies from Niger Delta University (2023) and a First Class degree in Political Science from Federal University Otuoke (2017). He brings over five years of experience working across the teaching, research and development sector with non-governmental organisations and think tanks.",
      "His work focuses on leveraging technology, data and research to address social problems. He works across public accountability, digital education policy, countering disinformation and citizen participation in government, amplifying the voices of individuals and communities for civic impact."],
     ["Digital policy", "Public accountability", "Civic engagement", "Development studies", "Disinformation"], None),
]

def portrait(slug, initials, name, cls=""):
    jpg = ROOT / f"assets/images/{slug}.jpg"
    if jpg.exists():
        return f'<img src="{{R}}assets/images/{slug}.jpg" alt="Portrait of {e(name)}" width="600" height="750" loading="lazy" class="aspect-[4/5] w-full object-cover {cls}">'
    (ROOT / f"assets/images/{slug}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 750"><rect width="600" height="750" fill="#CFC2A6"/><g fill="none" stroke="#14301F" opacity=".22" stroke-width="2">{"".join(f"<circle cx=\'140\' cy=\'600\' r=\'{r}\'/>" for r in range(60,700,55))}</g><text x="300" y="400" text-anchor="middle" font-family="Georgia,serif" font-size="190" fill="#14301F">{initials}</text><text x="300" y="706" text-anchor="middle" font-family="sans-serif" font-size="24" fill="#14301F">Portrait to be supplied</text></svg>')
    return f'<img src="{{R}}assets/images/{slug}.svg" alt="Portrait placeholder for {e(name)}" width="600" height="750" loading="lazy" class="aspect-[4/5] w-full object-cover {cls}">'

# ---------------------------------------------------------------- updates
UPDATES = json.loads((ROOT / "content/updates.json").read_text())

def feed(limit=None):
    lis = ""
    for u in UPDATES[:limit]:
        ext = u["url"].startswith("http")
        href = u["url"] if ext else "{R}" + u["url"]
        lis += f'<li data-type="{u["type"]}" class="border-t border-current/20 py-6"><p class="text-sm opacity-75">{e(u["type"].title())}, {e(u["when"])}</p><a class="mt-1 block font-display text-xl leading-snug hover:underline" href="{href}"' + (' rel="noopener"' if ext else "") + f'>{e(u["title"])}</a><p class="mt-2 max-w-[60ch] opacity-80">{e(u["summary"])}</p></li>'
    lim = f' data-limit="{limit}"' if limit else ""
    return f'<ul id="feed"{lim}>{lis}</ul><p id="feed-note" hidden class="text-sm">Recent social posts could not be loaded. The items above are from the website.</p>'

def embeds():
    boxes = "".join(f'<div data-channel="{n}" class="border-t border-ink/25 py-6"><h3 class="d3">{n}</h3><p class="mt-2 text-ink-soft">CeDRAT’s {n} account has not been connected to this website yet.</p></div>' for n in ["Facebook", "X", "Instagram", "LinkedIn"])
    return f'<div id="social-embeds" class="grid gap-x-10 md:grid-cols-2">{boxes}</div>'

# ================================================================ PAGES
def home():
    rings = "".join(f'<circle cx="360" cy="200" r="{r}"/>' for r in range(70, 640, 52))
    hero = f'''<section class="on-dark relative overflow-hidden bg-forest text-ivory">
<svg aria-hidden="true" class="pointer-events-none absolute -right-24 top-0 h-full w-[70%] opacity-30 lg:opacity-60" viewBox="0 0 600 600" preserveAspectRatio="xMinYMid slice" fill="none" stroke="#D3A15C" stroke-width="1">{rings}<circle cx="360" cy="200" r="38" fill="#9E3D1B" stroke="none"/></svg>
<div class="wrap relative py-16 lg:py-24">
<p class="kicker">An independent, pro-African think tank, founded 2026</p>
<h1 class="d1 mt-6 max-w-[13ch]">The world reads differently <em class="text-ochre">from the margins.</em></h1>
<div class="mt-10 grid gap-8 lg:grid-cols-12 lg:items-end"><p class="lede max-w-[36ch] lg:col-span-6">The Centre for Decolonial Research and Alternative Thought amplifies alternative knowledge systems to improve policy.</p>
<div class="flex flex-wrap gap-4 lg:col-span-6 lg:justify-end"><a class="btn btn-solid on-forest" href="{{R}}programmes/index.html">Explore our programmes {ARROW}</a><a class="btn btn-line bg-forest" href="{{R}}get-involved/partnerships.html">Partner with us</a></div></div></div></section>'''
    approach = f'''<section><div class="wrap band grid gap-10 lg:grid-cols-12">
<div class="lg:col-span-5">{photo("home-scholarship", "Scholars in discussion at an African university", "aspect-[4/5]", "clay", 800, 1000)}</div>
<div class="lg:col-span-6 lg:col-start-7 lg:pt-16"><p class="kicker">The Left Field Narrative</p><h2 class="d2 mt-4">Move the periphery to the centre of inquiry.</h2>
<div class="prose-c mt-8"><p>Significant events appear fundamentally different from the perspective of the periphery. That perspective produces more honest and more useful understandings of how the world works.</p><p>Much of the decolonial scholarship growing in African universities has stayed within specialised academic circles. CeDRAT is designed to carry it into policy, media and public discourse, as a rigorous and evidence-based way of analysing the world.</p></div>
<p class="mt-8">{a("about/why-we-exist.html", "Why we exist")}</p></div></div></section>'''
    progs = f'<section class="bg-ivory-light"><div class="wrap band"><div class="mb-10 flex flex-wrap items-end justify-between gap-4"><h2 class="d2">Five flagship programmes</h2>{a("programmes/index.html", "Programme overview")}</div>{prog_index_rows()}</div></section>'
    picks = [PUBS[0], PUBS[6], PUBS[8]]
    pubs = f'<section><div class="wrap band grid gap-10 lg:grid-cols-12"><div class="lg:col-span-3"><h2 class="d2">Selected work</h2><p class="mt-4 text-ink-soft">Books and articles by CeDRAT scholars, and research still to come from the centre.</p><p class="mt-6">{a("publications/index.html", "All publications")}</p></div><ul class="lg:col-span-9">{"".join(pub_row(p) for p in picks)}</ul></div></section>'
    impact = f'''<section class="on-dark bg-clay text-ivory-light"><div class="wrap band"><div class="grid gap-6 lg:grid-cols-12"><h2 class="d2 lg:col-span-6">What we are working towards</h2><p class="lg:col-span-5 lg:col-start-8">These are goals for CeDRAT’s first three years. They are targets, not results already achieved.</p></div>
<div class="mt-12 grid gap-10 sm:grid-cols-2 lg:grid-cols-4">{target("12+", "working papers published")}{target("20", "early-career fellows in the inaugural cohort")}{target("5", "institutional partnerships across three continents")}{target("15+", "African and international media placements")}</div>
<p class="mt-10">{a("impact/expected-outcomes.html", "See all expected outcomes")}</p></div></section>'''
    people = f'<section class="bg-ivory-dark"><div class="wrap band"><div class="mb-10 flex flex-wrap items-end justify-between gap-4"><h2 class="d2">The people</h2>{a("about/people.html", "Full biographies")}</div><ul class="grid max-w-xs gap-8 sm:max-w-none sm:grid-cols-3 lg:grid-cols-12">' + "".join(
        f'<li class="{"lg:col-span-5" if i == 0 else "lg:col-span-3 sm:pt-12"}"><a class="group block" href="{{R}}about/people.html#{s}">{portrait(s, ini, n)}<h3 class="d3 mt-4 group-hover:underline">{n}</h3><p class="text-ink-soft">{role}</p></a></li>' for i, (s, ini, n, role, *_) in enumerate(PEOPLE)) + "</ul></div></section>"
    news = f'<section><div class="wrap band grid gap-10 lg:grid-cols-12"><div class="lg:col-span-4"><h2 class="d2">Latest from CeDRAT</h2><p class="mt-4 text-ink-soft">Announcements, publications and, once accounts are connected, social posts.</p><p class="mt-6">{a("updates/index.html", "News and updates")}</p></div><div class="lg:col-span-8">{feed(4)}</div></div></section>'
    return Page("index.html", "Home", "CeDRAT is an independent pro-African think tank advancing decolonial research, the Left Field Narrative and alternative knowledge in policy and public discourse.",
                hero + approach + progs + pubs + impact + people + news + cta("The moment for this initiative is now.", "Researchers, policymakers, funders and practitioners all have a place in establishing CeDRAT as a living, working institution.", [("Partner with CeDRAT", "get-involved/partnerships.html"), ("Contact us", "contact/index.html")], "bg-forest text-ivory"))

def about():
    T = ("About", "about/index.html")
    out = []
    links = rows([(a(f"about/{s}.html", n), d + ".", "") for s, n, d in NAV[0][3]], "h2")
    out.append(Page("about/index.html", "About", "About CeDRAT: an independent pro-African think tank founded in May 2026, operating virtually.",
        mast([("About", "")], "An African institution for alternative thought", "Founded in May 2026, CeDRAT is an independent pro-African institution dedicated to advancing the epistemic dimensions of global policy and intellectual discourse.")
        + f'<section><div class="wrap">{photo("about-campus", "An African university campus", "aspect-[21/9] min-h-56", "forest", 1400, 600)}</div></section>'
        + split("At a glance", paras("CeDRAT blends research, policy engagement, media outreach, capacity development and global dialogue into one integrated mission. It operates virtually and is institutionally and intellectually free of governmental, corporate and ideological interests.") + f'<div class="mt-10">{links}</div>')))

    scholars = "<ul>" + "".join(f'<li class="d3 border-t border-ink/25 py-4">{n}</li>' for n in ["Walter Mignolo", "Aníbal Quijano", "Ngugi wa Thiong’o", "Achille Mbembe"]) + "</ul>"
    out.append(Page("about/why-we-exist.html", "Why We Exist", "The epistemic challenge behind CeDRAT and its commitment to the Left Field Narrative.",
        mast([T, ("Why We Exist", "")], "The categories we use carry the fingerprints of power.", "From CeDRAT’s founding statement, 2026.", "forest")
        + split("The problem", paras("The conceptual and strategic tools used to shape global decision-making have been developed predominantly in Euro-American policy institutions, think tanks and universities.", "This arrangement has produced policy frameworks applied repeatedly across the world, yet outcomes consistently fall short of stated objectives, particularly in Africa and the Global South.", "Dominant epistemic frameworks have consistently overlooked the lived experiences of people at the margins."))
        + split("An intellectual lineage", paras("Scholars including those named below have sustained a powerful critique of this arrangement over decades. Knowledge production, they show, is almost always politically charged. Their work also establishes that genuine intellectual liberation requires frameworks grounded in cosmologies and experiences outside the Western tradition.") + f'<div class="mt-8">{scholars}</div>', "bg-ivory-light")
        + split("The gap", paras("This scholarship has grown rapidly in African universities over the last twenty years. It remains largely confined to specialised academic circles, and little of it reaches policy, media or public discourse.", "CeDRAT is designed to close that gap by institutionalising the Left Field Narrative as a rigorous, evidence-based analytical approach."))
        + '<section class="on-dark bg-clay text-ivory-light"><div class="wrap band"><h2 class="kicker !text-ivory-light">The Left Field Narrative</h2><p class="d2 mt-6 max-w-[24ch]">Significant events appear fundamentally different from the perspective of the periphery.</p><p class="mt-8 max-w-[52ch]">That perspective produces more honest and more useful understandings of how the world works.</p><p class="mt-8">' + a("impact/our-approach.html", "How we put it to work") + "</p></div></section>"))

    out.append(Page("about/vision-mission.html", "Vision and Mission", "CeDRAT’s vision, mission and strategic aim.",
        mast([T, ("Vision & Mission", "")], "Where we are heading", "A long-term vision, a core purpose and an institutional goal.", "sand")
        + split("Vision", '<p class="d2">A world where knowledge systems are holistic, and marginalised voices shape the interpretation of global affairs.</p><p class="prose-c mt-8">This requires both contesting epistemic injustice and actively constructing alternative frameworks grounded in the experiences of those at the margins of global power.</p>')
        + split("Mission", '<p class="d3">To equip scholars, policy makers, professionals and citizens with evidence-based research grounded in the Left Field Narrative and decolonial frameworks.</p><p class="prose-c mt-8">CeDRAT bridges the gap between decolonial scholarship and real-world analytical practice, ensuring that alternative thought reaches decision-makers and public discourse.</p>', "bg-ivory-light")
        + '<section class="on-dark bg-forest text-ivory"><div class="wrap band"><h2 class="kicker">Strategic aim</h2><p class="d1 mt-6 max-w-[18ch]">To become the leading African intellectual space for decolonial research and alternative thought.</p></div></section>'))

    vals = [("Epistemic Justice", "Knowledge production is political. CeDRAT understands this and seeks to include the voices, experiences and intellectual traditions of those who have long been excluded from dominant systems of thought. The goal is not simply to add new voices but to transform the foundations of how knowledge is produced."),
            ("Intellectual Rigour", "Alternative interpretations must meet the highest and globally competitive scholarly standards. CeDRAT is therefore deeply rooted in both strong theoretical foundations and evidence-based research methodologies. Rigour is not a concession to mainstream standards. It is the basis on which CeDRAT’s arguments earn the right to be heard."),
            ("Independence", "CeDRAT is intellectually and institutionally independent of governmental, corporate and ideological interests that would taint the integrity of its research and analysis. This independence is structural, protected by the centre’s governance architecture and its funding policies."),
            ("Solidarity", "CeDRAT strives to build a network of partnerships of equals with organisations across the world. It rejects extractive or hierarchical models of intellectual collaboration outright. South-South and North-South partnerships are pursued on terms that respect the autonomy and intellectual contribution of all parties."),
            ("Public Relevance", "CeDRAT is committed to communicating its research and policy insights in an accessible and actionable manner, to inform positive change by policy makers and other stakeholders. Academic quality and public accessibility are treated as complementary, not competing, obligations.")]
    tones = ["bg-ivory", "bg-ivory-light", "on-dark bg-forest text-ivory", "bg-ivory-dark", "bg-ivory"]
    out.append(Page("about/values.html", "Our Values", "Epistemic justice, intellectual rigour, independence, solidarity and public relevance: CeDRAT’s five working commitments.",
        mast([T, ("Our Values", "")], "Five working constraints", "These values are not aspirational statements. They guide daily decisions on what to research, who to work with and how to communicate findings.")
        + "".join(f'<section class="{tones[i]} border-b border-ink/15"><div class="wrap grid gap-6 py-16 lg:grid-cols-12 lg:py-24"><h2 class="d2 {"lg:col-span-5" if i % 2 == 0 else "lg:col-span-5 lg:col-start-2"}">{n}</h2><p class="lede {"lg:col-span-6 lg:col-start-7" if i % 2 == 0 else "lg:col-span-5 lg:col-start-8"}">{d}</p></div></section>' for i, (n, d) in enumerate(vals))))

    bios = ""
    for i, (slug, ini, name, role, aff, bio, tags, key) in enumerate(PEOPLE):
        works = [p for p in PUBS if key and key in p[3]]
        wl = ""
        if works:
            wl = '<h3 class="mt-10 font-sans text-sm font-semibold text-clay">Related publications</h3><ul class="mt-3">' + "".join(
                f'<li class="border-t border-ink/20 py-3"><span class="mr-3 text-sm text-ink-soft">{p[1]}</span>' + (f'<a class="underline underline-offset-4" href="{p[6]}" rel="noopener">{e(p[2])}</a>' if p[6] else e(p[2])) + f' <span class="text-sm text-ink-soft">({e(p[4])})</span></li>' for p in works) + "</ul>"
        bios += f'''<section id="{slug}" class="{"bg-ivory-light" if i % 2 else ""} border-b border-ink/15"><div class="wrap band grid gap-10 lg:grid-cols-12">
<div class="max-w-md lg:col-span-4">{portrait(slug, ini, name)}<h3 class="mt-6 font-sans text-sm font-semibold text-clay">Areas of work</h3><ul class="mt-2">{"".join(f"<li class='border-t border-ink/20 py-2'>{t}</li>" for t in tags)}</ul></div>
<div class="lg:col-span-7 lg:col-start-6"><p class="kicker">{role}</p><h2 class="d2 mt-3">{name}</h2><p class="lede mt-3 italic text-ink-soft">{aff}</p><div class="prose-c mt-8">{"".join(f"<p>{b}</p>" for b in bio)}</div>{wl}</div></div></section>'''
    out.append(Page("about/people.html", "Our People", "CeDRAT’s Director, Prof. Jude Cocodia, and co-founders Divine Otumbere Weldone and Oyinmiebi Peter.",
        mast([T, ("Our People", "")], "Scholars and practitioners", "CeDRAT is led by people committed to advancing alternative thought in research, policy and public discourse across Africa and the wider world.") + bios
        + split("Governance", paras("The centre’s governance structure combines four bodies.") + '<ul class="mt-6">' + "".join(f'<li class="border-t border-ink/25 py-4 font-display text-2xl">{g}</li>' for g in ["Board of Trustees", "Executive Director", "International Advisory Council", "Research Fellows Council"]) + "</ul>")))
    return out

def programmes():
    out = [Page("programmes/index.html", "Programmes", "CeDRAT’s five flagship programmes: research, policy engagement, public discourse, capacity development and global dialogue.",
        mast([("Programmes", "")], "From the academic margins into public life", "Five interlocking programmes, each addressing a distinct part of the mandate to move decolonial thought into policy and public discourse.")
        + f'<section class="bg-ivory-light"><div class="wrap band"><h2 class="sr-only">The programmes</h2>{prog_index_rows()}</div></section>'
        + split("How they are paid for", paras("A diversified funding model supports the programmes, with a clear rule against money that would compromise independence.") + f'<p class="mt-6">{a("programmes/funding-model.html", "Read the funding model")}</p>'))]

    issues = [("Geopolitical conflict", "", ""), ("Governance crises", "", ""), ("Predatory economies", "", ""), ("Media disinformation", "", "")]
    out.append(prog("left-field-research", "Left Field Research", "Innovative research using the Left Field Narrative and decolonial approaches to address contemporary global issues.",
        split("Objective", paras("To carry out innovative research using the Left Field Narrative and decolonial approaches to address contemporary global issues.", "The programme matters because dominant tools have produced policy that repeatedly falls short, particularly in Africa and the Global South.", cls="prose-c lede"))
        + '<section class="on-dark bg-forest-deep text-ivory"><div class="wrap band"><h2 class="kicker">Issues addressed</h2><ul class="mt-8">' + "".join(f'<li class="d2 border-t border-ivory/25 py-5">{t}</li>' for t, _, _ in issues) + "</ul></div></section>"
        + split("Outputs", rows([("Working paper series", "Quarterly papers applying the Left Field Narrative to contemporary global affairs.", "Target: 12+ in years 1 to 3"), ("Flagship research report", "An annual report from the centre.", "Target: 2 reports in years 1 to 3"), ("Journal contributions", "Peer-reviewed articles produced collaboratively with partners across continents.", "")]) + f'<p class="mt-6">{a("publications/working-papers.html", "About the working papers")}</p>'),
        "Research that starts from the periphery and meets the standards required to be heard.", "forest"))

    steps = [("Research", "Analysis from the Left Field Research Programme is the starting point."), ("Distil", "It becomes readily available policy briefs and position papers."), ("Convene", "Roundtables bring government officials, diplomats and civil society leaders around the analysis."), ("Inform", "Scholarship is fused with live decision-making processes.")]
    out.append(prog("policy-engagement", "Policy Engagement", "Policy briefs, position papers and roundtables connecting CeDRAT research to the AU, ECOWAS, parliaments and civil society.",
        split("Objective", paras("To distil research into forms that decision-making bodies can use, and to bring scholarship into live decision-making.", cls="prose-c lede"))
        + '<section class="bg-ivory-dark"><div class="wrap band"><h2 class="d3">From research to decision</h2><ol class="mt-10">' + "".join(f'<li class="grid gap-2 border-t border-ink/30 py-6 md:grid-cols-12" style="padding-left:min({i*4}vw,{i*3}rem)"><h3 class="d2 md:col-span-5">{t}</h3><p class="self-center md:col-span-6">{d}</p></li>' for i, (t, d) in enumerate(steps)) + "</ol></div></section>"
        + split("Who it addresses", rows([("African Union", "A principal audience for briefs and position papers.", ""), ("ECOWAS", "Regional policy engagement in West Africa.", ""), ("National parliaments", "Analysis for legislators.", ""), ("Civil society", "Evidence that organisations can put to use.", "")]) + f'<p class="mt-6">{a("publications/policy-briefs.html", "Policy briefs")}</p>'),
        "Epistemic change needs to reach the rooms where policy is made.", "sand"))

    channels = [("mic", "Podcast", "A monthly series with African academics and practitioners."), ("presentation", "Webinars", "Public and hybrid sessions. Target: 6 in years 1 to 3."), ("newspaper", "Op-eds and commentary", "CeDRAT voices in African and international media. Target: at least 15 placements in three years."), ("globe", "Digital presence", "Sustained presence across multiple platforms, with freely accessible material.")]
    out.append(prog("public-discourse", "Public Discourse", "CeDRAT webinars, podcast, op-eds and digital platforms that take decolonial thought to wider publics.",
        split("Objective", paras("Epistemic transformation requires both elite persuasion and public engagement. This programme drives both.", "It makes decolonial thought available beyond academic circles.", cls="prose-c lede"), extra=f'<div class="mt-8">{photo("discourse-event", "A public intellectual forum with an African audience", "aspect-square", "sand", 700, 700)}</div>')
        + '<section class="on-dark bg-forest text-ivory"><div class="wrap band grid gap-x-16 gap-y-14 md:grid-cols-2"><h2 class="d2 md:col-span-2">Four channels</h2>' + "".join(f'<div class="border-t border-ivory/30 pt-6 {"md:translate-y-10" if i % 2 else ""}">{icon(ic, "h-8 w-8 text-ochre")}<h3 class="d3 mt-4">{t}</h3><p class="mt-2 max-w-[40ch] text-ivory/85">{d}</p></div>' for i, (ic, t, d) in enumerate(channels)) + "</div></section>"
        + split("Follow along", paras("Announcements and publications appear on the updates page. Social channels will join them once connected.") + f'<p class="mt-6">{a("updates/index.html", "News and updates")}</p>'),
        "Scholarship that stays in the seminar room changes little. This programme carries it outward.", "clay"))

    out.append(prog("capacity-development", "Capacity Development", "Fellowships, mentorship and open-access resources for early-career African scholars.",
        split("Objective", paras("To support the next generation of thinkers from the margins, whose ideas are obscured by dominant epistemic traditions.", cls="prose-c lede"))
        + f'<section class="bg-ivory-light"><div class="wrap band grid gap-10 lg:grid-cols-12"><div class="lg:col-span-6">{photo("capacity-mentorship", "Early-career African researchers working with a mentor", "aspect-[5/6]", "forest", 800, 960)}</div><div class="lg:col-span-5 lg:col-start-8"><h2 class="d2 mb-8">Three routes in</h2>' + "".join(f'<div class="border-t border-ink/25 py-6"><h3 class="d3">{t}</h3><p class="mt-2">{d}</p></div>' for t, d in [("Research fellowships", "A competitive scheme for early-career African scholars."), ("Mentorship", "A structured programme pairing emerging researchers with established CeDRAT fellows."), ("Open-access resources", "Material on decolonial methodologies and policy design.")]) + "</div></div></section>"
        + split("Inaugural cohort", '<p class="d2">Applications for the first twenty fellows open in 2027/28.</p>' + f'<p class="mt-8">{a("get-involved/fellowships.html", "Fellowship information")}</p>'),
        "Fellowships, mentorship and open resources for emerging scholars.", "ivory"))

    out.append(prog("global-dialogue", "Global Dialogue", "CeDRAT’s international partnerships, symposia and researcher exchanges across the Global South.",
        split("Objective", paras("To manage CeDRAT’s international partnerships with counterparts who share a commitment to epistemic diversity, and to position the centre as a node in an emerging alternative global knowledge infrastructure.", cls="prose-c lede"))
        + '<section class="on-dark bg-clay text-ivory-light"><div class="wrap band"><h2 class="kicker !text-ivory-light">Where partnership is sought</h2><ul class="mt-8">' + "".join(f'<li class="d1 border-t border-ivory/30 py-4" style="padding-left:{p}">{t}</li>' for t, p in [("Africa", "0"), ("Asia", "18%"), ("Latin America", "6%"), ("The Caribbean", "26%")]) + "</ul></div></section>"
        + split("Activities", rows([("Biennial symposia", "International gatherings held every two years.", ""), ("Collaborative research", "Projects shared with partner institutions.", ""), ("Researcher exchanges", "Movement of researchers between partners.", "")]) + '<p class="mt-6">Targets for years 1 to 3: five institutional partnerships across three continents and one major international virtual conference.</p>'),
        "Partnerships of equals, across Africa and the wider Global South.", "sand"))

    sources = [("Research grants", "From philanthropic foundations that support decolonial agendas."), ("Institutional linkages", "With African universities."), ("Project funding", "For specific programmes."), ("Consulting and advisory fees", "Earned through the centre’s expertise."), ("Event income", "Generated by CeDRAT events.")]
    out.append(Page("programmes/funding-model.html", "Funding Model", "How CeDRAT is funded, and the independence rule that limits what it will accept.",
        mast([("Programmes", "programmes/index.html"), ("Funding Model", "")], "Diversified by design", "CeDRAT pursues several sources of income so that no single interest can direct its research.")
        + split("Sources pursued", "<ol>" + "".join(f'<li class="grid grid-cols-[3rem_1fr] border-t border-ink/25 py-6"><span class="font-display text-2xl text-clay">{i}</span><div><h3 class="d3">{t}</h3><p class="mt-1">{d}</p></div></li>' for i, (t, d) in enumerate(sources, 1)) + "</ol>", "bg-ivory-light")
        + '<section class="on-dark bg-forest text-ivory"><div class="wrap band"><h2 class="kicker">The line we hold</h2><p class="d2 mt-6 max-w-[28ch]">The centre does not accept funding from individuals or organisations whose political, corporate or ideologically driven interests would undermine the independence of its research and analysis.</p></div></section>'
        + cta("Fund independent African research", "Foundations that support decolonial agendas and epistemic diversity are invited to start a conversation.", [("Funding enquiry", "contact/index.html?type=funding")])))
    return out

def publications():
    T = ("Publications", "publications/index.html")
    note = '<p class="border-b border-ink/15 bg-ivory-dark"><span class="wrap block py-4 text-[.95rem]">Books, articles and commentary listed here are by CeDRAT’s scholars and predate or sit outside the centre’s own series. CeDRAT’s own research outputs are forthcoming.</span></p>'
    def page(slug, name, h1, lede, desc, extra=""):
        return Page(f"publications/{slug}.html", name, desc, mast([T, (name, "")], h1, lede, "sand") + note + pub_browser(slug) + extra)
    out = [Page("publications/index.html", "Publications", "Books, journal articles and commentary by CeDRAT scholars, plus forthcoming CeDRAT working papers and policy briefs.",
        mast([("Publications", "")], "Scholarship, in print and to come", "Work that informs CeDRAT’s intellectual orientation, showing what decolonial and critical frameworks bring to peace, governance, democracy and global security.", "forest") + note + pub_browser())]
    out.append(page("books", "Books", "Books", "Authored and edited volumes by the Director.", "Books and edited volumes by Prof. Jude Cocodia."))
    out.append(page("journal-articles", "Journal Articles", "Journal articles", "Selected scholarly writing on African security, peacebuilding and the African Union.", "Selected articles by Prof. Jude Cocodia on African security, peacebuilding and the African Union."))
    out.append(page("working-papers", "Working Papers", "Working papers", "The series is forthcoming. No CeDRAT working paper is listed as published yet.", "The forthcoming quarterly CeDRAT Working Paper Series.",
        split("What to expect", rows([("Quarterly series", "Applies the Left Field Narrative to contemporary global affairs, through the Left Field Research Programme.", "First issue announced for the last quarter of 2026"), ("Annual flagship report", "The centre’s main research report, also forthcoming.", "")]) + f'<p class="mt-6">{a("contact/index.html?type=research", "Ask about contributing or receiving papers")}</p>')))
    out.append(page("policy-briefs", "Policy Briefs", "Policy briefs", "Briefs and position papers are forthcoming. None has been published yet.", "Forthcoming CeDRAT policy briefs and position papers.",
        split("Purpose", paras("CeDRAT will distil research into readily available briefs and position papers for bodies including the African Union, ECOWAS, national parliaments and civil society organisations.", "The centre announced that its research outputs would be published from late 2026.") + f'<p class="mt-6">{a("programmes/policy-engagement.html", "The Policy Engagement programme")}</p>')))
    return out

AUDIENCES = [("African Academics and Researchers", "A supporting intellectual community and institutional home for scholars across disciplines who share a commitment to epistemic diversity and decolonial inquiry.", "get-involved/partnerships.html", "Research partnership"),
             ("Policymakers", "Evidence-based, alternative analytical tools for designing and implementing policies that genuinely leave no one behind, at national, regional and international levels.", "programmes/policy-engagement.html", "Policy engagement"),
             ("Civil Society Organisations", "Research that strengthens advocacy for African agency and Global South interests in regional and international forums, including African Union and United Nations bodies.", "contact/index.html?type=civil", "Get in touch"),
             ("Journalists and Media Practitioners", "A credible source of expert commentary grounded in non-Western perspectives on global and continental affairs.", "get-involved/media-enquiries.html", "Media enquiries"),
             ("The Wider Public", "Accessible translations of CeDRAT scholarship through podcasts, op-eds and a freely accessible digital platform.", "programmes/public-discourse.html", "Public discourse")]

def impact():
    T = ("Impact", "impact/index.html")
    out = [Page("impact/index.html", "Impact", "How CeDRAT intends to make a difference: its approach, audiences and three-year targets.",
        mast([("Impact", "")], "Change in how questions are framed", "CeDRAT is a new institution. This section sets out how it intends to work, for whom, and what it aims to achieve.")
        + split("Explore", rows([(a(f"impact/{s}.html", n), d + ".", "") for s, n, d in NAV[3][3]])))]
    out.append(Page("impact/our-approach.html", "Our Approach", "CeDRAT’s approach: the Left Field Narrative, rigorous evidence, and movement from research to policy and public life.",
        mast([T, ("Our Approach", "")], "Start at the periphery", "The Left Field Narrative is CeDRAT’s analytical approach: rigorous, evidence-based and grounded in experiences outside the dominant centre.", "forest")
        + split("Three moves", "".join(f'<div class="border-t border-ink/25 py-8"><h3 class="d2">{t}</h3><p class="prose-c mt-4">{d}</p></div>' for t, d in [("Reframe", "Ask how an event looks from the periphery, and let that view question the categories usually applied to it."), ("Substantiate", "Root alternative interpretations in strong theory and evidence that meets globally competitive scholarly standards."), ("Carry it outward", "Take findings to decision-makers, media and publics in accessible and actionable form.")]))
        + split("Working conditions", paras("The approach depends on independence from governmental, corporate and ideological interests, and on partnerships of equals.") + f'<p class="mt-6">{a("about/values.html", "Our five values")}</p>', "bg-ivory-light")))
    out.append(Page("impact/target-audiences.html", "Target Audiences", "Who CeDRAT serves: academics, policymakers, civil society, journalists and the wider public.",
        mast([T, ("Target Audiences", "")], "Who the work is for", "Five audiences, and what CeDRAT aims to offer each of them.", "sand")
        + '<section><div class="wrap band">' + "".join(f'<div class="grid gap-4 border-t border-ink/30 py-10 lg:grid-cols-12"><h2 class="d2 lg:col-span-5">{n}</h2><div class="lg:col-span-6 lg:col-start-7"><p class="lede">{d}</p><p class="mt-5">{a(h, l)}</p></div></div>' for n, d, h, l in AUDIENCES) + "</div></section>"))
    goals = [("12+", "working papers published"), ("2", "flagship research reports"), ("6", "public webinars convened"), ("1", "major international virtual conference"), ("5", "institutional partnerships across three continents"), ("20", "early-career fellows in the inaugural cohort"), ("15+", "African and international media placements")]
    out.append(Page("impact/expected-outcomes.html", "Expected Outcomes", "CeDRAT’s targets for years one to three and its longer-term impact goals.",
        mast([T, ("Expected Outcomes", "")], "Targets for years one to three", "Everything on this page is an intention. None of these figures is a result already achieved.", "clay")
        + '<section><div class="wrap band"><h2 class="sr-only">Three-year targets</h2><div class="grid gap-x-10 gap-y-14 sm:grid-cols-2 lg:grid-cols-12">' + "".join(f'<div class="{c}">{target(n, t)}</div>' for (n, t), c in zip(goals, ["lg:col-span-5", "lg:col-span-3", "lg:col-span-4", "lg:col-span-3", "lg:col-span-4", "lg:col-span-5", "lg:col-span-12"])) + "</div></div></section>"
        + split("Longer-term impact", rows([("Policy frameworks", "A measurable shift in the intellectual frameworks informing African policy debates at national and regional levels, evidenced by uptake in policy documents and public discourse.", ""), ("Epistemic solidarity", "Stronger solidarity across the Global South through sustained South-South and North-South research exchange.", ""), ("A body of scholarship", "Growing work that demonstrates the analytical and explanatory power of the Left Field Narrative for understanding a rapidly changing world.", "")]), "bg-ivory-light")))
    return out

def involved():
    T = ("Get Involved", "get-involved/index.html")
    ways = [("Universities and research centres", "Institutional linkages in research.", "get-involved/partnerships.html"), ("Foundations and funders", "Grants that respect the independence rule.", "get-involved/partnerships.html"), ("Policymakers", "Roundtables, briefs and analysis.", "programmes/policy-engagement.html"), ("Civil society organisations", "Research that strengthens advocacy.", "contact/index.html?type=civil"), ("Early-career researchers", "Fellowships and mentorship.", "get-involved/fellowships.html"), ("Journalists", "Expert comment and interviews.", "get-involved/media-enquiries.html")]
    out = [Page("get-involved/index.html", "Get Involved", "Ways for universities, funders, policymakers, civil society, researchers and journalists to engage with CeDRAT.",
        mast([("Get Involved", "")], "There is a place for you in this project", "We invite partners, supporters and fellow travellers to engage with us as we establish CeDRAT as a living, working institution.", "clay")
        + '<section><div class="wrap band"><h2 class="d3 mb-8">Who are you?</h2><ul>' + "".join(f'<li><a class="row-link" href="{{R}}{h}"><h3 class="d3 md:col-span-6">{n}</h3><p class="md:col-span-5">{d}</p><span class="hidden justify-self-end md:block">{ARROW}</span></a></li>' for n, d, h in ways) + "</ul></div></section>")]
    out.append(Page("get-involved/partnerships.html", "Partnerships", "Institutional partnerships with CeDRAT for universities, think tanks, research centres and foundations.",
        mast([T, ("Partnerships", "")], "Partnerships of equals", "CeDRAT rejects extractive or hierarchical models of intellectual collaboration.", "forest")
        + f'<section><div class="wrap pt-16">{photo("partnerships-dialogue", "Researchers from several countries at a roundtable", "aspect-[21/9] min-h-56", "clay", 1400, 600)}</div></section>'
        + split("Research partners", paras("CeDRAT actively seeks institutional linkages with universities, think tanks and research centres in Africa, Asia, Latin America and the Caribbean that share a commitment to epistemic diversity and the decolonial intellectual project.", "Collaboration may include joint research, researcher exchanges, symposia and co-produced journal contributions.") + f'<p class="mt-6">{a("contact/index.html?type=research", "Propose a research partnership")}</p>')
        + split("Funders and foundations", paras("CeDRAT pursues grants from philanthropic foundations that support decolonial agendas and epistemic diversity. It does not accept funding from sources whose interests would compromise the independence of its research and analysis.") + f'<p class="mt-6">{a("contact/index.html?type=funding", "Discuss funding")}</p>', "bg-ivory-light")
        + split("Policy and civil society", paras("Government officials, diplomats and civil society leaders can take part in policy roundtables and draw on CeDRAT’s briefs as they are published.") + f'<p class="mt-6">{a("contact/index.html?type=policy", "Start a policy conversation")}</p>')))
    out.append(Page("get-involved/fellowships.html", "Fellowships", "CeDRAT fellowship applications for the inaugural cohort of twenty fellows open in 2027/28.",
        mast([T, ("Fellowships", "")], "Fellowships for early-career African scholars", "A competitive research fellowship scheme under the Capacity Development Programme.")
        + '<section class="on-dark bg-forest text-ivory"><div class="wrap band grid gap-8 lg:grid-cols-12"><p class="d1 text-ochre lg:col-span-6">2027/28</p><div class="lg:col-span-5 lg:col-start-8"><h2 class="d3">Applications for the inaugural cohort open</h2><p class="mt-4">Twenty fellows are sought for the first cohort. Applications are <strong>not open yet</strong>. Interested candidates should make contact now.</p><p class="mt-6"><a class="btn btn-solid on-forest" href="{R}contact/index.html?type=fellowship">Register your interest ' + ARROW + "</a></p></div></div></section>"
        + split("What the programme offers", rows([("Research fellowship", "A competitive place for early-career African scholars.", ""), ("Mentorship", "Pairing with established CeDRAT fellows.", ""), ("Open resources", "Material on decolonial methodologies and policy design.", "")]))
        + split("Before you write", paras("Selection criteria, dates, duration and any financial support have not yet been announced. When writing, tell us your field, your current position or studies, and the questions you want to work on.") + f'<p class="mt-6">{a("programmes/capacity-development.html", "About Capacity Development")}</p>', "bg-ivory-light")))
    out.append(Page("get-involved/media-enquiries.html", "Media Enquiries", "Journalists can ask CeDRAT scholars for commentary on African governance, security, peace and conflict, and global affairs.",
        mast([T, ("Media Enquiries", "")], "Comment from outside the usual frame", "CeDRAT scholars are available for interviews, briefings and commentary.", "sand")
        + split("Subjects", '<ul>' + "".join(f'<li class="d2 border-t border-ink/25 py-5">{t}</li>' for t in ["African governance", "Security", "Peace and conflict", "Global affairs"]) + "</ul>")
        + split("Reach us", paras("Include your outlet, the subject, the format you need and your deadline.") + f'<ul class="mt-6 space-y-3"><li><a class="link break-all" href="mailto:{EMAIL}?subject=Media%20enquiry">{icon("mail")}{EMAIL}</a></li><li><a class="link" href="tel:{TEL}">{icon("phone")}{PHONE}</a></li></ul><p class="mt-6">{a("about/people.html", "See our scholars’ areas of work")}</p>', "bg-ivory-light")))
    return out

def other():
    cats = [("research", "Research partnership"), ("funding", "Funding and foundations"), ("policy", "Policy engagement"), ("civil", "Civil society"), ("fellowship", "Fellowship interest"), ("media", "Media enquiry"), ("general", "General enquiry")]
    opts = '<option value="">Choose one</option>' + "".join(f'<option data-key="{k}" value="{v}">{v}</option>' for k, v in cats)
    form = f'''<form id="contact-form" class="grid gap-6 sm:grid-cols-2">
<label class="font-semibold">Name<input class="field" name="name" autocomplete="name" required></label>
<label class="font-semibold">Email<input class="field" type="email" name="email" autocomplete="email" required></label>
<label class="font-semibold">Organisation (optional)<input class="field" name="organisation" autocomplete="organization"></label>
<label class="font-semibold">Enquiry type<select class="field" name="category" required>{opts}</select></label>
<label class="font-semibold sm:col-span-2">Message<textarea class="field" name="message" rows="6" required></textarea></label>
<div hidden><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p id="contact-mode" class="text-sm text-ink-soft sm:col-span-2">Online sending is not set up yet. The button opens a draft in your own email app for you to send.</p>
<div class="sm:col-span-2"><button type="submit" class="btn btn-solid">Open email draft {ARROW}</button><p id="contact-status" role="status" class="mt-4 font-semibold"></p></div>
<noscript><p class="sm:col-span-2">Please email {EMAIL} directly.</p></noscript></form>'''
    contact = Page("contact/index.html", "Contact", f"Contact CeDRAT by email at {EMAIL} or by phone on {PHONE}.",
        mast([("Contact", "")], "Write to us", "Researchers, policymakers, funders, practitioners and journalists are all welcome.")
        + f'''<section class="bg-ivory-light"><div class="wrap band grid gap-12 lg:grid-cols-12"><div class="lg:col-span-4"><h2 class="d3">CeDRAT Secretariat</h2>
<dl class="mt-8 space-y-6"><div><dt class="text-sm font-semibold text-clay">Email</dt><dd><a class="link break-all" href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
<div><dt class="text-sm font-semibold text-clay">Phone</dt><dd><a class="link" href="tel:{TEL}">{PHONE}</a></dd></div>
<div><dt class="text-sm font-semibold text-clay">Location</dt><dd>The centre operates virtually.</dd></div></dl></div>
<div class="lg:col-span-7 lg:col-start-6"><h2 class="d3 mb-6">Send an enquiry</h2>{form}</div></div></section>''')
    types = [("all", "All"), ("announcement", "Announcements"), ("publication", "Publications"), ("event", "Events"), ("social", "Social")]
    updates = Page("updates/index.html", "News and Updates", "Announcements, publications, events and social updates from CeDRAT.",
        mast([("News and Updates", "")], "News and updates", "Institutional announcements, publications, events and selected social posts in one place.")
        + f'''<section class="bg-ivory-light"><div class="wrap band grid gap-10 lg:grid-cols-12"><div class="lg:col-span-3"><h2 class="d3">The record so far</h2><p class="mt-3 text-ink-soft">No events have been announced yet.</p></div><div class="lg:col-span-8 lg:col-start-5">{feed()}</div></div></section>'''
        + f'<section><div class="wrap band"><h2 class="d2 mb-8">Social channels</h2>{embeds()}</div></section>')
    nf = Page("404.html", "Page not found", "The page you requested could not be found.",
        f'<section><div class="wrap band"><h1 class="d1">Page not found</h1><p class="lede mt-6">The address may have changed.</p><p class="mt-8">{a("index.html", "Go to the home page")}</p></div></section>')
    return [contact, updates, nf]

def all_pages():
    return [home()] + about() + programmes() + publications() + impact() + involved() + other()
