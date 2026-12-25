"""Build the GeneralPedia static site into ../public.

Content lives in ../content/articles/<slug>.txt (see content/README.md for the format).
Run:  python gp/build.py
Everything Vercel serves comes from public/; nothing else in the repo is published.
"""
import html
import json
import math
import os
import re
import shutil
from datetime import date, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content", "articles")
ASSETS = os.path.join(ROOT, "gp", "assets")
OUT = os.path.join(ROOT, "public")

SITE = "https://www.generalpedia.com"
NAME = "GeneralPedia"
EMAIL = "info.generalpedia1@gmail.com"
TAGLINE = "Clear answers to everyday questions"
SITE_DESC = ("GeneralPedia explains everyday topics in plain English: how-to guides, cars, money basics, "
             "health information from official sources, pets, food, culture and handy converters.")
VERIFY = [
    ('google-site-verification', '6APpFTVn9-gItRmr2Lx5JgMWf2HIUa04_PJzoJPq3R8'),
    ('msvalidate.01', '98533D5A610C8BB068BDE589D75E9C6F'),
    ('wte-site-verification', '6dYhvM10FomDpzzmxHSDl4jUF09eIlFoWunNboaV'),
]

CATS = {
    "how-to": ("How-To", "#2f6fdf", "Practical step-by-step guides for things around the home and everyday life."),
    "automotive": ("Cars", "#c2410c", "Buying, selling and looking after a car, plus plain-English model overviews."),
    "finance": ("Money", "#15803d", "Taxes, credit, insurance and saving explained, with links to the official rules."),
    "health": ("Health", "#be123c", "General health information checked against public health sources. Not medical advice."),
    "lifestyle": ("Home, Food & Pets", "#7c3aed", "Cooking, pets, home care and hobbies."),
    "culture": ("Culture", "#0f766e", "Films, TV, places, events and the meaning behind common words and symbols."),
    "tools": ("Tools & Converters", "#a16207", "Calculators, unit converters and quick reference pages."),
}
CAT_ORDER = ["how-to", "automotive", "finance", "health", "lifestyle", "culture", "tools"]
YMYL = {"health": ("health", "This page is general information, not medical advice. Talk to a doctor, pharmacist or other "
                              "qualified professional about your own situation, and get urgent help for severe or sudden symptoms."),
        "finance": ("money", "This page is general information, not financial, tax or legal advice. Rules change and depend on where "
                             "you live; check the official sources below or speak to a qualified professional before you decide.")}


def esc(s):
    return html.escape(s, quote=True)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fmt_date(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%b %-d, %Y") if os.name != "nt" else \
        datetime.strptime(d, "%Y-%m-%d").strftime("%b %#d, %Y")


# ---------------------------------------------------------------- content
DATES = {}
_dp = os.path.join(ROOT, "content", "published-dates.txt")
if os.path.exists(_dp):
    for _l in open(_dp, encoding="utf-8"):
        _p = _l.split()
        if len(_p) == 2:
            DATES[_p[0]] = _p[1]


def load_articles():
    arts = []
    for f in sorted(os.listdir(CONTENT)):
        if not f.endswith(".txt"):
            continue
        slug = f[:-4]
        raw = open(os.path.join(CONTENT, f), encoding="utf-8").read()
        head, rest = raw.split("\n---\n", 1)
        body, faq = (rest.split("===FAQ===") + [""])[:2]
        meta = {}
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
        faqs, q = [], None
        for line in faq.strip().splitlines():
            if line.startswith("Q: "):
                q = line[3:].strip()
            elif line.startswith("A: ") and q:
                faqs.append((q, line[3:].strip()))
        sources = []
        for item in meta.get("sources", "").split(";;"):
            if "|" in item:
                label, url = item.split("|", 1)
                sources.append((label.strip(), url.strip()))
        if "published" not in meta:
            meta["published"] = DATES.get(slug, "2026-09-14")
        cat = meta["category"]
        assert cat in CATS, (slug, cat)
        desc = meta["desc"]
        assert len(desc) <= 170, (slug, len(desc))
        assert "\u2014" not in body, (slug, "em dash")
        words = len(re.sub(r"<[^>]+>", " ", body).split())
        arts.append({
            "slug": slug, "title": meta["title"], "h1": meta.get("h1", meta["title"]), "desc": desc,
            "excerpt": meta.get("excerpt", desc), "category": cat, "published": meta["published"],
            "updated": meta.get("updated", "2026-12-24"), "body": body.strip(), "faqs": faqs,
            "sources": sources, "words": words, "minutes": max(2, math.ceil(words / 230)),
            "tool": meta.get("tool", ""), "icon": meta.get("icon", ""), "related": [s.strip() for s in meta.get("related", "").split(",") if s.strip()],
        })
    return arts


def add_toc(body):
    toc, used = [], set()
    body = re.sub(r'(<(?:div|aside) class="keyfacts">\s*)<h2>', r'\1<h2 class="kf">', body)

    def rep(m):
        attrs, text = m.group(1), m.group(2)
        if 'class="kf"' in attrs:
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", text).strip()
        hid = slugify(plain)[:60] or "section"
        base, n = hid, 2
        while hid in used:
            hid, n = f"{base}-{n}", n + 1
        used.add(hid)
        toc.append((hid, plain))
        return f'<h2 id="{hid}"{attrs}>{text}</h2>'
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, body, flags=re.S)
    return body, toc


