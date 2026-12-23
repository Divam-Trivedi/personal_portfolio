#!/usr/bin/env python3
"""Static site generator. Reads tools/content.py and poems.json, writes HTML at the repo root.
Run from anywhere:  python3 tools/build.py   |  preview:  python3 -m http.server 8000"""
import json, os, re, sys, glob, datetime, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from content import *

S = SITE
def w(path, text):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
esc = H.escape
alt = lambda c: esc(re.sub("<[^>]+>", "", H.unescape(c)))

_ST = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
_PATHS = {
 "github": ("fill", "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"),
 "linkedin": ("fill", "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"),
 "youtube": ("fill", "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"),
 "doc": ("st", '<path d="M6 2h8l4 4v16H6z"/><path d="M14 2v4h4M9 12h6M9 16h6"/>'),
 "slides": ("st", '<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4"/>'),
 "mail": ("st", '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/>'),
 "ext": ("st", '<path d="M7 17 17 7M8 7h9v9"/>'),
}
def ic(name, cls="ic"):
    k, d = _PATHS[name]
    inner = f'<path d="{d}"/>' if k == "fill" else d
    attrs = 'fill="currentColor"' if k == "fill" else _ST
    return f'<svg class="{cls}" viewBox="0 0 24 24" {attrs} aria-hidden="true" focusable="false">{inner}</svg>'
def icon_for(url):
    u = url.lower()
    if "github.com" in u: return "github"
    if "linkedin.com" in u: return "linkedin"
    if "youtu" in u: return "youtube"
    if "canva.com" in u: return "slides"
    if u.startswith("/docs/") or u.endswith(".pdf") or "drive.google" in u or "digital.wpi.edu" in u: return "doc"
    return "ext"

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

def page(path_url, title, desc, body, current, og_img="/Images/Divam_Trivedi_Portrait.jpg", extra_head=""):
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
<script>if(/(^|\\.)divamtrivedi\\.com$/.test(location.hostname)){{window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{S['ga']}');
var g=document.createElement('script');g.async=true;g.src='https://www.googletagmanager.com/gtag/js?id={S['ga']}';document.head.appendChild(g)}}</script>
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

# ---------------------------------------------------------------- home
BIO = ('I completed my master&#8217;s in robotics at <a href="https://www.wpi.edu">Worcester Polytechnic Institute (WPI)</a>, in the '
       '<a href="https://labs.wpi.edu/hiro">Human-inspired Robotics (HiRo) Lab</a> under <a href="https://www.wpi.edu/people/faculty/zli11">Prof. Jane Li</a>. '
       'Before that I did my undergrad in the Electronics and Communication Engineering (ECE) department at '
       '<a href="https://rvce.edu.in">RV College of Engineering (RVCE)</a>. During that time I interned at <a href="https://www.nokia.com">Nokia</a> and '
       '<a href="https://www.hpe.com">Hewlett Packard Enterprise (HPE)</a>, and did research at the '
       '<a href="https://aero.iisc.ac.in">Artificial Intelligence and Robotics Laboratory (AIRL)</a> at the '
       '<a href="https://iisc.ac.in">Indian Institute of Science (IISc)</a> under '
       '<a href="https://aero.iisc.ac.in/people/suresh-sundaram/">Prof. Suresh Sundaram</a>.')

def exp_rows(group):
    out = ""
    for e in EXPERIENCE:
        if e["group"] != group: continue
        h = esc(e["org"])
        if e.get("page"): h = f'<a href="/projects/{e["page"]}/">{h}<span class="go">→</span></a>'
        if e.get("link"):
            h += f'<a class="exl" href="{e["link"][1]}" aria-label="{e["link"][0]}" title="{e["link"][0]}">{ic(icon_for(e["link"][1]))}</a>'
        out += (f'<div class="row"><div class="w">{e["when"]}<br>{e["where"]}</div><div><h3>{h}<small>{e["role"]}</small></h3>'
                f'<ul>{"".join(f"<li>{p}</li>" for p in e["pts"])}</ul></div></div>')
    return out

