# -*- coding: utf-8 -*-
"""Wig style pages (2026-12-05): /wigs/ and /wigs/<style>.

Each page answers "what does a <style> wig cost at my length?" with numbers read every day:
the price of each length option of about 8 best-selling listings (90%+ positive feedback), US delivery, in USD,
from ae-hair-search /sv/lenpx (KV lenpx:US, built by the daily cron). The static page carries the text, the FAQ
and an empty table; functions/wigs/[[path]].js writes today's table, a one-sentence price answer and the
best-selling listings (second affiliate account) into it at request time. The function's style list is
generated from STYLES below by write_function(), so the two never drift apart.
"""
import json, os

# slug, name (plural, for titles), one (singular), search query, lenpx key or None, tile image (key, index) or None,
# intro, checks (what to look at in a listing), faq
STYLES = [
    dict(slug="glueless", name="Glueless wigs", one="glueless wig", q="glueless wig", px="glueless-wigs", img=("glueless", 5),
         intro="A glueless wig holds with an elastic band, adjustable straps or combs, so there is no adhesive on your skin and nothing to dissolve when you take it off. Most are sold with the lace already cut and the knots already bleached, which is what “wear and go” means in a title.",
         checks=["Which cap in the menu is glueless. Some listings offer the same hair on a glueless cap and on a standard cap, at different prices.",
                 "Pre-cut lace and an elastic band are both listed. A glueless cap without pre-cut lace still needs trimming before the first wear.",
                 "The lace size: 5x5 and 6x4 are the common glueless closures; 13x4 and 13x6 frontals give more parting space and cost more."],
         faq=[("Does a glueless wig stay on without glue?", "Yes, for everyday wear. The elastic band at the back and the combs inside the cap hold it. People who want extra hold for sport or wind use a wig grip band, which also does not touch the skin with glue."),
              ("Is a glueless wig good for a beginner?", "It is the easiest kind to start with: it goes on in a few minutes, there is no adhesive to apply or remove, and pre-cut lace means no trimming."),
              ("Can I still glue down a glueless wig?", "Yes. The lace can be glued like any lace wig if you want a flatter hairline for an event. Remove the band first if it shows.")]),
    dict(slug="body-wave", name="Body wave wigs", one="body wave wig", q="body wave wig", px="body-wave-wigs", img=("bodywave", 3),
         intro="Body wave is hair with a loose, even S-shaped wave from root to tip. It is the most forgiving texture to wear: the wave hides small tangles, it falls well at any length, and on a 100% human hair wig it can be straightened or curled with heat and goes back after washing.",
         checks=["The length you will wear. The wave takes up a little length, so the hair hangs slightly shorter than the stretched length on the label.",
                 "Density: 180% is the usual full look for body wave; 150% looks more natural on a long wig and weighs less.",
                 "Photos from buyers. Studio photos are often styled with a curling iron, and the wave out of the box is looser."],
         faq=[("Does body wave hair keep its wave after washing?", "Yes, on a human hair wig the wave is set into the hair and comes back when it dries. Scrunch it while damp and let it air dry to keep it defined."),
              ("What is the difference between body wave and loose wave?", "Loose wave has a bigger, softer curl than body wave. Body wave is the more even S pattern. Sellers use the names loosely, so judge by the photos from buyers."),
              ("Can I straighten a body wave wig?", "Yes, if it is 100% human hair. Use a heat protectant and a medium flat-iron temperature. Washing brings the wave back.")]),
    dict(slug="bob", name="Bob wigs", one="bob wig", q="short bob wig", px=None, img=("bob", 2),
         intro="A bob wig is cut short, usually between 8 and 14 inches, to chin or shoulder height. With less hair than a long wig on the same lace, a bob is usually the cheapest human hair wig on AliExpress and the lightest to wear.",
         checks=["The length options. Bob listings run from about 8 to 14 inches; 10 to 12 is the classic chin-to-jaw bob.",
                 "Straight or curly: a curly bob looks shorter than its length because of the curl.",
                 "Whether the cut comes with bangs (fringe) or a middle part. A frontal lace bob can be parted anywhere; a closure bob has a fixed part area."],
         faq=[("How long is a 10 inch bob wig?", "On most people a 10 inch straight bob ends around the chin or jaw. A 12 to 14 inch bob reaches the neck or the top of the shoulders. Our length tool shows where it falls for your height."),
              ("Why is a bob wig cheaper?", "It uses less hair. The lace and the work on the cap are the same as a long wig, but the hair weight is a fraction, and hair is most of the price."),
              ("Are bob wigs good for a first wig?", "Yes. They are light, cool to wear, quick to style, and cost less, so a first purchase that does not suit you is a smaller loss.")]),
    dict(slug="kinky-curly", name="Kinky curly wigs", one="kinky curly wig", q="kinky curly wig", px="kinky-curly-wigs", img=("kinky", 4),
         intro="Kinky curly hair has small, tight, full curls and is the texture closest to natural 4B and 4C hair. Because the curls coil, a kinky curly wig looks noticeably shorter on the head than its stretched length.",
         checks=["Shrinkage. Expect the hair to hang roughly a third shorter than the label. Our length tool includes this for curly textures.",
                 "A kinky edges or 4C hairline option. Some listings sell a hairline with curly baby hair that blends with natural edges.",
                 "Density. Kinky curly looks full at 180%; 250% is very big and heavy."],
         faq=[("Does a kinky curly wig shrink?", "The curl pattern makes it look shorter, but the hair itself does not change length. A 20 inch kinky curly wig stretched is 20 inches; worn, it may look closer to 14."),
              ("How do I keep the curls defined?", "Wet or spritz the hair, apply a leave-in conditioner or curl cream, and let it air dry. Brushing dry curls turns them into frizz."),
              ("Is kinky curly the same as afro curly?", "They are close and sellers mix the names. Afro curly is sometimes used for an even tighter pattern. Compare the buyer photos.")]),
    dict(slug="613-blonde", name="613 blonde wigs", one="613 blonde wig", q="613 blonde wig", px="613-blonde-wigs", img=("613", 1),
         intro="613 is the colour code sellers use for the lightest blonde, close to platinum. The hair has already been lightened, so a 100% human hair 613 wig can be toned or dyed to almost any colour, which is why it is sold as a base for custom colours.",
         checks=["That the listing says 100% human hair if you plan to dye it. Synthetic or blended hair does not take dye.",
                 "A brassy or yellow tone in buyer photos. A purple shampoo or a toner corrects it.",
                 "The lace colour. Light blonde hair is often sold with transparent or light lace; a darker skin tone may need the lace tinted."],
         faq=[("Can I dye a 613 wig?", "Yes, if it is 100% human hair. Because the hair is already the lightest blonde, it can be dyed to almost any colour, including bright colours, without bleaching."),
              ("Why does my 613 wig look yellow?", "Lightened hair keeps some warm pigment. Wash it with a purple shampoo once a week, or use a toner to neutralise the yellow."),
              ("What is the difference between 613 and 60?", "Both are very light blondes. 613 is a light golden blonde; 60 is a white-platinum blonde. Many sellers only offer 613.")]),
    dict(slug="bone-straight", name="Bone straight wigs", one="bone straight wig", q="bone straight wig", px="bone-straight-wigs", img=("straight", 5),
         intro="Bone straight hair is pin-straight and glossy, like hair fresh from a flat iron. It shows the full length, so the inches on the label are the inches you see, and it shows every flaw in the hairline, which makes the lace quality matter more than on curly textures.",
         checks=["The lace: HD or transparent lace hides the edge best on straight hair, where the hairline is fully visible.",
                 "Double drawn or not. Double drawn hair is the same thickness to the ends; single drawn hair thins towards the tips.",
                 "That the length you pick reaches where you want. Straight hair hangs at its full length, so the length tool is accurate here."],
         faq=[("What does bone straight mean?", "Completely straight, with no bend, and silky. It is the straightest texture sold, straighter than regular straight hair."),
              ("Does bone straight hair tangle?", "Less than curly textures, but long straight hair can knot at the nape. Comb it from the ends up and sleep on a silk pillowcase or with it wrapped."),
              ("What is double drawn bone straight?", "Hair where the short strands have been removed so the hair is equally thick from root to tip. It costs more and looks fuller at the ends.")]),
    dict(slug="highlight", name="Highlight wigs", one="highlight wig", q="highlight wig human hair", px="highlight-wigs", img=("highlight", 5),
         intro="Highlight wigs mix two colours. The code tells you which: P4/27 is honey-blonde streaks through dark brown, the most popular; 1B/30 is black with light auburn; 4/27 or T1B/27 are ombre versions that fade from dark roots to honey.",
         checks=["The colour code in the menu, not the photo name. “P” means piano (streaks), “T” means tipped or ombre (dark root, light ends).",
                 "How much light colour there is. Some highlight wigs are mostly blonde; buyer photos show this better than studio shots.",
                 "Density. Highlights show best at 180% or more; thin hair makes the streaks look patchy."],
         faq=[("What does P4/27 mean on a wig?", "Piano highlights: colour 4 (medium brown) mixed with colour 27 (honey blonde) in streaks through the whole wig."),
              ("What is the difference between P4/27 and T1B/27?", "P4/27 has blonde streaks all through brown hair. T1B/27 is an ombre: natural black at the root fading into honey blonde at the ends."),
              ("Can I dye a highlight wig?", "You can dye it darker if it is 100% human hair. Making the brown parts lighter needs bleach, which is better left to a stylist.")]),
    dict(slug="hd-lace-frontal", name="HD lace frontal wigs", one="HD lace frontal wig", q="13x6 hd lace frontal wig", px=None, img=("hdlace", 0),
         intro="An HD lace frontal wig has a lace panel across the whole front hairline, ear to ear, made from a thin, fine lace that almost disappears on the skin. 13x4 means 13 inches across and 4 inches back; 13x6 gives a deeper area to part and style.",
         checks=["That the lace in the variant you pick is HD. Some listings show HD in the title but only offer it on certain lengths.",
                 "13x4 or 13x6. 13x6 allows a deeper side part and more natural styling; it uses more hair and costs more.",
                 "Pre-plucked hairline and bleached knots, which save work. HD lace is delicate, so handle it gently when cutting."],
         faq=[("What is HD lace?", "A very thin, fine Swiss lace that blends with most skin tones without tinting. It is more fragile than regular or transparent lace."),
              ("Is 13x6 better than 13x4?", "13x6 has 2 more inches of lace from front to back, so you can part the hair further back and style it more freely. 13x4 is cheaper and enough for a middle or slight side part."),
              ("Does a lace frontal need glue?", "Not always. Many are now sold glueless with a band and combs. For the flattest hairline, frontals are often glued or held with a lace spray.")]),
    dict(slug="deep-wave", name="Deep wave wigs", one="deep wave wig", q="deep wave wig", px="deep-wave-wigs", img=None,
         intro="Deep wave has defined, tight S-shaped curls with shine. It holds its pattern well and looks fuller than body wave at the same density, so a deep wave wig at 180% reads as big hair.",
         checks=["Shrinkage. Deep wave hangs shorter than its label, less than kinky curly but more than body wave.",
                 "Curl care. Deep wave needs moisture to stay defined; buyer photos after a few weeks show how it holds up.",
                 "Density: 150% to 180% is usually enough; deep wave already looks full."],
         faq=[("What is the difference between deep wave and water wave?", "Deep wave is a regular, defined curl. Water wave is looser and more irregular, with a wet look."),
              ("Does deep wave hair tangle?", "It can, mostly at the nape. Detangle with fingers or a wide-tooth comb while the hair is wet with conditioner, never brushed dry."),
              ("Can I straighten a deep wave wig?", "Yes, if it is human hair, but it takes several passes and the curl returns after washing. Choose a straight wig if you will mostly wear it straight.")]),
    dict(slug="water-wave", name="Water wave wigs", one="water wave wig", q="water wave wig", px="water-wave-wigs", img=None,
         intro="Water wave is a loose, irregular wave with a wet look, softer and less uniform than deep wave. It is popular in long lengths, where the waves fall in loose ripples.",
         checks=["How the wave looks dry. Many photos show the hair wet; ask or look for dry buyer photos.",
                 "Length: water wave looks best from about 20 inches, where the ripples have room.",
                 "Care: it needs a leave-in conditioner to keep the wave from frizzing."],
         faq=[("Is water wave hair hard to maintain?", "Moderately. It needs moisture and should be detangled wet. It is easier than kinky curly and harder than body wave."),
              ("What is the difference between water wave and deep wave?", "Water wave is looser and irregular; deep wave is a tighter, regular curl. Deep wave looks fuller at the same density."),
              ("Does water wave keep its pattern?", "On human hair, yes: wash it, add a leave-in, and let it air dry. Heat styling loosens it until the next wash.")]),
    dict(slug="kinky-straight", name="Kinky straight wigs", one="kinky straight wig", q="kinky straight wig", px="kinky-straight-wigs", img=None,
         intro="Kinky straight, also sold as yaki straight, looks like natural afro hair that has been blown out: straight, with a slightly coarse texture and a matte finish instead of a silky shine. It blends well with relaxed or pressed natural hair.",
         checks=["Kinky straight or light yaki. Light yaki is smoother and closer to relaxed hair; kinky straight is coarser.",
                 "A kinky edges hairline option, for a hairline that blends with natural edges.",
                 "That the texture in buyer photos matches the studio photos; some arrive smoother than shown."],
         faq=[("What is kinky straight hair?", "Straight hair with a coarse, slightly textured feel, like natural afro hair after a blow-out. It is not silky like bone straight."),
              ("Is kinky straight the same as yaki?", "Close. Yaki is the general name for straight hair with a relaxed-hair texture; kinky straight is the coarser version."),
              ("Can kinky straight hair be curled?", "Yes, with rollers or a curling iron, if it is human hair. The texture also makes a good base for a twist-out look.")]),
    dict(slug="burgundy", name="Burgundy 99J wigs", one="burgundy wig", q="99j burgundy wig", px="burgundy-wigs", img=None,
         intro="Burgundy wigs are sold under the colour code 99J: a deep red with a violet tone that looks almost black indoors and wine-red in daylight. Burgundy is a dyed colour, so it fades a little with washing.",
         checks=["The code. 99J is the classic burgundy; some listings sell a brighter red under the same name.",
                 "The root. Some burgundy wigs have a dark root (1B/99J), which looks more natural at the parting.",
                 "Colour in daylight photos. Indoor studio photos make 99J look darker than it is."],
         faq=[("What colour is 99J?", "A dark burgundy: deep red with a purple tone. It reads almost black in low light and red-wine in the sun."),
              ("Does a 99J wig fade?", "Dyed colours fade slowly with washing and sun. Wash in cool water with a colour-safe shampoo to keep it longer."),
              ("What is 1B/99J?", "An ombre: natural black at the root fading into burgundy. The dark root looks more natural at the part.")]),
]