# ---------------------------------------------------------------- layout
def page(path, title, desc, content, *, og_type="website", image=None, schema=None, noindex=False, extra_head=""):
    url = SITE + ("" if path == "/" else path)
    img = image or f"{SITE}/og/default.png"
    meta_verify = "\n".join(f'<meta name="{n}" content="{v}">' for n, v in VERIFY) if path == "/" else ""
    ld = ""
    for s in (schema or []):
        ld += f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n'
    nav = "".join(f'<a href="/category/{c}">{esc(CATS[c][0])}</a>' for c in CAT_ORDER)
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="/feed.xml">
<link rel="stylesheet" href="/assets/style.css?v={STYLE_VER}">
<meta name="theme-color" content="#ffffff">
<meta name="google-adsense-account" content="ca-pub-5220591099681567">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-KTTVWX49PJ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-KTTVWX49PJ');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5220591099681567" crossorigin="anonymous"></script>
{meta_verify}
{extra_head}
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-row"><span>Plain-English guides, checked against official sources</span><nav aria-label="Site"><a href="/about">About</a><a href="/editorial-guidelines">Editorial guidelines</a><a href="/contact">Contact</a></nav></div></div>
<header class="site-header">
  <div class="wrap header-row">
    <a class="logo" href="/" aria-label="{NAME} home"><svg width="40" height="40" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#1d3557"/><text x="16" y="23.5" text-anchor="middle" font-family="Georgia,serif" font-size="22" font-weight="700" fill="#fff">G</text></svg><span class="logo-text"><span>General<b>Pedia</b></span><small>{TAGLINE}</small></span></a>
    <form class="search" action="/search" role="search"><input type="search" name="q" placeholder="Search articles" aria-label="Search GeneralPedia" autocomplete="off"><button type="submit" aria-label="Search"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></form>
  </div>
  <nav class="main-nav" aria-label="Topics"><div class="wrap nav-row"><a href="/">Home</a>{nav}</div></nav>
</header>
<main id="main">
{content}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div><a class="logo logo-sm" href="/"><span>General<b>Pedia</b></span></a><p>{esc(SITE_DESC)}</p></div>
    <div><h2>Topics</h2>{"".join(f'<a href="/category/{c}">{esc(CATS[c][0])}</a>' for c in CAT_ORDER)}</div>
    <div><h2>About</h2><a href="/about">About us</a><a href="/editorial-guidelines">Editorial guidelines</a><a href="/contact">Contact</a><a href="/feed.xml">RSS feed</a></div>
    <div><h2>Legal</h2><a href="/privacy-policy">Privacy policy</a><a href="/terms">Terms of use</a></div>
  </div>
  <div class="wrap footer-bottom">&copy; {date.today().year} {NAME}. Information on this site is general and may not fit your situation.</div>
