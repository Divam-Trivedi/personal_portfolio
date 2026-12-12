#!/usr/bin/env python3
"""Static site generator. Reads tools/content.py and poems.json, writes HTML at the repo root.
Run from anywhere:  python3 tools/build.py   |  preview:  python3 -m http.server 8000"""
import json, os, sys, glob, datetime, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from content import *

S = SITE
def w(path, text):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
esc = H.escape

ARM = """<svg id="arm" viewBox="0 0 400 320" role="img" aria-label="A small mobile robot arm that follows your cursor"><g stroke="#1b2236" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M60 262h280v30H60z" style="fill:var(--paper2)"/><circle cx="100" cy="300" r="14" style="fill:var(--paper)"/><circle cx="300" cy="300" r="14" style="fill:var(--paper)"/><path d="M170 262v-26h60v26" style="fill:var(--paper2)"/><path id="l1" stroke-width="9"/><path id="l2" stroke-width="7"/><path id="g" stroke-width="4"/></g><g fill="#a63a1e" stroke="#1b2236" stroke-width="2"><circle id="j0" r="9"/><circle id="j1" r="7"/><circle id="j2" r="5"/></g><g id="tg" stroke="#a63a1e" stroke-width="2"><path d="M-7 0h14M0 -7v14"/><circle r="10" fill="none" stroke-dasharray="3 3"/></g></svg>"""

NAV = [("Overview", [("about", "About")]),
       ("Work", [("research", "Research"), ("industry", "Industry"), ("projects", "Projects")]),
       ("Background", [("service", "Teaching & leadership"), ("skills", "Skills"), ("education", "Education"), ("recognition", "Publications & awards")]),
       ("Elsewhere", [("documents", "Documents"), ("/certifications/", "Certifications", "↗"), ("/creative/", "Creative: photos & poems", "↗"), ("contact", "Contact")])]

def rail(current):
    out = f'<aside class="rail" aria-label="Site navigation"><a class="id" href="/">{S["name"]}<small>{S["role"]}</small></a>'
    for h, items in NAV:
        out += f'<div class="grp"><h6>{h}</h6>'
        for it in items:
            k, t = it[0], it[1]; x = f'<span class="x">{it[2]}</span>' if len(it) > 2 else ""
            if k.startswith("/"):
                on = " on" if current == k else ""
                out += f'<a class="l{on}" href="{k}"{" aria-current=page" if on else ""}>{t}{x}</a>'
            else:
                href = f"#{k}" if current == "/" else f"/#{k}"
                out += f'<a class="l" href="{href}" data-sec="{k}">{t}</a>'
        out += "</div>"
    return out + f'<a class="mail" href="mailto:{S["email"]}">Email me</a></aside>'

