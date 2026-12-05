# -*- coding: utf-8 -*-
"""Home (search), wig finder, about, privacy, 404."""

TEXTURES = [("bone straight wig", "Bone straight"), ("body wave wig", "Body wave"), ("deep wave wig", "Deep wave"),
            ("water wave wig", "Water wave"), ("kinky curly wig", "Kinky curly"), ("kinky straight wig", "Kinky straight"),
            ("short bob wig", "Bob"), ("glueless wig", "Glueless"), ("headband wig", "Headband"), ("13x6 hd lace frontal wig", "13x6 HD lace")]
# "Shop by style" tiles: (key in style_images.json, picked image index, search, label, one-liner)
# images are real AliExpress listing photos, chosen by eye from a contact sheet for having no text on them
STYLES = [("glueless", 5, "glueless wig", "Glueless", "Put on in minutes, no glue"),
          ("bodywave", 3, "body wave wig", "Body wave", "Soft S-shaped waves"),
          ("bob", 2, "short bob wig", "Bob wigs", "Short, light, easy care"),
          ("kinky", 4, "kinky curly wig", "Kinky curly", "Tight, full natural curls"),
          ("613", 1, "613 blonde wig", "613 blonde", "Platinum, ready to tone"),
          ("straight", 5, "bone straight wig", "Bone straight", "Sleek and silky"),
          ("highlight", 5, "highlight p4/27 wig", "Highlights", "P4/27 honey streaks"),
          ("hdlace", 0, "13x6 hd lace frontal wig", "HD lace frontal", "The most natural hairline")]
# each tile opens its style page (pages_styles.py), the page with the price of every length
SLUG = {"glueless": "glueless", "bodywave": "body-wave", "bob": "bob", "kinky": "kinky-curly", "613": "613-blonde",
        "straight": "bone-straight", "highlight": "highlight", "hdlace": "hd-lace-frontal"}
# colour codes: the shade numbers sellers use
SHADES = [("1B", "natural black", "#1d1a18", "1b"), ("2", "dark brown", "#3a2a22", "#2 dark brown"), ("4", "chocolate", "#5a3a2a", "#4 brown"),
          ("27", "honey blonde", "#c58b45", "27 honey blonde"), ("30", "auburn", "#8e4a24", "30 auburn"),
          ("99J", "burgundy", "#5e1a2c", "99j burgundy"), ("613", "platinum", "#ecdcb4", "613 blonde"),
          ("P4/27", "highlight", "linear-gradient(135deg,#5a3a2a 0 50%,#c58b45 50% 100%)", "highlight p4/27")]


def build(b):
    import json, os
    imgs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style_images.json"), encoding="utf-8"))
    tiles = "".join(
        f'<a class="style" href="/wigs/{SLUG[k]}">'
        f'<img src="{imgs[k][i]}_480x480q75.jpg" alt="" width="240" height="300" loading="lazy" decoding="async">'
        f'<b>{t}</b><span>{d}</span></a>' for k, i, q, t, d in STYLES)
    # hero collage: three clean listing photos (key, index) from the same contact sheet
    collage = "".join(f'<img src="{imgs[k][i]}_480x480q75.jpg" alt="" width="480" height="600" decoding="async"{" fetchpriority=\"high\"" if n == 0 else ""}>'
                      for n, (k, i) in enumerate([("bodywave", 5), ("kinky", 3), ("glueless", 3)]))
    chips = "".join(f'<button type="button" class="chip" data-q="{q}">{t}</button>' for q, t in TEXTURES)
    sw = "".join(f'<button type="button" class="sw" data-q="{q}" data-add title="#{c}: {n}"><i style="background:{col}"></i>{c} <small>{n}</small></button>'
                 for c, n, col, q in SHADES)
    home = f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Human hair wigs · live AliExpress prices</p>
<h1>Find a human hair wig and see what it really costs</h1>
<p class="lede">Search thousands of AliExpress wig listings in one place, with prices in your currency for delivery to your country. Then check the delivered price, cap size and length before you buy.</p>
<form id="search-form" class="search" role="search" data-default="glueless human hair wig">
<label for="q" class="skip">Search wigs</label>
<input id="q" name="q" type="search" placeholder="Try “30 inch body wave” or “613 bob”" autocomplete="off" enterkeyhint="search">
<button type="submit">Search</button>
</form>
<div class="label-row">Texture and style</div>
<div class="chips">{chips}</div>
<div class="label-row">Colour code</div>
<div class="swatches">{sw}</div>
</div>
<div class="collage" aria-hidden="true">{collage}</div>
</div></section>

<section class="wrap shop" aria-labelledby="shop-title">
<h2 id="shop-title">Shop by style</h2>
<div class="styles">{tiles}</div>
</section>

<section class="wrap" aria-labelledby="results-title">
<div class="results-head"><h2 id="results-title">Popular right now: glueless human hair wigs</h2><p id="status" class="status" role="status">Loading listings…</p></div>
<p class="grid-note small muted">Prices are for the shortest length. Longer hair, a bigger lace and higher density cost more.</p>
<div id="grid" class="grid"></div>
<noscript><p>The live search needs JavaScript. You can still read the <a href="/guides/">buying guides</a> and use the <a href="/delivery/">delivery and tax pages</a>.</p></noscript>
</section>