def home():
    cases = ""
    for slug, t, d, m, y, img in CASES:
        cases += f'<a class="case" href="/projects/{slug}/"><div class="ph"><img src="{img}" alt="" loading="lazy"></div><h3>{t}</h3><p>{d}</p><div class="m">{m} · {y}</div></a>'
    cases += '<a class="case more" href="#other"><h3>More projects ↓</h3></a>'
    other = ""
    for y, t, d, m, tags, slug in OTHER:
        other += f'<a class="li" href="/projects/{slug}/" data-tags="{tags}"><span class="y">{y}</span><div><h3>{t}</h3><p>{d}</p></div><span class="m">{m}</span></a>'
    svc = "".join(f'<div class="row"><div class="w">{w_}</div><div><h3>{r}{f"<small>{o}</small>" if o else ""}</h3></div></div>' for w_, r, o in SERVICE)
    sk = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in SKILLS.items())
    edu = "".join(f'<div class="row"><div class="w">{w_}</div><div><h3>{s}<small>{d}</small></h3></div></div>' for w_, s, d in EDUCATION)
    docs = "".join(f'<a class="doc" href="{h}"><b>{ic(icon_for(h))}{t}</b><small>{d}</small></a>' for t, d, h in DOCS)
    return f"""
<div class="hero" id="about"><div><img class="me" src="/Images/Divam_Trivedi_Portrait.jpg" alt="Divam Trivedi" width="76" height="76">
<h1 class="name">Divam<br>Trivedi<span class="role">{S['role']}</span></h1>
<p class="lede bio">{BIO}</p><p class="meta">{S['location']} · {S['status']}</p>
<div class="cta"><a class="p" href="/docs/Divam_Trivedi_Research_Portfolio.pdf">Research portfolio (PDF)</a><a href="/docs/Divam_Trivedi_Resume.pdf">Résumé</a><a class="iconbtn" href="{S['github']}" aria-label="GitHub" title="GitHub">{ic("github")}</a><a class="iconbtn" href="{S['linkedin']}" aria-label="LinkedIn" title="LinkedIn">{ic("linkedin")}</a></div></div>
<a class="cut" href="/iona/" aria-label="Explore IONA in 3D" title="Explore IONA in 3D"><img src="/assets/img/iona-photo.png" alt="IONA, the bimanual nursing robot" width="740" height="917"></a></div>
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
<p class="soc"><a href="{S['linkedin']}">{ic("linkedin")}LinkedIn</a><a href="{S['github']}">{ic("github")}GitHub</a></p></div>
<form id="fb" action="{S['formspree']}" method="POST"><p><b style="color:#fff">Feedback or contact</b><br>Feedback, a project, a collaboration, or just a chat.</p>
<fieldset class="who"><legend class="hp">How to send it</legend><label><input type="radio" name="_subject" value="Anonymous message from the site" checked>Anonymous</label><label><input type="radio" id="fbn" name="_subject" value="Message from the site (not anonymous)">With my details</label></fieldset>
<fieldset id="fbw" hidden disabled><label>Name<input type="text" name="name" autocomplete="name" required pattern=".*\\S.*" title="Please enter your name"></label><label>Email (optional)<input type="email" name="email" autocomplete="email"></label></fieldset>
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="hp" for="fbm">Message</label><textarea id="fbm" name="message" placeholder="Your message…" required></textarea><button type="submit">Send anonymously</button><p class="ok" role="status"></p></form></div></div>
"""

# ---------------------------------------------------------------- case studies
def vid(name, cap):
    return (f'<figure class="fig"><video src="/assets/video/{name}.mp4" poster="/assets/video/{name}.jpg" muted loop playsinline controls preload="none" aria-label="{alt(cap)}"></video>'
            f'<figcaption>{cap}</figcaption></figure>')