</footer>
<script src="/assets/site.js?v={STYLE_VER}" defer></script>
</body>
</html>
"""


def thumb(a, cls="thumb", lazy=True):
    lz = 'loading="lazy" ' if lazy else 'fetchpriority="high" '
    return (f'<a class="{cls}" href="/{a["slug"]}" tabindex="-1" aria-hidden="true"><img src="/img/{a["slug"]}-thumb.webp" '
            f'width="640" height="360" alt="{esc(photo_alt(a["slug"], 0, a["h1"]))}" {lz}decoding="async"></a>')


def card(a, small=False):
    cname, color, _ = CATS[a["category"]]
    return (f'<article class="card{" card-sm" if small else ""}">{thumb(a)}<div class="card-body">'
            f'<a class="card-cat" href="/category/{a["category"]}" style="--c:{color}">{esc(cname)}</a>'
            f'<h3><a href="/{a["slug"]}">{esc(a["h1"])}</a></h3>'
            + ("" if small else f'<p>{esc(a["excerpt"])}</p>')
            + f'<div class="card-meta">{fmt_date(a["updated"])} · {a["minutes"]} min read</div></div></article>')


def post_row(a):
    """Classic blog list item: thumbnail left, text right."""
    cname, color, _ = CATS[a["category"]]
    return (f'<article class="post-row">{thumb(a, "row-thumb")}<div class="row-body">'
            f'<a class="card-cat" href="/category/{a["category"]}" style="--c:{color}">{esc(cname)}</a>'
            f'<h2 class="row-title"><a href="/{a["slug"]}">{esc(a["h1"])}</a></h2>'
            f'<div class="card-meta">By {NAME} team · {fmt_date(a["updated"])} · {a["minutes"]} min read</div>'
            f'<p>{esc(a["excerpt"])}</p><a class="read-more" href="/{a["slug"]}">Read more<span class="sr"> about {esc(a["h1"])}</span> &rarr;</a></div></article>')


def sidebar(arts, current=None, toc_html=""):
    latest = sorted(arts, key=lambda x: (x["updated"], x["published"]), reverse=True)
    recent = [x for x in latest if x["slug"] != current][:5]
    rec = "".join(f'<li><a class="mini" href="/{x["slug"]}"><img src="/img/{x["slug"]}-thumb.webp" width="96" height="54" alt="{esc(photo_alt(x["slug"], 0, x["h1"]))}" loading="lazy" decoding="async"><span>{esc(x["h1"])}</span></a></li>' for x in recent)
    cats = "".join(f'<li><a href="/category/{c}">{esc(CATS[c][0])}</a><span>{sum(1 for x in arts if x["category"] == c)}</span></li>' for c in CAT_ORDER)
    return f"""<aside class="sidebar">
  {toc_html}
  <section class="widget"><h2 class="widget-title">Search</h2><form class="search" action="/search" role="search"><input type="search" name="q" placeholder="Search articles" aria-label="Search articles"><button type="submit">Go</button></form></section>
  <section class="widget"><h2 class="widget-title">Recent posts</h2><ul class="mini-list">{rec}</ul></section>
  <section class="widget"><h2 class="widget-title">Categories</h2><ul class="cat-list">{cats}</ul></section>
  <section class="widget widget-about"><h2 class="widget-title">About {NAME}</h2><p>We write plain-English guides to everyday questions and check them against official sources. <a href="/editorial-guidelines">How we work</a>.</p></section>