def page(path_url, title, desc, body, current, og_img="/Images/Profile_Image.png", extra_head=""):
    t = title if title.startswith(S["name"]) else f"{title} · {S['name']}"
    canon = S["url"] + path_url
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(t)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{S['url']}{og_img}">
<meta name="theme-color" content="#f6f5f1">
<link rel="icon" href="/Images/logo_dt.svg">
<link rel="stylesheet" href="/assets/css/site.css">{extra_head}
<script async src="https://www.googletagmanager.com/gtag/js?id={S['ga']}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{S['ga']}');</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="layout">{rail(current)}
<main id="main">
{body}
<footer class="foot">© {datetime.date.today().year} Divam Trivedi · Boston, MA</footer>
</main></div>
<script src="/assets/js/site.js" defer></script>
</body></html>
"""

def link_or_text(label, url): return f'<a class="tag" href="{url}">{label}</a>'

# ---------------------------------------------------------------- home
def exp_rows(group):
    out = ""
    for e in EXPERIENCE:
        if e["group"] != group: continue
        tag = ""
        h = esc(e["org"])
        if e.get("page"): h = f'<a href="/projects/{e["page"]}/">{h}</a>'; tag = f'<a class="tag" href="/projects/{e["page"]}/">Case study</a>'
        if e.get("link"): tag += f'<a class="tag b" href="{e["link"][1]}">{e["link"][0]}</a>'
        out += (f'<div class="row"><div class="w">{e["when"]}<br>{e["where"]}</div><div><h3>{h}{tag}<small>{e["role"]}</small></h3>'
                f'<ul>{"".join(f"<li>{p}</li>" for p in e["pts"])}</ul></div></div>')
    return out

def home():
    cases = ""
    for slug, t, d, m, y, img in CASES:
        href = f"/projects/{slug}/" if slug else CASE_HREF_EXTERNAL[t]
        ph = f'<img src="{img}" alt="" loading="lazy">' if img else ""
        cases += f'<a class="case" href="{href}"><div class="ph">{ph}</div><h3>{t}</h3><p>{d}</p><div class="m">{m} · {y}</div></a>'
    cases += '<a class="case more" href="#other"><h3>More projects ↓</h3></a>'
    other = ""
    for y, t, d, m, tags, link in OTHER:
        tag_a = f'<a class="li" href="{link}" data-tags="{tags}">' if link else f'<div class="li" data-tags="{tags}">'
        other += f'{tag_a}<span class="y">{y}</span><div><h3>{t}</h3><p>{d}</p></div><span class="m">{m}</span>{"</a>" if link else "</div>"}'
    svc = "".join(f'<div class="row"><div class="w">{w_}</div><div><h3>{r}<span class="tag b">{k}</span>{f"<small>{o}</small>" if o else ""}</h3></div></div>' for w_, r, o, k in SERVICE)
    sk = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in SKILLS.items())
    edu = "".join(f'<div class="row"><div class="w">{w_}</div><div><h3>{s}<small>{d}</small></h3></div></div>' for w_, s, d in EDUCATION)
    docs = "".join(f'<a class="doc" href="{h}"><b>{t} ↗</b><small>{d}</small></a>' for t, d, h in DOCS)
    return f"""