<section class="band"><div class="wrap">
<h2>Before you pay: three numbers to check</h2>
<ol class="steps">
<li><b>The price of your length.</b> A wig listing opens on its cheapest option, which is almost always the shortest length, the lowest density and the smallest lace. Pick your real length in the listing before you compare prices.</li>
<li><b>Your cap size.</b> Most wigs are made for an average head (about 22.5 inches) with adjustable straps. Measure once with the <a href="/tools/cap-size">cap size calculator</a>.</li>
<li><b>The delivered price.</b> Import VAT and duty depend on your country and the order value. The <a href="/tools/delivered-price">delivered price calculator</a> uses rules checked on official sources.</li>
</ol>
</div></section>

<section class="wrap">
<h2>Tools</h2>
<div class="tiles">
<a class="tile" href="/finder"><b>Wig finder</b><span>Four questions: texture, length, lace and colour. Get a search built for you.</span></a>
<a class="tile" href="/tools/cap-size"><b>Cap size calculator</b><span>One measurement around your head gives petite, average or large.</span></a>
<a class="tile" href="/tools/length"><b>Where will the hair fall?</b><span>Enter your height and a wig length to see where it ends on you.</span></a>
<a class="tile" href="/tools/delivered-price"><b>Delivered price calculator</b><span>VAT, duty and carrier fees for the US, UK, Germany, Netherlands, Spain, Switzerland and Nigeria.</span></a>
</div>
<h2>Guides</h2>
<div class="tiles">
<a class="tile" href="/guides/reading-a-wig-listing"><b>How to read an AliExpress wig listing</b><span>The starting price, the variant menu, and what “human hair” in a title does and does not tell you.</span></a>
<a class="tile" href="/guides/lace-types"><b>4x4, 5x5, 13x4, 13x6, 360, full lace</b><span>What the lace numbers mean and which one to choose.</span></a>
<a class="tile" href="/guides/density"><b>Wig density: 150%, 180%, 250%</b><span>How fullness changes the look, the weight and the price.</span></a>
<a class="tile" href="/delivery/"><b>Delivery, duty and VAT by country</b><span>What you pay at checkout and what you may pay at the door.</span></a>
</div>
</section>
"""
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "StyleVault", "url": b.SITE + "/",
               "description": "Search engine for human hair wigs sold on AliExpress, with delivered-price, cap size and length tools.",
               "potentialAction": {"@type": "SearchAction", "target": b.SITE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    org_ld = {"@context": "https://schema.org", "@type": "Organization", "name": "StyleVault", "url": b.SITE + "/",
              "email": "hello@stylevaultdeals.com", "logo": b.SITE + "/img/mark-512.png"}
    b.add("/", "index.html", "home", "StyleVault: human hair wig search with real delivered prices",
          "Search AliExpress human hair wigs in one place, with prices for your country, plus cap size, length and delivered-price tools.",
          home, [site_ld, org_ld])

    # ---------- finder ----------
    def opts(name, items):
        return '<div class="opts">' + "".join(
            f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{t}<small>{s}</small></span></label>'
            for i, (v, t, s) in enumerate(items)) + "</div>"
    finder = f"""
<div class="wrap page">
{b.crumbs([("Wig finder", None)])}
<h1>Wig finder</h1>
<p class="lede prose">Answer four questions and we build the search for you. Nothing is stored; the answers only make the search words.</p>
<form id="finder" class="tool" style="max-width:860px">
<fieldset class="q"><legend>1. Texture</legend>{opts("tex", [
        ("bone straight", "Straight", "sleek, bone straight"), ("body wave", "Body wave", "loose S waves"), ("deep wave", "Deep wave", "defined curls"),
        ("water wave", "Water wave", "wet look, tighter"), ("kinky curly", "Kinky curly", "4A to 4C look"), ("kinky straight", "Kinky straight", "blow-out, yaki")])}</fieldset>
<fieldset class="q"><legend>2. Length</legend>{opts("len", [
        ("bob", "Short", "8 to 12 in, bob"), ("18 inch", "Medium", "14 to 20 in"), ("26 inch", "Long", "22 to 28 in"), ("34 inch", "Extra long", "30 in and up")])}</fieldset>
<fieldset class="q"><legend>3. How it goes on</legend>{opts("cap", [
        ("glueless", "No glue", "wear and go, pre-cut lace"), ("13x4 lace front", "Lace front", "13x4, part to the side"),
        ("13x6 hd lace frontal", "Deep part", "13x6 HD lace"), ("headband", "Headband", "no lace at all")])}</fieldset>
<fieldset class="q"><legend>4. Colour</legend>{opts("col", [
        ("", "Natural black", "1B"), ("613 blonde", "Platinum", "613"), ("27 honey blonde", "Honey blonde", "27"),
        ("highlight", "Highlights", "P4/27 and similar"), ("99j burgundy", "Burgundy", "99J")])}</fieldset>