</aside>"""


FIG_RE = re.compile(r"<!--FIG\s+(\w+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*-->", re.S)


def render_photos(a, body):
    slots = [(1, "a"), (2, "b")]
    figs = []
    for idx, slot in slots:
        src = photo_path(a["slug"], slot)
        if src:
            name = f"{a['slug']}-{slot}.webp"
            dst = os.path.join(OUT, "img", name)
            if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
                shutil.copy(src, dst)
            figs.append(f'<figure class="fig photo"><img src="/img/{name}" width="1200" height="675" loading="lazy" decoding="async" '
                        f'alt="{esc(photo_alt(a["slug"], idx, a["h1"]))}"></figure>')
    n = [0]

    def rep(m):
        n[0] += 1
        return figs[n[0] - 1] if n[0] <= len(figs) else ""
    body = FIG_RE.sub(rep, body)
    rest = figs[n[0]:] if n[0] < len(figs) else []
    if rest:
        heads = [m.start() for m in re.finditer(r"\n<h2>", body)]
        for k, fig in enumerate(rest):
            pos = heads[min(len(heads) - 1, 1 + k * 2)] if heads else len(body)
            body = body[:pos] + "\n" + fig + body[pos:]
            heads = [m.start() for m in re.finditer(r"\n<h2>", body)]
    return body


def render_figures(a, body):
    if photo_path(a["slug"], "a") or photo_path(a["slug"], "b"):
        return render_photos(a, body)
    import images
    color = CATS[a["category"]][1]
    n = [0]

    def rep(m):
        n[0] += 1
        kind, title, data, cap = m.groups()
        name = f"{a['slug']}-fig{n[0]}.webp"
        path = os.path.join(OUT, "img", name)
        sig = "|".join((kind, title, data, color, images.__dict__.get("VERSION", "1")))
        stamp = os.path.join(ROOT, ".cache", name + ".sig")
        if not (os.path.exists(path) and os.path.exists(stamp) and open(stamp, encoding="utf-8").read() == sig):
            images.figure(path, kind, title, data, color)
            open(stamp, "w", encoding="utf-8").write(sig)
        from PIL import Image
        w, h = Image.open(path).size
        return (f'<figure class="fig"><img src="/img/{name}" width="{w}" height="{h}" loading="lazy" decoding="async" '
                f'alt="{esc(title)}: {esc(cap)}"><figcaption>{esc(cap)}</figcaption></figure>')
    return FIG_RE.sub(rep, body)


def photo_path(slug, slot):
    p = os.path.join(ROOT, "gp", "photos", f"{slug}-{slot}.webp")
    return p if os.path.exists(p) else None


def photo_alt(slug, idx, default=""):
    import image_prompts
    try:
        return image_prompts.P[slug][idx][1]
    except (KeyError, IndexError):
        return default


def ensure_featured(a):
    import images
    from PIL import Image
    cname, color, _ = CATS[a["category"]]
    p = os.path.join(OUT, "img", f"{a['slug']}.webp")
    stamp = os.path.join(ROOT, ".cache", a["slug"] + ".sig")
    photo = photo_path(a["slug"], "cover")
    if photo:
        sig = "photo|" + str(os.path.getmtime(photo))
        if not (os.path.exists(p) and os.path.exists(stamp) and open(stamp, encoding="utf-8").read() == sig):
            im = Image.open(photo).convert("RGB")
            shutil.copy(photo, p)
            im.resize((640, 360), Image.LANCZOS).save(os.path.join(OUT, "img", f"{a['slug']}-thumb.webp"), "WEBP", quality=78, method=6)
            im.crop((0, 22, 1200, 652)).save(os.path.join(OUT, "og", f"{a['slug']}.png"), optimize=True)
            open(stamp, "w", encoding="utf-8").write(sig)
        return
    icon = a["icon"] or images.CAT_ICON[a["category"]]
    sig = "|".join((a["h1"], cname, color, icon, getattr(images, "VERSION", "1")))
    if not (os.path.exists(p) and os.path.exists(stamp) and open(stamp, encoding="utf-8").read() == sig):
        images.featured(p, os.path.join(OUT, "og", f"{a['slug']}.png"), os.path.join(OUT, "img", f"{a['slug']}-thumb.webp"),
                        a["h1"], cname, color, icon)
        open(stamp, "w", encoding="utf-8").write(sig)


def org_schema():
    return {"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": SITE + "/",
            "logo": SITE + "/apple-touch-icon.png", "email": EMAIL,
            "publishingPrinciples": SITE + "/editorial-guidelines"}


# ---------------------------------------------------------------- pages
def build_article(a, arts_by_slug, all_arts):
    cname, color, _ = CATS[a["category"]]
    ensure_featured(a)
    body = render_figures(a, a["body"])
    body, toc = add_toc(body)
    toc_box = ""
    if len(toc) >= 3:
        toc_box = ('<details class="toc-box" open><summary>Table of contents</summary><ol>' +
                   "".join(f'<li><a href="#{h}">{esc(t)}</a></li>' for h, t in toc) + "</ol></details>")
        first = body.find('<h2 id="')
        body = body[:first] + toc_box + body[first:] if first >= 0 else toc_box + body
    notice = ""
    if a["category"] in YMYL:
        notice = f'<aside class="notice notice-{YMYL[a["category"]][0]}"><strong>Please note:</strong> {esc(YMYL[a["category"]][1])}</aside>'
    faq_html = ""
    if a["faqs"]:
        faq_html = '<section class="faq"><h2 id="faq">Frequently asked questions</h2>' + "".join(
            f'<details><summary>{esc(q)}</summary><p>{esc(ans)}</p></details>' for q, ans in a["faqs"]) + "</section>"
    src_html = ""
    if a["sources"]:
        src_html = '<section class="sources"><h2 id="sources">Sources and further reading</h2><ul>' + "".join(
            f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(l)}</a></li>' for l, u in a["sources"]) + "</ul></section>"
    rel = [arts_by_slug[s] for s in a["related"] if s in arts_by_slug]
    for x in all_arts:
        if len(rel) >= 3:
            break
        if x["slug"] != a["slug"] and x["category"] == a["category"] and x not in rel:
            rel.append(x)
    for x in all_arts:
        if len(rel) >= 3:
            break
        if x["slug"] != a["slug"] and x not in rel:
            rel.append(x)
    rel_html = '<section class="related"><h2>You may also like</h2><div class="grid grid-3">' + "".join(card(x, True) for x in rel[:3]) + "</div></section>"
    tool_html = ""
    if a["tool"]:
        tool_html = f'<div class="tool" data-tool="{esc(a["tool"])}"></div>'
        body = body.replace("<!--TOOL-->", tool_html) if "<!--TOOL-->" in body else tool_html + body
    published, updated = a["published"], a["updated"]
    url = f"{SITE}/{a['slug']}"
    share = (f'<div class="share"><span>Share:</span>'
             f'<a href="https://www.facebook.com/sharer/sharer.php?u={url}" rel="noopener nofollow" target="_blank">Facebook</a>'
             f'<a href="https://twitter.com/intent/tweet?url={url}" rel="noopener nofollow" target="_blank">X</a>'
             f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={url}" rel="noopener nofollow" target="_blank">LinkedIn</a>'
             f'<a href="mailto:?subject={esc(a["h1"])}&amp;body={url}">Email</a></div>')
    content = f"""<div class="wrap layout">
  <article class="article">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span>&rsaquo;</span> <a href="/category/{a["category"]}">{esc(cname)}</a></nav>
    <a class="card-cat" href="/category/{a["category"]}" style="--c:{color}">{esc(cname)}</a>
    <h1>{esc(a["h1"])}</h1>
    <div class="byline"><span class="avatar" aria-hidden="true">G</span><span>By <a href="/about">{NAME} team</a></span><span>Published <time datetime="{published}">{fmt_date(published)}</time></span><span>Updated <time datetime="{updated}">{fmt_date(updated)}</time></span><span>{a["minutes"]} min read</span></div>
    <figure class="featured"><img src="/img/{a["slug"]}.webp" width="1200" height="675" alt="{esc(photo_alt(a["slug"], 0, a["h1"]) if photo_path(a["slug"], "cover") else a["h1"])}" fetchpriority="high" decoding="async"></figure>
    <p class="dek">{esc(a["excerpt"])}</p>
    {notice}
    <div class="prose">{body}</div>
    {faq_html}
    {src_html}
    {share}
    <section class="author-box"><span class="avatar avatar-lg" aria-hidden="true">G</span><div><h2>About the {NAME} team</h2><p>We are a small editorial team that writes and updates plain-English guides on everyday topics. Facts are checked against official and primary sources listed on each page, and articles are reviewed when rules or products change. <a href="/editorial-guidelines">Read our editorial guidelines</a>.</p></div></section>
    <p class="feedback">Spotted a mistake or something out of date? <a href="/contact">Tell us</a> and we will check it.</p>
    {rel_html}
  </article>
  {sidebar(all_arts, a["slug"])}