<div class="hero" id="about"><div><img class="me" src="/Images/Profile_Image.png" alt="Divam Trivedi" width="76" height="76">
<h1>{S['name']}.<br><em>{S['role']}</em> for robots that see, think and act.</h1>
<p class="lede">{S['summary']}</p><p class="meta">{S['location']} · {S['status']}</p>
<div class="cta"><a class="p" href="/docs/Divam_Trivedi_Research_Portfolio.pdf">Research portfolio (PDF)</a><a href="/docs/Divam_Trivedi_Resume.pdf">Résumé</a><a href="{S['github']}">GitHub</a><a href="{S['linkedin']}">LinkedIn</a></div></div>
<figure class="plate">{ARM}<figcaption>Fig. 1 · Move your cursor over the page.</figcaption></figure></div>
<div class="next"><b>Research direction</b><h3>{NEXT['title']}</h3><p>{NEXT['body']}</p></div>
<div class="stats">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in STATS)}</div>
<section id="research"><h2>Research</h2>{exp_rows('research')}</section>
<section id="industry"><h2>Industry</h2>{exp_rows('industry')}</section>
<section id="projects"><h2>Projects</h2><div class="cases">{cases}</div>
<div class="filters" id="other" role="group" aria-label="Filter more projects"><span>More projects:</span>{"".join(f'<button type="button" data-t="{t}" aria-pressed="{str(t == "all").lower()}">{t.capitalize() if t != "ml" else "ML"}</button>' for t in ["all", "robotics", "perception", "ml", "systems"])}</div>
{other}</section>
<section id="service"><h2>Teaching &amp; leadership</h2>{svc}</section>
<section id="skills"><h2>Skills</h2><dl class="sk">{sk}</dl></section>
<section id="education"><h2>Education</h2>{edu}</section>
<section id="recognition"><h2>Publications &amp; awards</h2>
<div class="row"><div class="w">Publication</div><div><ul style="margin:0">{"".join(f"<li>{p}</li>" for p in PUBS)}</ul></div></div>
<div class="row"><div class="w">Recognition</div><div><ul style="margin:0">{"".join(f"<li>{p}</li>" for p in AWARDS)}</ul></div></div></section>
<section id="documents"><h2>Documents</h2><div class="docs">{docs}</div></section>
<div class="contact" id="contact"><h2>Contact</h2><div class="cols">
<div><p>Open to robotics roles and collaborations. A plain email is the fastest way to reach me.</p><a class="big" href="mailto:{S['email']}">{S['email']}</a>
<p style="margin-top:14px"><a href="{S['linkedin']}">LinkedIn</a> · <a href="{S['github']}">GitHub</a></p></div>
<form id="fb" action="{S['formspree']}" method="POST"><p><b style="color:#fff">Anonymous feedback</b><br>About this site or my work. No name or email needed.</p>
<input type="hidden" name="_subject" value="Anonymous site feedback"><input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="hp" for="fbm">Feedback</label><textarea id="fbm" name="message" placeholder="Your feedback…" required></textarea><button type="submit">Send anonymously</button></form></div></div>
"""

# ---------------------------------------------------------------- case studies
def block(b):
    k = b[0]
    if k == "p": return f"<p>{b[1]}</p>"
    if k == "ul": return "<ul>" + "".join(f"<li>{i}</li>" for i in b[1]) + "</ul>"
    if k == "callout": return f'<p class="callout">{b[1]}</p>'
    if k == "todo": return f'<div class="todo">{b[1]}</div>'
    if k == "fig": return f'<figure class="fig"><img src="{b[1]}" alt="{esc(b[2])}" loading="lazy"><figcaption>{b[2]}</figcaption></figure>'
    if k == "figs":
        n = " three" if len(b[1]) == 3 else ""
        return f'<div class="figs{n}">' + "".join(f'<figure class="fig"><img src="{s}" alt="{esc(c)}" loading="lazy"><figcaption>{c}</figcaption></figure>' for s, c in b[1]) + "</div>"
    if k == "table":
        return ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in b[1]) + "</tr></thead><tbody>" +
                "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table></div>")
    raise ValueError(k)

def case(slug, p):
    facts = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in p["facts"])
    links = ('<div class="links">' + "".join(f'<a href="{u}">{t} ↗</a>' for t, u in p["links"]) + "</div>") if p["links"] else ""
    secs = "".join(f'<section><h2>{h}</h2>{"".join(block(b) for b in bs)}</section>' for h, bs in p["blocks"])
    body = (f'<div class="crumb"><a href="/#projects">← All projects</a></div><div class="page-title"><h1>{p["title"]}</h1><p class="sub">{p["sub"]}</p></div>'
            f'<div class="facts">{facts}</div>{links}<div class="prose">{secs}</div>')
    img = next((s for _, bs in p["blocks"] for b in bs if b[0] in ("fig", "figs") for s in ([b[1]] if b[0] == "fig" else [x[0] for x in b[1]])), "/Images/Profile_Image.png")
    return page(f"/projects/{slug}/", p["title"], p["desc"], body, "", og_img=img)

# ---------------------------------------------------------------- certifications, creative, 404
def certs():
    out = ""
    for cat, items in CERTS:
        cards = ""
        for f, t, iss, d in items:
            ext = "png" if f == "iitk-logo" else "jpg"
            cls = " logo" if f == "iitk-logo" else ""
            href = f"/assets/img/certs/{f}.{ext}"
            cards += f'<a class="cert{cls}" href="{href}"><img src="{href}" alt="{esc(t)} certificate" loading="lazy"><h3>{t}</h3><p>{iss} · {d}</p></a>'
        out += f'<section><h2>{cat}</h2><div class="cgrid">{cards}</div></section>'
    body = f'<div class="crumb"><a href="/">← Home</a></div><div class="page-title"><h1>Certifications</h1><p class="sub">Courses and credentials. Click any card for the full certificate.</p></div>{out}'
    return page("/certifications/", "Certifications", "Cloud, machine learning and programming certifications.", body, "/certifications/")

def creative():
    photos = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "Photos", "*.jpg")))
    poems = json.load(open(os.path.join(ROOT, "poems.json"), encoding="utf-8"))
    ph = "".join(f'<img src="/Photos/{n}" alt="Photograph by Divam Trivedi" loading="lazy">' for n in photos)
    pm = "".join(f'<div class="poem">{"<h3>"+esc(x["title"])+"</h3>" if x.get("title") else ""}{esc(x["text"]).replace(chr(10), "<br>")}</div>' for x in poems)
    body = (f'<div class="crumb"><a href="/">← Home</a></div><div class="page-title"><h1>Through my lens, through my lines</h1><p class="sub">Photographs for the eyes, poems for the heart.</p></div>'
            f'<div class="cr-head"><img src="/Images/pixelated_brains.jpg" alt="Pixelated Brains logo"><a href="{S["instagram"]}">@pixelated_brains on Instagram ↗</a></div>'
            f'<div class="toggle" role="tablist"><button type="button" role="tab" data-p="pixels" aria-selected="true">Pixels</button><button type="button" role="tab" data-p="words" aria-selected="false">Words</button></div>'
            f'<section id="pixels" style="padding-top:20px"><div class="masonry">{ph}</div></section><section id="words" style="padding-top:20px" hidden><div class="poems">{pm}</div></section>')
    return page("/creative/", "Creative: photos & poems", "Photography and poems by Divam Trivedi.", body, "/creative/")

def notfound():
    body = f"""<div class="lost"><div class="sheet">{ARM.replace('id="arm"', 'id="arm"')}
