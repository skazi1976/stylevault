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
       ("/wigs/", "Prices", "wigs"), ("/guides/", "Guides", "guides"), ("/hair-loss/", "Hair loss", "hl"),
       ("/delivery/", "Delivery & tax", "delivery")]


# Other languages (2026-12-05): the chrome around a page. English keeps the strings in the templates below.
UI = {
    "de": dict(skip="Zum Inhalt springen", info1="AliExpress-Perückenpreise live für Ihr Land", info2="Kostenlose Rechner für Endpreis, Kopfumfang und Länge",
               nav=[("/", "Suche"), ("/wigs/", "Preise"), ("/de/haarausfall/", "Haarausfall-Ratgeber"), ("/delivery/", "Zoll & Steuern")], home="Start",
               questions="Häufige Fragen", updated="Aktualisiert", menu="Menü",
               about="Eine Suchmaschine für Echthaarperücken auf AliExpress, mit Rechnern und verständlichen Ratgebern. Wir sind nicht AliExpress und verkaufen keine Perücken.",
               earn="Produktlinks führen direkt zu AliExpress. Wenn Sie kaufen, zahlt AliExpress uns eventuell eine Provision; Ihr Preis bleibt gleich."),
    "fr": dict(skip="Aller au contenu", info1="Prix des perruques AliExpress en direct pour votre pays", info2="Outils gratuits : prix livré, tour de tête, longueur",
               nav=[("/", "Recherche"), ("/wigs/", "Prix"), ("/fr/chute-cheveux/", "Guides chute de cheveux"), ("/delivery/", "Douane et TVA")], home="Accueil",
               questions="Questions fréquentes", updated="Mis à jour le", menu="Menu",
               about="Un moteur de recherche de perruques en cheveux humains vendues sur AliExpress, avec des outils et des guides clairs. Nous ne sommes pas AliExpress et nous ne vendons pas de perruques.",
               earn="Les liens produits mènent directement à AliExpress. Si vous achetez, AliExpress peut nous verser une commission ; votre prix ne change pas."),
    "es": dict(skip="Ir al contenido", info1="Precios de pelucas de AliExpress en directo para tu país", info2="Herramientas gratis: precio final, talla de gorro y largo",
               nav=[("/", "Buscar"), ("/wigs/", "Precios"), ("/es/caida-cabello/", "Guías de caída del cabello"), ("/delivery/", "Aduanas e IVA")], home="Inicio",
               questions="Preguntas frecuentes", updated="Actualizado el", menu="Menú",
               about="Un buscador de pelucas de cabello humano que se venden en AliExpress, con herramientas y guías claras. No somos AliExpress y no vendemos pelucas.",
               earn="Los enlaces de productos llevan directamente a AliExpress. Si compras, AliExpress puede pagarnos una comisión; tu precio es el mismo."),
    "pt": dict(skip="Ir para o conteúdo", info1="Preços de perucas do AliExpress ao vivo para o seu país", info2="Ferramentas grátis: preço final, tamanho da touca e comprimento",
               nav=[("/", "Buscar"), ("/wigs/", "Preços"), ("/pt/queda-de-cabelo/", "Guias de queda de cabelo"), ("/delivery/", "Impostos")], home="Início",
               questions="Perguntas frequentes", updated="Atualizado em", menu="Menu",
               about="Um buscador de perucas de cabelo humano vendidas no AliExpress, com ferramentas e guias claros. Não somos o AliExpress e não vendemos perucas.",
               earn="Os links de produtos levam direto ao AliExpress. Se você comprar, o AliExpress pode nos pagar uma comissão; o seu preço é o mesmo."),
    "nl": dict(skip="Naar de inhoud", info1="Live AliExpress-pruikprijzen voor uw land", info2="Gratis tools: eindprijs, hoofdomtrek en lengte",
               nav=[("/", "Zoeken"), ("/wigs/", "Prijzen"), ("/nl/haaruitval/", "Gidsen haaruitval"), ("/delivery/", "Douane en btw")], home="Home",
               questions="Veelgestelde vragen", updated="Bijgewerkt op", menu="Menu",
               about="Een zoekmachine voor pruiken van echt haar die op AliExpress worden verkocht, met tools en duidelijke gidsen. Wij zijn niet AliExpress en verkopen geen pruiken.",
               earn="Productlinks gaan direct naar AliExpress. Als u koopt, kan AliExpress ons een commissie betalen; uw prijs blijft gelijk."),
}
OG_LOCALE = {"en": "en_US", "de": "de_DE", "fr": "fr_FR", "es": "es_ES", "pt": "pt_BR", "nl": "nl_NL"}