</div>"""
    image = f"{SITE}/img/{a['slug']}.webp"
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
         "image": [image, f"{SITE}/og/{a['slug']}.png"], "datePublished": published, "dateModified": updated, "inLanguage": "en",
         "wordCount": a["words"], "articleSection": cname,
         "mainEntityOfPage": url, "author": {"@type": "Organization", "name": f"{NAME} team", "url": SITE + "/about"},
         "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": SITE + "/apple-touch-icon.png"}}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": cname, "item": f"{SITE}/category/{a['category']}"},
            {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]},
    ]
    extra = '<link rel="preload" as="image" href="/img/' + a["slug"] + '.webp">'
    if a["tool"]:
        extra += '<script src="/assets/tools.js?v=' + STYLE_VER + '" defer></script>'
    return page(f"/{a['slug']}", a["title"], a["desc"], content, og_type="article", image=f"{SITE}/og/{a['slug']}.png", schema=schema, extra_head=extra)


def build_home(arts):
    latest = sorted(arts, key=lambda x: (x["updated"], x["published"]), reverse=True)
    top = latest[0]
    cname, color, _ = CATS[top["category"]]
    hero = (f'<article class="hero-post"><a class="hero-img" href="/{top["slug"]}" tabindex="-1" aria-hidden="true"><img src="/img/{top["slug"]}.webp" width="1200" height="675" alt="{esc(photo_alt(top["slug"], 0, top["h1"]))}" fetchpriority="high" decoding="async"></a>'
            f'<div class="hero-body"><a class="card-cat" href="/category/{top["category"]}" style="--c:{color}">{esc(cname)}</a>'
            f'<h2><a href="/{top["slug"]}">{esc(top["h1"])}</a></h2><p>{esc(top["excerpt"])}</p>'
            f'<div class="card-meta">By {NAME} team · {fmt_date(top["updated"])} · {top["minutes"]} min read</div></div></article>')
    picks = "".join(card(x, True) for x in latest[1:4])
    rows = "".join(post_row(x) for x in latest[4:24])
    content = f"""<div class="wrap">
  <h1 class="sr">{NAME}: {TAGLINE}</h1>
  <section class="home-top">{hero}<div class="grid grid-3 picks">{picks}</div></section>