<div class="n">404</div><h1>Lost your way?</h1><p>That page doesn't exist, or it moved. The robot is looking too, but it's faster to head back.</p>
<div class="cta"><a class="p" href="/">Take me home</a><a href="/#projects">Browse projects</a></div>
<p class="mini"><a href="/#research">Research</a> · <a href="/certifications/">Certifications</a> · <a href="/creative/">Creative</a> · <a href="mailto:{S['email']}">Report a broken link</a></p></div></div>"""
    t = page("/404.html", "Page not found", "Page not found.", "", "")
    # 404 is served from any path and has no side rail
    head, _ = t.split('<a class="skip"', 1)
    return (head + f'<div class="lostwrap">{body}</div><script src="/assets/js/site.js" defer></script></body></html>\n').replace('<meta property="og:url"', '<meta name="robots" content="noindex"><meta property="og:url"')

# ---------------------------------------------------------------- redirects for old URLs
OLD = {  # old project page -> new location
 "project-nursing-robot": "/projects/nursing-robot/", "project-thesis-ms": "/projects/nursing-robot/", "project-pose-estimation": "/projects/nursing-robot/",
 "project-vio": "/projects/vio/", "project-act": "/projects/act-imitation/", "project-rl-ur10": "/projects/act-imitation/", "project-crazyflie": "/projects/crazyflie/",
 "project-av-dashboard": "/#projects", "project-boundary-detection": "/#projects", "project-cardlens": "/#projects", "project-cone-calorimeter": "/#projects",
 "project-gesture-robot": "/#projects", "project-homography": "/#projects", "project-openmanipulator": "/#projects", "project-pinn": "/#projects",
 "project-portfolio": "/#projects", "project-quadruped": "/#projects", "projects": "/#projects"}
def redirect(to):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{S["url"]}{to}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>\n'

# ---------------------------------------------------------------- run
w("index.html", page("/", S["name"] + " · " + S["role"], S["desc"], home(), "/"))
for slug, p in PAGES.items(): w(f"projects/{slug}/index.html", case(slug, p))
w("certifications/index.html", certs()); w("creative/index.html", creative()); w("404.html", notfound())
for old, to in OLD.items(): w(f"Projects_html/{old}.html", redirect(to))
for old, to in {"certificates": "/certifications/", "creativity": "/creative/"}.items(): w(f"{old}.html", redirect(to))
urls = ["/"] + [f"/projects/{s}/" for s in PAGES] + ["/certifications/", "/creative/"]
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{S['url']}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {S['url']}/sitemap.xml\n")
print("built", len(urls), "pages +", len(OLD) + 2, "redirects")