def block(b):
    k = b[0]
    if k == "video": return vid(b[1], b[2])
    if k == "videos": return '<div class="figs">' + "".join(vid(n, c) for n, c in b[1]) + "</div>"
    if k == "p": return f"<p>{b[1]}</p>"
    if k == "ul": return "<ul>" + "".join(f"<li>{i}</li>" for i in b[1]) + "</ul>"
    if k == "callout": return f'<p class="callout">{b[1]}</p>'
    if k == "iona3d":
        return ('<a class="m3d" href="/iona/"><img src="/assets/img/iona-render.jpg" alt="Render of the IONA robot model" loading="lazy" width="371" height="520">'
                '<div><b>IONA in 3D</b><p>An interactive model of the robot: lift the torso, turn the neck, pose both arms and drag the grippers with live inverse kinematics.</p>'
                '<p class="note">This is a render built from the parts list and my own measurements. It is not the real CAD, and the torso, neck and mounting dimensions are approximate.</p>'
                '<span class="go">Open the model →</span></div></a>')
    if k == "todo": return f'<div class="todo">{b[1]}</div>'
    if k == "fig": return f'<figure class="fig"><img src="{b[1]}" alt="{alt(b[2])}" loading="lazy"><figcaption>{b[2]}</figcaption></figure>'
    if k == "figs":
        n = " three" if len(b[1]) == 3 else ""
        return f'<div class="figs{n}">' + "".join(f'<figure class="fig"><img src="{s}" alt="{alt(c)}" loading="lazy"><figcaption>{c}</figcaption></figure>' for s, c in b[1]) + "</div>"
    if k == "table":
        return ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in b[1]) + "</tr></thead><tbody>" +
                "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table></div>")
    raise ValueError(k)

def case(slug, p):
    facts = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in p["facts"])
    links = ('<div class="links">' + "".join(f'<a href="{u}">{ic(icon_for(u))}{t}</a>' for t, u in p["links"]) + "</div>") if p["links"] else ""
    secs = "".join(f'<section><h2>{h}</h2>{"".join(block(b) for b in bs)}</section>' for h, bs in p["blocks"])
    body = (f'<div class="crumb"><a href="/#projects">← All projects</a></div><div class="page-title"><h1>{p["title"]}</h1><p class="sub">{p["sub"]}</p></div>'
            f'<div class="facts">{facts}</div>{links}<div class="prose">{secs}</div>')
    img = next((s for _, bs in p["blocks"] for b in bs if b[0] in ("fig", "figs") for s in ([b[1]] if b[0] == "fig" else [x[0] for x in b[1]]) if not s.endswith(".svg")), "/Images/Divam_Trivedi_Portrait.jpg")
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
            f'<div class="cr-head"><img src="/Images/pixelated_brains.jpg" alt="Pixelated Brains logo"><a href="{S["instagram"]}"><img class="igi" src="/Images/instagram.svg" alt="" width="18" height="18">@pixelated_brains on Instagram</a></div>'
            f'<div class="toggle" role="tablist"><button type="button" role="tab" data-p="pixels" aria-selected="true">Pixels</button><button type="button" role="tab" data-p="words" aria-selected="false">Words</button></div>'
            f'<section id="pixels" style="padding-top:20px"><div class="masonry">{ph}</div></section><section id="words" style="padding-top:20px" hidden><div class="poems">{pm}</div></section>')
    return page("/creative/", "Creative: photos & poems", "Photography and poems by Divam Trivedi.", body, "/creative/")