</div>
<div class="wrap layout">
  <div class="main-col">
    <h2 class="section-title">Latest articles</h2>
    {rows}
    <p class="more-cats">More in: {" · ".join(f'<a href="/category/{c}">{esc(CATS[c][0])}</a>' for c in CAT_ORDER)}</p>
  </div>
  {sidebar(arts)}
</div>"""
    schema = [org_schema(), {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/",
                             "potentialAction": {"@type": "SearchAction", "target": SITE + "/search?q={search_term_string}",
                                                 "query-input": "required name=search_term_string"}}]
    for x in latest[:6]:
        ensure_featured(x)
    return page("/", f"{NAME}: {TAGLINE}", SITE_DESC[:155], content, schema=schema,
                extra_head=f'<link rel="preload" as="image" href="/img/{top["slug"]}.webp">')


def build_category(c, arts):
    cname, color, cdesc = CATS[c]
    items = sorted([x for x in arts if x["category"] == c], key=lambda x: (x["updated"], x["h1"]), reverse=True)
    note = f'<aside class="notice notice-{YMYL[c][0]}">{esc(YMYL[c][1])}</aside>' if c in YMYL else ""
    content = f"""<div class="wrap layout">
  <div class="main-col">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span>&rsaquo;</span> {esc(cname)}</nav>
    <header class="cat-head" style="--c:{color}"><h1>{esc(cname)}</h1><p>{esc(cdesc)}</p></header>
    {note}
    {"".join(post_row(x) for x in items)}
  </div>
  {sidebar(arts)}
