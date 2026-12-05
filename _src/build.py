# -*- coding: utf-8 -*-
"""Build the StyleVault wig-finder site into the repo root.

    python _src/build.py

Pages are written as name.html (Cloudflare Pages serves them without the extension).
Content lives in pages_*.py next to this file. Shared header, footer and head are here.
"""
import os, sys, json, shutil, datetime, html
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
SITE = "https://stylevaultdeals.com"
CHECKED = "5 December 2026"
CHECKED_ISO = "2026-12-05"

NAV = [("/", "Search", "home"), ("/finder", "Wig finder", "finder"), ("/tools/", "Tools", "tools"),
       ("/wigs/", "Prices", "wigs"), ("/guides/", "Guides", "guides"), ("/delivery/", "Delivery & tax", "delivery")]


def head(path, title, desc, schema, noindex=False):
    canon = SITE + path
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schema)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{'noindex' if noindex else 'index, follow, max-image-preview:large'}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="StyleVault">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<meta name="p:domain_verify" content="47c2720237594b2b4a8e6c53308ab8e3">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://ae-hair-search.ohadf1976.workers.dev" crossorigin>
<link rel="preload" as="image" href="/img/logo.webp" type="image/webp">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Source+Sans+3:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/css/site.css?v=5">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-8E4SEVWL56"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-8E4SEVWL56');</script>
{ld}
</head>"""


def header(active):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for h, t, k in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="infobar"><div class="wrap"><span>Live AliExpress wig prices for your country</span><span class="dot" aria-hidden="true">·</span><span class="more">Free delivered-price, cap size and length tools</span></div></div>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="StyleVault wig finder, home"><picture><source srcset="/img/logo.webp" type="image/webp"><img src="/img/logo.png" alt="StyleVault wig finder" width="158" height="60"></picture></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
</div></header>"""


FOOT = f"""<footer class="foot"><div class="wrap cols">
<div><img class="foot-logo" src="/img/logo.png" alt="StyleVault wig finder" width="132" height="50" loading="lazy">A search engine for human hair wigs sold on AliExpress, with tools and plain guides to buying one from abroad. We are not AliExpress and we do not sell wigs.</div>
<div><b>Find</b><a href="/">Search wigs</a><a href="/wigs/">Wig prices by style</a><a href="/finder">Wig finder</a><a href="/tools/">Tools</a></div>
<div><b>Learn</b><a href="/guides/">Guides</a><a href="/delivery/">Delivery, duty and VAT</a><a href="/about">About</a><a href="/privacy">Privacy</a></div>
<div><b>How we earn</b>Product links go straight to AliExpress. If you buy, AliExpress may pay us a commission; your price is the same. Contact: <a href="mailto:hello@stylevaultdeals.com" style="display:inline">hello@stylevaultdeals.com</a></div>
</div></footer>
<script src="/js/site.js?v=5" defer></script>
</body>
</html>"""


def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{h}">{t}</a>' if h else html.escape(t) for t, h in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " › ".join(parts) + "</nav>"


def crumb_ld(items):
    el = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (t, h) in enumerate(items, 2):
        e = {"@type": "ListItem", "position": i, "name": t}
        if h: e["item"] = SITE + h
        el.append(e)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    return "<h2>Questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faq)


def article_ld(path, title, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "dateModified": CHECKED_ISO, "datePublished": CHECKED_ISO, "mainEntityOfPage": SITE + path,
            "author": {"@type": "Organization", "name": "StyleVault", "url": SITE + "/about"},
            "publisher": {"@type": "Organization", "name": "StyleVault", "url": SITE + "/"}}


PAGES = []   # (path, file, html)


def add(path, file, page_id, title, desc, body, schema=(), noindex=False):
    doc = head(path, title, desc, list(schema), noindex) + f'\n<body data-page="{page_id}">\n' + header(page_id.split(":")[0]) + \
        f'\n<main id="main">{body}</main>\n' + FOOT
    PAGES.append((path, file, doc, noindex))


def write_all():
    for path, file, doc, _ in PAGES:
        out = os.path.join(ROOT, file)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(doc)
    os.makedirs(os.path.join(ROOT, "css"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "js"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "site.css"), os.path.join(ROOT, "css", "site.css"))
    shutil.copy(os.path.join(HERE, "site.js"), os.path.join(ROOT, "js", "site.js"))
    urls = [p for p, _, _, ni in PAGES if not ni and p != "/404"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{CHECKED_ISO}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    print(len(PAGES), "pages,", len(urls), "in sitemap")


if __name__ == "__main__":
    import pages_main, pages_guides, pages_delivery, pages_tools, pages_styles
    for m in (pages_main, pages_tools, pages_guides, pages_delivery, pages_styles):
        m.build(sys.modules[__name__])
    write_all()