def iona():
    body = ('<div class="crumb"><a href="/projects/nursing-robot/">← Master&#8217;s thesis</a></div><div class="page-title"><h1>IONA, in 3D</h1>'
      '<p class="sub">The nursing robot from my thesis, rebuilt from its parts list. Drag the arms, lift the torso, turn the neck.</p>'
      '<p class="disc"><b>A render, not the CAD.</b> This model is assembled from the official Fetch and Kinova models plus my own estimates for the torso, neck and mounts. It does not reflect the actual CAD of the robot.</p></div>'
      '<div class="iona"><div class="vp" id="vp"><div class="ld" id="ld">Loading model… 0%</div>'
      '<div class="views" id="views"><button type="button" data-v="iso">3/4</button><button type="button" data-v="front">Front</button><button type="button" data-v="side">Side</button><button type="button" data-v="top">Top</button></div>'
      '<div class="hud" id="ro"></div><div class="tip" id="tip" hidden></div></div>'
      '<aside class="ctl"><div class="tabs" role="tablist"><button type="button" role="tab" data-t="joints" aria-selected="true">Joints</button><button type="button" role="tab" data-t="poses" aria-selected="false">Poses</button><button type="button" role="tab" data-t="ik" aria-selected="false">Drag to reach</button><button type="button" role="tab" data-t="urdf" aria-selected="false">URDF</button></div>'
      '<div class="tp" id="tab-joints"></div><div class="tp" id="tab-poses" hidden></div>'
      '<div class="tp" id="tab-ik" hidden><p>Drag the gizmo at a gripper and the 7-DoF arm solves inverse kinematics live (damped least squares, joint limits respected).</p>'
      '<label>Arm <select id="arm-sel"><option value="left">Left</option><option value="right">Right</option></select></label> '
      '<label>Gizmo <select id="mode-sel"><option value="translate">Move</option><option value="rotate">Rotate</option></select></label>'
      '<label>Orientation weight <input id="ori-w" type="range" min="0" max="1" step="0.05" value="0.3"></label>'
      '<label class="chk"><input type="checkbox" id="show-tf"> Show coordinate frames</label></div>'
      '<div class="tp" id="tab-urdf" hidden><p>The model is a plain URDF. Edit it and press Apply to rebuild it live.</p><textarea id="urdf-src" spellcheck="false"></textarea>'
      '<div class="ub"><button type="button" id="urdf-apply">Apply</button><button type="button" id="urdf-dl">Download .urdf</button><span id="urdf-msg"></span></div></div>'
      '</aside></div>'
      '<p class="credit">Freight100 base: Fetch Robotics <code>fetch_description</code> (CC BY-NC-SA 4.0). Kinova Gen3 arms and Robotiq 2F-85 gripper: Kinova <code>ros_kortex</code> (BSD). Torso, neck, mounts and cameras are simplified stand-ins built from my estimates of the real dimensions.</p>')
    return page("/iona/", "IONA in 3D", "Interactive 3D model of IONA, the bimanual nursing robot: Freight100 base, lift torso, two Kinova Gen3 arms.", body, "/iona/", extra_head='<link rel="stylesheet" href="/assets/css/iona.css">') .replace('</body>', '<script src="/assets/js/iona.js" defer></script></body>')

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
 "project-av-dashboard": "/projects/einstein-vision/", "project-boundary-detection": "/projects/boundary-detection/", "project-cardlens": "/#projects", "project-cone-calorimeter": "/projects/cone-calorimeter/",
 "project-gesture-robot": "/projects/gestura/", "project-homography": "/projects/autopano/", "project-openmanipulator": "/projects/openmanipulator/", "project-pinn": "/projects/push-dynamics/",
 "project-portfolio": "/#projects", "project-quadruped": "/projects/quadruped/", "projects": "/#projects"}
def redirect(to):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{S["url"]}{to}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>\n'

# ---------------------------------------------------------------- run
w("index.html", page("/", S["name"] + " · " + S["role"], S["desc"], home(), "/"))
for slug, p in PAGES.items(): w(f"projects/{slug}/index.html", case(slug, p))
w("certifications/index.html", certs()); w("creative/index.html", creative()); w("iona/index.html", iona()); w("404.html", notfound())
for old, to in OLD.items(): w(f"Projects_html/{old}.html", redirect(to))
for old, to in {"certificates": "/certifications/", "creativity": "/creative/"}.items(): w(f"{old}.html", redirect(to))
urls = ["/"] + [f"/projects/{s}/" for s in PAGES] + ["/certifications/", "/creative/", "/iona/"]
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{S['url']}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {S['url']}/sitemap.xml\n")
print("built", len(urls), "pages +", len(OLD) + 2, "redirects")