</div>"""
    desc = f"{cdesc} {len(items)} articles on GeneralPedia."[:155]
    return page(f"/category/{c}", f"{cname} | {NAME}", desc, content,
                schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": cname, "url": f"{SITE}/category/{c}"}])


def build_static(slug, title, desc, inner):
    content = f'<div class="wrap narrow"><article class="prose static"><h1>{esc(title)}</h1>{inner}</article></div>'
    return page(f"/{slug}", f"{title} | {NAME}", desc, content)


def build_search(arts):
    content = """<div class="wrap narrow"><h1>Search</h1>
<form class="search search-lg" action="/search" role="search"><input id="q" type="search" name="q" placeholder="Search GeneralPedia" aria-label="Search GeneralPedia"><button type="submit">Search</button></form>
<div id="results" class="search-results" aria-live="polite"></div></div>"""
    return page("/search", f"Search | {NAME}", "Search GeneralPedia articles.", content, noindex=True)


def build_404():
    content = """<div class="wrap narrow"><h1>Page not found</h1><p>The page you were looking for does not exist or has moved.</p>
<p><a href="/">Go to the home page</a> or search below.</p>
<form class="search search-lg" action="/search" role="search"><input type="search" name="q" placeholder="Search GeneralPedia" aria-label="Search GeneralPedia"><button type="submit">Search</button></form></div>"""
    return page("/404", f"Page not found | {NAME}", "Page not found.", content, noindex=True)


# ---------------------------------------------------------------- feeds etc
def build_sitemap(arts):
    latest = max(x["updated"] for x in arts)
    urls = [("/", latest)] + [(f"/category/{c}", latest) for c in CAT_ORDER] + \
        [(p, "2026-12-24") for p in ["/about", "/editorial-guidelines", "/contact", "/privacy-policy", "/terms"]] + \
        [(f"/{x['slug']}", x["updated"]) for x in arts]
    rows = "".join(f"<url><loc>{SITE}{'' if u == '/' else u}{'/' if u == '/' else ''}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def rfc822(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%a, %d %b %Y 00:00:00 GMT")


def build_feed(arts):
    latest = sorted(arts, key=lambda x: (x["published"], x["updated"]), reverse=True)
    items = "".join(f"""  <item>
    <title>{esc(x['h1'])}</title>
    <link>{SITE}/{x['slug']}</link>
    <guid isPermaLink="true">{SITE}/{x['slug']}</guid>
    <pubDate>{rfc822(x['published'])}</pubDate>
    <category>{esc(CATS[x['category']][0])}</category>
    <description>{esc(x['desc'])}</description>
  </item>
""" for x in latest)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{NAME}</title>
  <link>{SITE}/</link>
  <description>{esc(SITE_DESC)}</description>
  <language>en</language>
  <lastBuildDate>{rfc822(max(x['updated'] for x in arts))}</lastBuildDate>
  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
{items}</channel>
</rss>
"""


def build_llms(arts):
    out = [f"# {NAME}", "", f"> {SITE_DESC}", ""]
    for c in CAT_ORDER:
        out += [f"## {CATS[c][0]}", ""]
        out += [f"- [{x['h1']}]({SITE}/{x['slug']}): {x['desc']}" for x in arts if x["category"] == c]
        out.append("")
    return "\n".join(out)


