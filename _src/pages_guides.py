# -*- coding: utf-8 -*-
"""Buying guides. Written for a first-time buyer ordering a human hair wig from AliExpress."""

GUIDES = []


def g(slug, title, h1, desc, lede, body, faq):
    GUIDES.append((slug, title, h1, desc, lede, body, faq))


g("reading-a-wig-listing",
  "How to read an AliExpress wig listing before you buy",
  "How to read an AliExpress wig listing",
  "The starting price, the variant menu, what a 40-word title tells you, and the five checks to make before paying for a human hair wig on AliExpress.",
  "A wig listing on AliExpress is built to get the click. The title lists every length and lace size the seller has, and the price is the cheapest of all of them. Five minutes with the listing tells you what you will actually get and pay.",
  """
<h2>1. The price is for the cheapest option</h2>
<p>The price on a search result or at the top of a listing belongs to the cheapest combination the seller offers. For a wig that is almost always the shortest length, the lowest density and the smallest lace. A title that says “30 40 inch 13x6 HD lace 250 density” can open on a price that is really for 10 inches, 150% density and a 4x4 closure.</p>
<p>Open the variant menu and choose, in this order: <b>length</b>, <b>lace</b>, <b>density</b>, <b>colour</b>. The price updates with each choice. That final price is the one to compare between sellers.</p>
<div class="callout">On StyleVault every result card shows “from” before the price for this reason. Use <a href="/tools/length">the length tool</a> to decide your length first, then compare listings on that length only.</div>

<h2>2. Read the title as a list of options, not a description</h2>
<p>Wig titles are long because AliExpress search matches words in the title. Read them as the menu of what the seller can make:</p>
<ul>
<li><b>Lengths</b>: “10-40 inch” means the menu runs from 10 to 40. It says nothing about which one is in the photo.</li>
<li><b>Lace</b>: “13x4”, “13x6”, “5x5”, “4x4”, “360” or “full lace”. See <a href="/guides/lace-types">the lace guide</a>.</li>
<li><b>Density</b>: “150%”, “180%”, “250%”. See <a href="/guides/density">the density guide</a>.</li>
<li><b>Hair origin words</b> such as Brazilian, Peruvian, Malaysian, Vietnamese or Burmese describe the style the seller sells under that name. Treat them as a texture or quality label, not as a verified origin.</li>
<li><b>“Glueless”, “wear and go”, “pre-cut”, “pre-plucked”, “bleached knots”</b>: features that save work. Check that the option you pick in the menu still has them; sometimes only one cap type is glueless.</li>
</ul>

<h2>3. Human hair, or not?</h2>
<p>Search results on StyleVault are filtered towards human hair wigs, but always check the listing's <b>Specifications</b> section. Look for the material line. “Human hair” or “Remy human hair” is what you want if you plan to straighten, curl or colour it. “Heat-resistant fibre”, “synthetic” or “high temperature fibre” is a synthetic wig: cheaper, but it cannot be styled the same way. A title that mixes “human hair” with “synthetic” in the specifications is a synthetic wig.</p>

<h2>4. The three numbers under the title</h2>
<ul>
<li><b>Orders</b> (or “sold”): how many times this listing has been bought. A listing with thousands of orders has been tested by many buyers; a new one may be fine but you carry more of the risk.</li>
<li><b>Rating</b> and <b>positive feedback %</b>: read them together with the number of reviews. 4.9 from 12 reviews says less than 4.7 from 2,000.</li>
<li><b>Buyer photos</b>: the most useful part of a wig listing. Filter the reviews to “with pictures” and look for your colour and length on a real head, in daylight.</li>
</ul>

<h2>5. Before you pay</h2>
<ul>
<li><b>Ships from</b>: if the listing offers your country or a nearby warehouse, delivery is faster and import charges may not apply. See <a href="/delivery/">delivery, duty and VAT by country</a>.</li>
<li><b>Delivery date</b>: shown on the listing for your address. Wigs are often made or customised to order, so allow for that.</li>
<li><b>The total at checkout</b>: look for “tax included” or a separate import charge line. Then check the <a href="/tools/delivered-price">delivered price</a> for your country.</li>
<li><b>Your cap size</b>: most wigs come in an average cap. If you are petite or large, pick that option where it exists. <a href="/tools/cap-size">Measure here</a>.</li>
<li><b>Keep the order page</b>: if the wig is not what you ordered, the dispute is opened from the order page in your AliExpress account. Photos of the wig as it arrived, next to the listing photos, help.</li>
</ul>
""",
  [("Why does the price change when I choose a length?", "Because the price shown first is for the cheapest option in the listing, usually the shortest length. Each longer length costs more, and so do bigger lace and higher density."),
   ("Are 'Brazilian' or 'Peruvian' wigs really from those countries?", "Not necessarily. On AliExpress these words describe the style or grade the seller sells under that name. Judge the wig by its buyer photos and reviews, not the country in the title."),
   ("How can I tell a synthetic wig from a human hair wig on a listing?", "Open the Specifications and read the material line. Human hair or Remy human hair is human hair. Heat-resistant fibre, high temperature fibre or synthetic means a synthetic wig.")])