def head(path, title, desc, schema, noindex=False, lang="en", alternates=None):
    canon = SITE + path
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schema)
    alt = "".join(f'\n<link rel="alternate" hreflang="{h}" href="{SITE + p}">' for h, p in (alternates or []))
    loc = "" if lang == "en" else f'\n<meta property="og:locale" content="{OG_LOCALE.get(lang, lang)}">'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">{alt}{loc}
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
<link rel="stylesheet" href="/css/site.css?v=6">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-8E4SEVWL56"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});try{{var svc=localStorage.getItem('sv_consent');if(svc==='granted'||svc==='denied')gtag('consent','update',{{analytics_storage:svc}});}}catch(e){{}}gtag('js',new Date());gtag('config','G-8E4SEVWL56');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zoaoelppqk");try{{var svc2=localStorage.getItem('sv_consent');if(svc2)clarity('consentv2',{{ad_Storage:'denied',analytics_Storage:svc2}});}}catch(e){{}}</script>
{ld}
</head>"""


def header(active, lang="en"):
    if lang != "en":
        u = UI[lang]
        links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if active == "hl" and h.count("/") > 2 else ""}>{t}</a>' for h, t in u["nav"])
        return f"""<a class="skip" href="#main">{u["skip"]}</a>
<div class="infobar"><div class="wrap"><span>{u["info1"]}</span><span class="dot" aria-hidden="true">·</span><span class="more">{u["info2"]}</span></div></div>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="StyleVault"><picture><source srcset="/img/logo.webp" type="image/webp"><img src="/img/logo.png" alt="StyleVault wig finder" width="158" height="60"></picture></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{u["menu"]}</button>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
</div></header>"""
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
<script src="/js/site.js?v=6" defer></script>
</body>
</html>"""


def foot(lang):
    if lang == "en":
        return FOOT
    u = UI[lang]
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in u["nav"])
    return f"""<footer class="foot"><div class="wrap cols">
<div><img class="foot-logo" src="/img/logo.png" alt="StyleVault wig finder" width="132" height="50" loading="lazy">{u["about"]}</div>
<div><b>StyleVault</b>{nav}</div>
<div><b>&nbsp;</b><a href="/guides/">Guides (English)</a><a href="/about">About</a><a href="/privacy">Privacy</a></div>
<div><b>AliExpress</b>{u["earn"]} <a href="mailto:hello@stylevaultdeals.com" style="display:inline">hello@stylevaultdeals.com</a></div>
</div></footer>
<script src="/js/site.js?v=6" defer></script>
</body>
</html>"""


def crumbs(items, lang="en"):
    parts = ['<a href="/">' + ("Home" if lang == "en" else UI[lang]["home"]) + '</a>'] + [f'<a href="{h}">{t}</a>' if h else html.escape(t) for t, h in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " › ".join(parts) + "</nav>"


def crumb_ld(items, lang="en"):
    el = [{"@type": "ListItem", "position": 1, "name": "Home" if lang == "en" else UI[lang]["home"], "item": SITE + "/"}]
    for i, (t, h) in enumerate(items, 2):
        e = {"@type": "ListItem", "position": i, "name": t}
        if h: e["item"] = SITE + h
        el.append(e)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq, lang="en"):
    return "<h2>" + ("Questions" if lang == "en" else UI[lang]["questions"]) + "</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faq)


def article_ld(path, title, desc, lang="en"):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": lang,
            "dateModified": CHECKED_ISO, "datePublished": CHECKED_ISO, "mainEntityOfPage": SITE + path,
            "author": {"@type": "Organization", "name": "StyleVault", "url": SITE + "/about"},
            "publisher": {"@type": "Organization", "name": "StyleVault", "url": SITE + "/"}}


PAGES = []   # (path, file, html)


def add(path, file, page_id, title, desc, body, schema=(), noindex=False, lang="en", alternates=None):
    doc = head(path, title, desc, list(schema), noindex, lang, alternates) + f'\n<body data-page="{page_id}">\n' + header(page_id.split(":")[0], lang) + \
        f'\n<main id="main">{body}</main>\n' + foot(lang)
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
    import mcp_index
    mcp_index.write(PAGES, ROOT)


if __name__ == "__main__":
    import pages_main, pages_guides, pages_delivery, pages_tools, pages_styles, pages_health
    for m in (pages_main, pages_tools, pages_guides, pages_delivery, pages_styles, pages_health):
        m.build(sys.modules[__name__])
    write_all()