def og_image(path, title, cat_name, color):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    fpath = "C:/Windows/Fonts/"
    def F(n, s):
        for cand in [os.path.join(fpath, n), "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
            if os.path.exists(cand):
                return ImageFont.truetype(cand, s)
        return ImageFont.load_default()
    rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    d.rectangle([0, 0, 18, H], fill=rgb)
    d.text((90, 80), cat_name.upper(), font=F("segoeuib.ttf", 30), fill=rgb)
    font = F("segoeuib.ttf", 64)
    words, lines, cur = title.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > W - 180:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    if len(lines) > 4:
        font = F("segoeuib.ttf", 52)
        words, lines, cur = title.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) > W - 180:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
    y = 150
    for ln in lines[:5]:
        d.text((90, y), ln, font=font, fill=(23, 32, 42))
        y += int(font.size * 1.22)
    d.line([(90, H - 110), (W - 90, H - 110)], fill=(225, 228, 232), width=2)
    d.text((90, H - 85), "General", font=F("segoeuib.ttf", 34), fill=(29, 53, 87))
    d.text((90 + d.textlength("General", font=F("segoeuib.ttf", 34)), H - 85), "Pedia", font=F("segoeui.ttf", 34), fill=(29, 53, 87))
    d.text((W - 90 - d.textlength("generalpedia.com", font=F("segoeui.ttf", 28)), H - 80), "generalpedia.com", font=F("segoeui.ttf", 28), fill=(110, 118, 129))
    im.save(path, optimize=True)


# ---------------------------------------------------------------- main
STYLE_VER = "1"


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    global STYLE_VER
    import hashlib
    css = open(os.path.join(ASSETS, "style.css"), encoding="utf-8").read()
    STYLE_VER = hashlib.md5((css + open(os.path.join(ASSETS, "site.js"), encoding="utf-8").read() + open(os.path.join(ASSETS, "tools.js"), encoding="utf-8").read()).encode()).hexdigest()[:8]
    arts = load_articles()
    by_slug = {a["slug"]: a for a in arts}
    if os.path.exists(OUT):
        keep_og = os.path.join(OUT, "og")
        for name in os.listdir(OUT):
            if name in ("og", "img"):
                continue
            p = os.path.join(OUT, name)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(os.path.join(OUT, "og"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, ".cache"), exist_ok=True)
    for a in arts:
        ensure_featured(a)
    shutil.copytree(ASSETS, os.path.join(OUT, "assets"), dirs_exist_ok=True)
    for f in ["favicon.ico", "favicon.svg", "favicon.png", "apple-touch-icon.png", "site.webmanifest",
              "wte-verify-6dYhvM10FomDpzzmxHSDl4jUF09eIlFoWunNboaV.txt"]:
        shutil.copy(os.path.join(ROOT, "gp", "brand", f), os.path.join(OUT, f))
    with open(os.path.join(OUT, "ads.txt"), "w", encoding="utf-8") as fh:
        fh.write("google.com, pub-5220591099681567, DIRECT, f08c47fec0942fa0\n")
    for a in arts:
        write(f"{a['slug']}.html", build_article(a, by_slug, arts))
    if not os.path.exists(os.path.join(OUT, "og", "default.png")):
        og_image(os.path.join(OUT, "og", "default.png"), TAGLINE, NAME, "#1d3557")
    write("index.html", build_home(arts))
    for c in CAT_ORDER:
        write(f"category/{c}.html", build_category(c, arts))
    import pages
    for slug, (title, desc, inner) in pages.PAGES.items():
        write(f"{slug}.html", build_static(slug, title, desc, inner))
    write("search.html", build_search(arts))
    write("404.html", build_404())
    write("sitemap.xml", build_sitemap(arts))
    write("feed.xml", build_feed(arts))
    write("llms.txt", build_llms(arts))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/feed.xml\n")
    index = [{"t": a["h1"], "u": "/" + a["slug"], "c": CATS[a["category"]][0], "d": a["desc"]} for a in arts]
    write("assets/search-index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))
    print(f"built {len(arts)} articles into {OUT}")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