g("lace-types",
  "Wig lace types explained: 4x4, 5x5, 13x4, 13x6, 360 and full lace",
  "Wig lace types: 4x4, 5x5, 13x4, 13x6, 360 and full lace",
  "What the lace numbers on a wig mean, how each one lets you part and style the hair, HD versus transparent lace, and which lace to choose for a first wig.",
  "The two numbers in “13x4” are the size of the lace panel in inches: 13 inches from ear to ear, 4 inches back from the hairline. The lace is where the hair is knotted by hand onto a fine net, so it is the part that can look like your own scalp. More lace means more ways to part and style, and a higher price.",
  """
<h2>The main types, smallest lace first</h2>
<div class="table-wrap"><table>
<tr><th>Lace</th><th>What it covers</th><th>How you can part it</th><th>Good for</th></tr>
<tr><td><b>Headband</b></td><td>No lace. A fabric band sits at the front.</td><td>No part; your own hairline or edges show, or the band does.</td><td>Quick, cheap, no glue, low maintenance.</td></tr>
<tr><td><b>4x4 closure</b></td><td>A 4 × 4 in square at the top centre.</td><td>Middle part, or a small side part inside the square.</td><td>First wigs, glueless wear-and-go.</td></tr>
<tr><td><b>5x5 closure</b></td><td>A 5 × 5 in square.</td><td>A little more room for a side part.</td><td>Glueless wigs with a more natural parting area.</td></tr>
<tr><td><b>13x4 frontal</b></td><td>Lace across the whole front hairline, 4 in deep.</td><td>Middle, side, or swept back from the face.</td><td>The most common lace front wig.</td></tr>
<tr><td><b>13x6 frontal</b></td><td>The same, 6 in deep.</td><td>A deeper side part, more space to style.</td><td>Deep side parts and high ponytails at the front.</td></tr>
<tr><td><b>360 lace</b></td><td>A lace band all around the edge.</td><td>Parts anywhere around the edge.</td><td>High ponytails and updos.</td></tr>
<tr><td><b>Full lace</b></td><td>The whole cap is lace.</td><td>Part anywhere.</td><td>Maximum styling freedom; the most expensive and delicate.</td></tr>
</table></div>
<p>“6x4” or “7x5” on glueless listings are larger pre-cut closures that sit between a 5x5 closure and a frontal.</p>

<h2>HD, transparent and medium brown lace</h2>
<ul>
<li><b>HD lace</b> is the thinnest and finest. It disappears best against the skin in photos and close up, and it tears more easily, so handle it gently.</li>
<li><b>Transparent lace</b> is slightly thicker and stronger. It suits light to medium skin, and many buyers tint it for deeper skin tones.</li>
<li><b>Medium brown</b> lace is pre-tinted for medium to deep skin tones.</li>
</ul>
<p>Listings use these words loosely. Buyer photos taken close to the hairline tell you more than the label.</p>

<h2>Words that come with the lace</h2>
<ul>
<li><b>Pre-plucked</b>: the hairline has been thinned so it looks less like a solid line. You may still want to pluck a little more.</li>
<li><b>Bleached knots</b>: the knots that hold each hair in the lace have been lightened so they look less like dots on the scalp.</li>
<li><b>Pre-cut lace</b>: the extra lace at the front is already trimmed, so you can wear the wig straight out of the box. This is what most “glueless” and “wear and go” listings mean.</li>
</ul>

<h2>Which lace for a first wig?</h2>
<p>If you have never installed a lace wig, a <b>glueless 5x5 or 4x4 closure with pre-cut lace</b> is the easiest start: no glue, no lace to cut, and it goes on in minutes. If you want to wear the hair swept back or with a side part, go for a <b>13x4 frontal</b>. Choose 13x6, 360 or full lace when you know you want those styles, because you pay for the extra lace in price and in care.</p>
<p><a class="btn" href="/?q=glueless+5x5+wig">Search glueless 5x5 wigs</a> <a class="btn ghost" href="/?q=13x4+lace+front+wig">Search 13x4 lace front wigs</a></p>
""",
  [("What does 13x4 mean on a wig?", "The lace panel is 13 inches across the front, from ear to ear, and 4 inches deep from the hairline back. A 13x6 is the same width and 6 inches deep, which gives more room for a side part."),
   ("Is HD lace better than transparent lace?", "HD lace is thinner and blends better close up, but it is more fragile. Transparent lace is a little thicker and stronger. Both can look natural; the buyer photos of the listing are the best guide."),
   ("Which lace is easiest for beginners?", "A glueless 4x4 or 5x5 closure wig with pre-cut lace. It needs no glue and no cutting, and can be worn straight away.")])