STYLE_IMG_SIZE = "_480x480q75.jpg"


def _imgs():
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style_images.json"), encoding="utf-8"))


def write_function(root):
    """functions/wigs/[[path]].js from the template, with the style list embedded."""
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = open(os.path.join(here, "fn_wigs.js"), encoding="utf-8").read()
    data = {s["slug"]: {"name": s["name"], "one": s["one"], "q": s["q"], "px": s["px"]} for s in STYLES}
    out = tpl.replace("/*__STYLES__*/{}", json.dumps(data, ensure_ascii=False, indent=1))
    d = os.path.join(root, "functions", "wigs")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "[[path]].js"), "w", encoding="utf-8", newline="\n").write(out)


def build(b):
    import html
    imgs = _imgs()
    others = lambda cur: " · ".join(f'<a href="/wigs/{s["slug"]}">{s["name"]}</a>' for s in STYLES if s["slug"] != cur)
    for s in STYLES:
        path = f"/wigs/{s['slug']}"
        has_px = bool(s["px"])
        title = f"{s['name']}: price of every length on AliExpress, updated daily" if has_px else f"{s['name']} on AliExpress: best-selling listings and what to check"
        desc = (f"What a human hair {s['one']} costs on AliExpress at each length, from 16 to 40 inches, read every day from best-selling listings. "
                f"With today's best sellers and what to check before you buy.") if has_px else \
               f"Best-selling human hair {s['name'].lower()} on AliExpress with live prices for your country, and what to check in a listing before you buy."
        table = ("""<h2 id="price-by-length">Price of each length today</h2>
<div id="len-table"><p class="muted">The table of prices by length is read live. If you see this, open the page again in a moment.</p></div>""" if has_px else "")
        checks = "".join(f"<li>{html.escape(c)}</li>" for c in s["checks"])
        body = f"""
<section class="page"><div class="wrap">
{b.crumbs([("Wig prices by style", "/wigs/"), (s["name"], None)])}
<h1>{s["name"]}{": what each length costs" if has_px else ""}</h1>
<form id="wig-search" class="search" role="search" action="/" method="get"><label for="q" class="skip">Search wigs</label><input id="q" name="q" type="search" placeholder="Try “{s["q"]}”" autocomplete="off" enterkeyhint="search"><button type="submit">Search</button></form>
<div class="prose">
<p id="px-answer" class="answer">{"Prices for each length are read from AliExpress every day." if has_px else ""}</p>
<p>{html.escape(s["intro"])}</p>
</div>
{table}
<h2>Best-selling {s["name"].lower()} right now</h2>
<p id="status" class="status" role="status">Prices for your country. Listings open on AliExpress.</p>
<div id="grid" class="grid"></div>
<p><a class="btn ghost" href="/?q={s["q"].replace(" ", "+")}">Search all {s["name"].lower()}</a></p>
<div class="prose">
<h2>What to check in a {s["one"]} listing</h2>
<ul>{checks}</ul>
<div class="callout">The price on a listing is for its shortest length. Pick your real length in the listing, then check the total with the <a href="/tools/delivered-price">delivered price calculator</a> and where it falls on you with the <a href="/tools/length">length tool</a>.</div>
{b.faq_html(s["faq"])}
<p class="small muted">Other styles: {others(s["slug"])}</p>
</div>
</div></section>"""
        b.add(path, f"wigs/{s['slug']}.html", "wigs:" + s["slug"], title, desc, body,
              [b.crumb_ld([("Wig prices by style", "/wigs/"), (s["name"], None)]), b.faq_ld(s["faq"]), b.article_ld(path, title, desc)])

    tiles = "".join(
        f'<a class="style" href="/wigs/{s["slug"]}"><img src="{imgs[s["img"][0]][s["img"][1]]}{STYLE_IMG_SIZE}" alt="" width="240" height="320" loading="lazy" decoding="async"><b>{s["name"]}</b></a>'
        for s in STYLES if s["img"])
    more = " · ".join(f'<a href="/wigs/{s["slug"]}">{s["name"]}</a>' for s in STYLES if not s["img"])
    title = "Human hair wig prices by style and length, updated daily"
    desc = "What a human hair wig costs on AliExpress by texture and length: body wave, bone straight, kinky curly, 613 blonde, glueless and more, read every day from best-selling listings."
    body = f"""
<section class="page"><div class="wrap">
{b.crumbs([("Wig prices by style", None)])}
<h1>Human hair wig prices by style and length</h1>
<form id="wig-search" class="search" role="search" action="/" method="get"><label for="q" class="skip">Search wigs</label><input id="q" name="q" type="search" placeholder="Try “30 inch body wave” or “613 bob”" autocomplete="off" enterkeyhint="search"><button type="submit">Search</button></form>
<p class="lede prose">A wig listing shows the price of its shortest length. Here is what each style really costs at the lengths people buy, read every day from the best-selling listings on AliExpress.</p>
<div class="styles">{tiles}</div>
<p class="small">More styles: {more}</p>
<h2>Typical price at four lengths</h2>
<div id="hub-table"><p class="muted">The price table is read live. If you see this, open the page again in a moment.</p></div>
<div class="prose">
<h2>How these prices are read</h2>
<ul>
<li><b>Which listings.</b> For each style, about 8 of the best-selling human hair wig listings on AliExpress with at least 90% positive feedback.</li>
<li><b>Which price.</b> The price of each length option on its own, not the “from” price at the top of the listing.</li>
<li><b>Typical</b> is the middle price of the listings that sell that length. A length is shown only when at least 3 listings sell it.</li>
<li><b>Currency and delivery.</b> US dollars, for delivery to the United States, before sales tax and any import charge. The listings on each style page are priced for your own country.</li>
<li><b>When.</b> Read once a day. With a handful of listings per length, a figure can move from one day to the next.</li>
</ul>
</div>
</div></section>"""
    b.add("/wigs/", "wigs/index.html", "wigs:hub", title, desc, body,
          [b.crumb_ld([("Wig prices by style", None)]), b.article_ld("/wigs/", title, desc)])
    write_function(b.ROOT)