<button class="btn" type="submit">Show my wigs</button>
<p class="small muted" style="margin-top:12px">Tip: on the results page the price shown is the shortest length. Open the listing and choose your length to see your price.</p>
</form>
</div>
<script>
document.getElementById("finder").addEventListener("submit",function(e){{e.preventDefault();var f=new FormData(e.target);
var len=f.get("len"),cap=f.get("cap"),tex=f.get("tex");
var q=[f.get("col"),len==="bob"?"":len,tex,cap,len==="bob"?"bob wig":"wig"].filter(Boolean).join(" ").replace(/\\s+/g," ").trim();
location.href="/?q="+encodeURIComponent(q).replace(/%20/g,"+")+"&utm_source=finder";}});
</script>"""
    b.add("/finder", "finder.html", "finder", "Wig finder: choose texture, length, lace and colour",
          "Four questions build the right AliExpress wig search for you: texture, length, how it goes on, and colour code.",
          finder, [b.crumb_ld([("Wig finder", None)])])

    # ---------- about ----------
    about = f"""
<div class="wrap page prose">
{b.crumbs([("About", None)])}
<h1>About StyleVault</h1>
<p>StyleVault is a small, independent search site for one thing: human hair wigs sold on AliExpress. It shows live listings with prices for delivery to your country, and it adds what a listing leaves out: what your length really costs, which cap size you need, where the hair will fall on you, and what you may pay in VAT and duty when the parcel arrives.</p>
<h2>Where the listings come from</h2>
<p>Every search reads AliExpress listings at the moment you search, through the AliExpress affiliate programme. Prices, ratings and order counts are AliExpress's own figures for your country and currency. We do not edit them and we do not rank paid placements.</p>
<h2>How the site is paid for</h2>
<p>Product links go straight to AliExpress. If you buy something, AliExpress may pay us a commission. It does not change your price, and it does not change the order of results.</p>
<h2>How the tax pages are checked</h2>
<p>The delivery, duty and VAT pages are written from official sources: customs and tax authorities, the official tariff, and the national post where it publishes its fees. Each fact is dated and linked. Where we could only confirm a figure from a secondary source, the page says so. Rules were last checked on {b.CHECKED}.</p>
<h2>Contact</h2>
<p>Corrections and questions: <a href="mailto:hello@stylevaultdeals.com">hello@stylevaultdeals.com</a>. StyleVault is not AliExpress, cannot see or change orders, and cannot handle returns; for an order, use the order page in your AliExpress account.</p>
</div>"""
    b.add("/about", "about.html", "about", "About StyleVault: a wig search site, and how it is paid for",
          "StyleVault searches AliExpress human hair wigs, adds cap size, length and delivered-price tools, and earns a commission on purchases.",
          about, [b.crumb_ld([("About", None)])])

    privacy = f"""
<div class="wrap page prose">
{b.crumbs([("Privacy", None)])}
<h1>Privacy</h1>
<p class="muted">Updated {b.CHECKED}</p>
<p>StyleVault does not ask for your name, email or address, and does not use advertising cookies.</p>
<h2>What is recorded</h2>
<ul>
<li><b>Searches and clicks.</b> When you search or open a listing, we record the search words, the listing, the time, your country (from your connection, not your exact location) and the kind of device. A random id kept in your browser groups one visit's events together. It is not linked to your identity.</li>
<li><b>Google Analytics.</b> We use Google Analytics to count visits and pages. Google's own <a href="https://policies.google.com/privacy" rel="noopener">privacy policy</a> applies.</li>
<li><b>Microsoft Clarity.</b> We use Microsoft Clarity to see how visitors use the pages (clicks, scrolling and anonymised session replays), so we can fix what is hard to use. Text you type is masked. Microsoft's <a href="https://privacy.microsoft.com/privacystatement" rel="noopener">privacy statement</a> applies.</li>
<li><b>Calculators.</b> The cap size, length and delivered-price calculators run in your browser. What you type there is not sent to us.</li>
</ul>
<h2>When you click a listing</h2>
<p>You go to AliExpress through an affiliate link. From then on AliExpress's privacy policy applies, including the cookies it uses to credit the referral.</p>
<h2>Your choices</h2>
<p>In the EEA, the UK and Switzerland, Google Analytics and Microsoft Clarity run without cookies unless you allow them; elsewhere they use cookies. You can change your choice here: <button type="button" class="btn" data-sv-consent>Cookie settings</button></p>
<p>You can clear this site's data in your browser settings at any time, which removes the random id. To ask a question about your data: <a href="mailto:hello@stylevaultdeals.com">hello@stylevaultdeals.com</a>.</p>
</div>"""
    b.add("/privacy", "privacy.html", "privacy", "Privacy | StyleVault", "What StyleVault records when you search, and what it does not.", privacy)

    nf = """<div class="wrap page prose"><h1>This page has moved</h1>
<p>StyleVault is now a search site for human hair wigs. The page you were looking for is no longer here.</p>
<p><a class="btn" href="/">Search wigs</a> <a class="btn ghost" href="/guides/">Read the guides</a></p></div>"""
    b.add("/404", "404.html", "404", "Page not found | StyleVault", "This page is no longer available.", nf, noindex=True)