g("density",
  "Wig density explained: 130%, 150%, 180%, 200% and 250%",
  "Wig density: 130%, 150%, 180%, 200% and 250%",
  "How wig density changes the fullness, weight, heat and price of a human hair wig, and which density looks natural for each length.",
  "Density is how much hair is on the cap. The percentage is a maker's scale rather than a measurement, but within one listing it works the same way every time: a higher number means more hair, a fuller look, more weight and a higher price.",
  """
<h2>The usual densities</h2>
<div class="table-wrap"><table>
<tr><th>Density</th><th>Look</th><th>Notes</th></tr>
<tr><td><b>130%</b></td><td>Light, close to most people's own hair.</td><td>Light and cool to wear. Can look thin at long lengths.</td></tr>
<tr><td><b>150%</b></td><td>Medium. The most common choice.</td><td>Natural on short and medium lengths.</td></tr>
<tr><td><b>180%</b></td><td>Full.</td><td>A popular choice for long straight and wavy wigs, so the ends do not look thin.</td></tr>
<tr><td><b>200% to 210%</b></td><td>Very full.</td><td>A glam look. Heavier and warmer.</td></tr>
<tr><td><b>250% and up</b></td><td>Extra full, “big hair”.</td><td>Heavy at long lengths; takes longer to wash and dry.</td></tr>
</table></div>

<h2>Density and length go together</h2>
<p>Hair thins out towards the ends, and a long wig has further to go. So the same density looks fuller on a bob than on a 30-inch wig. As a rule of thumb, buyers who want a full look at 26 inches and longer go to 180% or more, while a bob at 150% already looks full.</p>
<p>Curly and wavy textures look fuller than straight hair at the same density, because curls take up more space. A kinky curly wig at 150% can look as full as a bone straight wig at 180% or more.</p>

<h2>Density and price</h2>
<p>More hair costs more, so each step up in density adds to the price, and the step grows with length. Like length and lace, density is chosen in the listing's variant menu, and the price on the search result is usually for the lowest density. Choose your density before comparing two listings.</p>

<h2>Comfort</h2>
<p>A high-density long wig is heavier on the head and warmer to wear, which matters in summer and for all-day wear. If you wear a wig every day, 150% to 180% is a common balance between fullness and comfort.</p>
<p><a class="btn" href="/?q=180+density+body+wave+wig">Search 180% body wave wigs</a> <a class="btn ghost" href="/?q=150+density+bob+wig">Search 150% bob wigs</a></p>
""",
  [("What density is most natural?", "130% to 150% is closest to most people's own hair. 150% is the most common choice for a natural look, especially on short and medium lengths."),
   ("Does higher density cost more?", "Yes. Each step up in density adds hair, so the price rises, and more so on long wigs. Choose density in the listing's options to see the price."),
   ("What density for a 30 inch wig?", "Many buyers choose 180% or more for 26 inches and longer, so the ends do not look thin. 250% gives a very full look but is heavier.")])


def build(b):
    tiles = "".join(f'<a class="tile" href="/guides/{s}"><b>{h1}</b><span>{d}</span></a>' for s, _, h1, d, _, _, _ in GUIDES)
    hub = f"""
<div class="wrap page">
{b.crumbs([("Guides", None)])}
<h1>Wig buying guides</h1>
<p class="lede prose">Plain answers to the questions a wig listing leaves open. Written for buying a human hair wig online from abroad.</p>
<div class="tiles">{tiles}
<a class="tile" href="/hair-loss/"><b>Hair loss: wigs for cancer treatment and alopecia</b><span>Timing, fit, grip and scalp care, and what insurance pays by country.</span></a>
<a class="tile" href="/delivery/"><b>Delivery, duty and VAT by country</b><span>What you pay at checkout and at the door, with official sources.</span></a>
</div></div>"""
    b.add("/guides/", "guides/index.html", "guides", "Wig buying guides: listings, lace, density, delivery",
          "Plain guides to buying a human hair wig online: reading a listing, lace types, density, and import tax by country.",
          hub, [b.crumb_ld([("Guides", None)])])
    for slug, title, h1, desc, lede, body, faq in GUIDES:
        path = "/guides/" + slug
        others = "".join(f'<a class="tile" href="/guides/{s}"><b>{x}</b></a>' for s, _, x, _, _, _, _ in GUIDES if s != slug)
        doc = f"""
<article class="wrap page">
{b.crumbs([("Guides", "/guides/"), (h1, None)])}
<h1>{h1}</h1>
<p class="muted small">Updated {b.CHECKED}</p>
<div class="prose">
<p class="lede">{lede}</p>
{body}
{b.faq_html(faq)}
</div>
<h2>More guides</h2>
<div class="tiles">{others}<a class="tile" href="/tools/"><b>Wig tools</b></a></div>
</article>"""
        b.add(path, "guides/" + slug + ".html", "guides:" + slug, title, desc, doc,
              [b.article_ld(path, title, desc), b.crumb_ld([("Guides", "/guides/"), (h1, None)]), b.faq_ld(faq)])
