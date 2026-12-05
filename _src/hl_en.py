# -*- coding: utf-8 -*-
"""English hair loss guides (2026-12-05). Facts: ae-hair-search/outreach_kit/research_hairloss_2026-12/guidance_chemo_alopecia.md.
Rules kept: no treatment claims, ranges with their source, both BAD figures together, no phone numbers,
marketplace wigs never called medical or vacuum wigs. Coverage articles are appended from coverage_*.md."""

S = {  # sources, all read 5 December 2026
    "acs_wig": ("American Cancer Society: Wigs for hair loss (revised 5 Sep 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society: Hair loss (revised 20 Dec 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society: Choosing the right hat (revised 5 Sep 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute: Hair loss and cancer treatment (reviewed 15 Jan 2020)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK: Hair loss and thinning (reviewed 5 Aug 2026)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK: Wigs and other ways to cover your head (reviewed 28 Apr 2026)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan: Wigs for cancer treatment (under review since 1 Dec 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan: Hair loss (under review since 1 Dec 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan: Scalp cooling (under review since 1 Dec 2026)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org: Wigs (updated 25 Jul 2024)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better: Wigs", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS: Hair loss (reviewed 24 Jan 2024)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology: Alopecia areata (updated 30 Aug 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology: Alopecia areata self-care (updated 30 Aug 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation: Alopecia areata", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF: Wigs and toppers, understanding the basics", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF: Wigs and toppers, buying, caring for and wearing", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF: Scalp care and camouflage techniques", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF: Eyebrows, tools and techniques", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF: Eyelashes, tools and techniques", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF: Wig resources", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF: Support groups", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists: Alopecia areata leaflet (April 2024)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK: Wigs (updated 28 Jan 2026) and its Guide to Wigs", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK: Find a support group", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
}


def src(*keys):
    return [S[k] for k in keys]


CHEMO_BODY = """
<h2>Will your treatment make your hair fall out?</h2>
<p>Not every chemotherapy does. Cancer Research UK puts it plainly: only some chemotherapy drugs cause hair loss or slight thinning. Some cause complete loss, some only thinning, and some none at all. Lower-dose, tablet and weekly regimens are less likely to cause loss than high doses, and targeted drugs and hormone therapy usually cause thinning rather than complete loss. Your oncology team knows what your particular treatment usually does, so ask them before you buy anything.</p>
<p>When hair loss does happen, it usually starts about 2 to 3 weeks after treatment begins, and it is usually gradual. Many people cut their hair very short or shave it before it falls: it can make shedding less uncomfortable, gives a sense of control, and makes a wig easier to fit.</p>

<h2>When to choose the wig</h2>
<p>The American Cancer Society, Cancer Research UK, Macmillan and Breastcancer.org all suggest choosing a wig before your hair falls out if you can. It is easier to match your colour and style while you still have them, and you have time to get used to wearing it. Some people wear the wig over or alongside their own hair for a while so it already feels familiar.</p>
<p>There is no pressure, though. You can just as well choose a wig after your hair has gone: bring a few photos of your hair from before treatment.</p>

<h2>Matching your colour</h2>
<ul>
<li>Save a small lock of hair from the top front of your head, where it is usually lightest (American Cancer Society).</li>
<li>Take photos of your current cut from the front, the side and the back.</li>
<li>Compare colours in natural light, outdoors or by a window, not under shop lighting.</li>
<li>A shade the same as your own or slightly lighter is often suggested, because treatment can make the face look paler. The American Cancer Society notes that people with black hair may prefer a dark brown.</li>
</ul>
<p>Online, colour on a screen is never exact. Ask the seller for a photo of the actual colour in daylight before you order, and check what happens if it does not match.</p>

<h2>Your head may get smaller: choose an adjustable fit</h2>
<p>After hair loss your head may be "up to a size smaller", in the American Cancer Society's words, and Macmillan says the same: as your hair falls out you will need a smaller size. A wig bought for a full head of hair can slip later. So look for an adjustable cap (straps or Velcro tabs at the back), and plan for a liner or a grip band to take up the difference.</p>
<p>How to measure, from the American Cancer Society:</p>
<ul>
<li>Wet your hair or slick it down flat first.</li>
<li>Measure all the way round (circumference), from the front hairline to the nape (front to back), and from ear to ear over the top.</li>
<li>Its size guide, which varies by brand: Petite about 21 inches round, Average about 21.5 inches, Large about 23 inches. Many wigs adjust by as much as 5 inches with Velcro tabs.</li>
<li>If you fall between sizes, go by the size closest to your largest measurement.</li>
</ul>
<p>When you try it: the front should sit about an inch past your natural hairline, the wig should stay off your ears, and the ear tabs should sit in front of the ears on the temples. If it rides up, it is too small. Wear a new wig at home for a few hours before you decide (Look Good Feel Better).</p>

<h2>Which cap is gentlest</h2>
<ul>
<li><b>Lace front</b>: a fine lace edge at the front that gives a natural-looking hairline.</li>
<li><b>Monofilament top</b>: a breathable mesh at the crown where each hair is set in by hand, so you can part it in more than one place.</li>
<li><b>Hand-tied cap</b>: described by the American Cancer Society as lightweight and breathable, and suited to a sensitive scalp during chemotherapy. It usually costs more.</li>
</ul>
<p>Breastcancer.org suggests looking for a lace front and a monofilament top. Most marketplace wigs are machine-made with a lace front; a fully hand-tied cap is less common at low prices, so read the cap description carefully.</p>

<h2>Synthetic or human hair</h2>
<p>Neither is "better". Synthetic wigs cost less, come pre-styled and need less care. Human hair wigs cost more and need more upkeep, but can be cut, styled and coloured like your own hair. The American Cancer Society's advice is to choose what makes you feel best.</p>
<p>Two things to know:</p>
<ul>
<li><b>Heat.</b> Ordinary synthetic fibre can melt or frizz. Keep it away from hairdryers, curling irons and straighteners unless it is labelled heat-friendly, and from open ovens, stove burners and flames (American Cancer Society).</li>
<li><b>How long it lasts.</b> The sources disagree a lot. For synthetic wigs they give anything from 3 to 9 months of wear; for human hair, from about 9 months to 3 or 4 years. Human hair usually lasts longer, but treat any single figure with caution.</li>
</ul>
<p>Some people keep two wigs, so there is always one to wear while the other is washed (Macmillan, Cancer Research UK).</p>

<h2>An honest word about cheap "human hair" listings</h2>
<p>Alopecia UK and the National Alopecia Areata Foundation both warn about "human hair" wigs sold online at extremely low prices: they may be fully synthetic or contain only a small share of human hair, and stock photos rarely look like the wig that arrives. Specialist human hair wigs from wig salons usually cost hundreds or thousands (Breastcancer.org gives about $800 to $3,000 or more). A marketplace wig is a different product at a different price. It can be a good everyday or spare wig, but read real buyers' reviews with photos, check the return terms, and do not rely on the seller's own description.</p>

<h2>Comfort and scalp care during treatment</h2>
<ul>
<li>As the hair goes, your scalp may feel itchy, sore or tender, and more sensitive to cold, wind and sun.</li>
<li>Wear a soft liner or wig cap under the wig. Macmillan suggests a thin cotton liner that absorbs sweat; cotton, bamboo and silk are among the gentlest fabrics.</li>
<li>On bare skin outdoors, use a broad-spectrum sunscreen of at least SPF 30, or wear a hat (American Cancer Society, National Cancer Institute).</li>
<li>Be gentle with the hair you still have: a mild shampoo, no more than twice a week (American Cancer Society), a soft brush, and pat it dry.</li>
<li>Take the wig off when you can, at night and in the shower. A soft sleep cap reduces rubbing on the pillow.</li>
<li><b>Tape and glue:</b> Macmillan says hypoallergenic double-sided tape can be used, but check with your doctor or nurse first, because skin may be sensitive during treatment. A cushioned wig grip band is an alternative that needs no adhesive.</li>
<li>If a wig feels hot, a lighter, shorter style helps, or a "halo" (hair round the sides only, worn under a hat).</li>
</ul>

<h2>Scalp cooling: ask your team</h2>
<p>Scalp cooling (a "cold cap") cools the scalp during chemotherapy so less of the drug reaches the hair follicles, and some people keep more of their hair. Cancer Research UK and Macmillan say it does not work for everyone, works only with certain drugs, and is usually not offered for blood cancers or with pump or tablet chemotherapy. Whether it suits you is a question for your oncology team, not for a shop.</p>

<h2>You do not have to wear a wig</h2>
<p>Scarves, turbans, soft cotton caps, beanies and hats are all just as valid, either instead of a wig or on the days a wig feels too much. There are hats and scarves with a fringe or hair attached, and toppers for thinning on top. Some people go uncovered. Eyebrows and eyelashes can fall out too, so Macmillan suggests buying brow and lash products in advance and learning how to use them while you feel well.</p>

<h2>After treatment</h2>
<p>Hair usually grows back. The National Cancer Institute says it often returns 2 to 3 months after treatment ends; Cancer Research UK says within 3 to 6 months. The first regrowth is often different: finer, curlier or straighter, or another colour, and these changes are almost always temporary. In a small number of people hair loss can be permanent, which Cancer Research UK links mainly to the drug docetaxel. Ask your team what to expect from your own treatment.</p>

<h2>Help with the cost</h2>
<p>Depending on where you live, a health service, insurer or charity may pay for some or all of a wig, often only if you have a prescription or claim at the time of purchase. The rules differ a lot by country, so we checked them one by one on official sources. See the country guides below.</p>

<h2>Support</h2>
<p>Look Good Feel Better runs free workshops, online and in person, for people in cancer treatment on the appearance side effects. In the UK, Macmillan has a support line and an online community. Your hospital's cancer support service or wig service can also help with fitting.</p>
"""

CHEMO_FAQ = [
    ("Does all chemotherapy make your hair fall out?",
     "No. Only some chemotherapy drugs cause hair loss; others cause slight thinning or none (Cancer Research UK, American Cancer Society). Ask your oncology team what your treatment usually does."),
    ("When should I buy a wig for chemotherapy?",
     "If you can, before your hair falls out: it is easier to match your colour and style, and you have time to get used to it. Hair loss usually starts about 2 to 3 weeks after treatment begins. There is no pressure; you can also choose a wig afterwards."),
    ("What size wig should I get if I am losing my hair?",
     "Your head may be up to a size smaller once the hair is gone (American Cancer Society), so choose an adjustable cap and measure with your hair wet or slicked down. If you fall between sizes, go by your largest measurement."),
    ("Can I use wig tape or glue during chemotherapy?",
     "Check with your doctor or nurse first, because your skin may be sensitive (Macmillan). A cushioned grip band holds a wig without adhesive."),
    ("How long does a wig last?",
     "The sources disagree: from about 3 to 9 months for synthetic wigs and from about 9 months to 3 or 4 years for human hair, depending on wear and care. Human hair usually lasts longer."),
    ("Will my hair grow back the same after chemotherapy?",
     "Often not at first. Regrowth can be finer, curlier or straighter, or a different colour, and these changes are almost always temporary. In a small number of people hair loss can be permanent."),
]

ALOPECIA_BODY = """
<h2>The types, briefly</h2>
<p>Alopecia areata is an autoimmune condition: the immune system attacks the hair follicles, usually causing round patches of hair loss on the scalp. It can also affect the beard, eyebrows, eyelashes and body. It is non-scarring, so the follicles can still regrow hair. <b>Alopecia totalis</b> is the loss of all scalp hair; <b>alopecia universalis</b> is the loss of hair on the scalp, face and body, and is rare (American Academy of Dermatology).</p>
<p>Nobody can predict the pattern. The National Alopecia Areata Foundation says there is no way to predict hair loss and regrowth, and the British Association of Dermatologists notes that most people have further episodes. Its figures: when the loss is limited, about 4 in 5 people regrow their hair completely within a year without treatment; when more than half the hair is lost at the start, or all of it at any stage, the chance of full recovery is about 1 in 10. Regrowing hair often comes in white at first.</p>
<p>A wig does not treat alopecia and nothing here is treatment advice. What the dermatologists do say is that some people prefer to wear a wig while they wait for recovery, and that for some patients a wig is a vital part of feeling like themselves.</p>

<h2>Full wig, topper or camouflage</h2>
<ul>
<li><b>Patches, mild loss:</b> hair-building fibres (they need some hair to cling to), scalp powders and root-touch-up sprays can hide patches. They do not treat hair loss (NAAF).</li>
<li><b>Crown or partial loss:</b> a topper, a partial hairpiece that clips into your own hair with combs, blends with what you still have.</li>
<li><b>Extensive or total loss:</b> a full wig.</li>
<li><b>Extensions</b> can hide patches in long hair, but the British Association of Dermatologists warns against too much tension, which can cause traction hair loss.</li>
</ul>

<h2>Keeping a wig on a bald scalp</h2>
<p>With no hair to clip into, a wig has to hold some other way. In order of what to try first:</p>
<ol>
<li><b>Fit.</b> Measure carefully (below). A wig that slips is usually the wrong size before it is the wrong grip.</li>
<li><b>A grip band.</b> NAAF describes the trade-offs: silicone grips hold well on bare skin but some wearers find them sticky or warm; velvet is gentler on a sensitive scalp; mesh is cooler but may not hold well without hair; a velvet-and-silicone band combines comfort and hold.</li>
<li><b>A secure cap.</b> Medical-style caps add soft linings or a silicone grip; hand-tied caps are the most comfortable for total loss or a sensitive scalp, and cost the most.</li>
<li><b>Tape or glue</b>, if you still need more hold (see the next section).</li>
</ol>
<p>If you still have some hair, small clips sewn into the wig can hold it. Alopecia UK says a well-fitted wig should feel secure for sport and windy days.</p>

<h2>Tape and glue, safely</h2>
<ul>
<li>"Always patch-test new products", NAAF advises: try a small amount on your skin first and watch for irritation from adhesives, clips or nickel.</li>
<li>Before applying, clean and dry the scalp. Apply a thin layer of glue at the hairline, let it go tacky, then press the lace down from the centre outward (NAAF).</li>
<li>To take it off, use a wig-glue remover (or 91% alcohol, which NAAF notes can irritate a sensitive scalp), wait a minute or two, and wipe gently. Remove tape after every wear.</li>
<li>For swimming, waterproof glue or double-sided tape holds better.</li>
</ul>

<h2>What vacuum wigs are, and why they are not on AliExpress</h2>
<p>A vacuum (suction) wig is custom-made from a mould or scan of your head and holds by suction, without tape or glue. NAAF says they usually cost thousands of dollars, and Alopecia UK gives about &pound;3,000. They need a completely hairless scalp and regular maintenance, and you must not sleep in one. These are made-to-measure prostheses from specialist makers. A marketplace wig with a silicone strip or a silicone-lined cap is not a vacuum wig, whatever the listing says.</p>

<h2>Heat and sweat</h2>
<p>NAAF's suggestions for warm weather and exercise: a shorter, lower-density wig; a basic wefted cap or a monofilament part, which let more air through; and a mesh grip. Halo or "hat fall" wigs, hair round the sides only worn under a hat, are the coolest option. Thin skin-like rims and silicone caps look natural but can get hot, since the material does not breathe.</p>

<h2>Measuring</h2>
<p>From NAAF's guide: circumference matters most. Start at the hairline about four fingers above your eyebrows, go just above the ears to the nape and back round, snug with a finger's room. Also measure front to nape, ear to ear over the top, and temple to temple round the back. If you are between sizes, go larger: a wig is easier to adjust smaller than bigger. Alopecia UK adds that a wig which "looks like a wig" is often simply too big, and that adjustable straps will only do so much. Petite and large sizes are harder to find.</p>

<h2>Synthetic, heat-friendly or human hair</h2>
<ul>
<li><b>Traditional synthetic</b> (NAAF): pre-styled, lighter on the wallet, copes with humidity, usually no heat styling, around 4 to 6 months of daily wear, and can look shiny.</li>
<li><b>Heat-friendly synthetic:</b> takes limited heat styling but frizzes from friction against collars, scarves and car headrests.</li>
<li><b>Human hair:</b> the most natural look; can be cut, coloured and styled; needs the most care, reacts most to humidity, dries slowly, and can last years with care.</li>
</ul>
<p>Which is cooler or lighter? The organisations contradict each other, so we will not pretend to know. In practice comfort depends more on the cap and the density than on the fibre.</p>

<h2>Caring for the wig</h2>
<p>NAAF suggests washing every 10 to 14 wears. Synthetic: cool water and synthetic-wig products, air-dry, and heat only if it is labelled heat-friendly. Human hair: sulfate-free shampoo, a heat protectant before styling, store it on a stand, and do not sleep or shower in it.</p>

<h2>Caring for the scalp</h2>
<ul>
<li>Wash a few times a week with a gentle, sulfate-free cleanser; use a fragrance-free moisturiser if the skin is dry or itchy (NAAF).</li>
<li>A soft liner under the wig reduces friction.</li>
<li>Outdoors, the American Academy of Dermatology advises a broad-spectrum, water-resistant sunscreen of SPF 30 or more on bare skin, reapplied every 2 hours and after sweating or swimming, or a hat or wig.</li>
<li>Hair normally warns you before you bump your head: without it, mind low doors, cupboards and branches (British Association of Dermatologists).</li>
</ul>

<h2>Eyebrows and eyelashes</h2>
<ul>
<li><b>Brows:</b> pencils, powders and stencils (test the shade on a small area first), temporary brow transfers, or brow wigs, small hairpieces glued to the brow bone.</li>
<li><b>Semi-permanent brows:</b> NAAF says microblading lasts about 18 to 24 months, can scar and is not ideal for every skin type; choose a technician with a lot of experience.</li>
<li><b>Lashes:</b> strip or cluster lashes (lighter ones are more comfortable), or magnetic lashes with magnetic liner, which need no glue. If you use lash glue, NAAF advises a latex-free one made for sensitive eyes, and a remover rather than pulling.</li>
<li>Without brows and lashes the eyes are less protected: glasses, a hat or a sweatband help (American Academy of Dermatology).</li>
</ul>

<h2>Buying online without regret</h2>
<p>For a first wig, Alopecia UK recommends a wig salon for sizing and fitting advice, and NAAF suggests a medical or independent wig boutique where you can try wigs on. Many people still buy online, especially a second or everyday wig. NAAF's checklist for buying online:</p>
<ul>
<li>A seller with a clear return policy and customer support. Ask about restocking fees first; customised wigs are often not returnable.</li>
<li>Reviews from outside the seller's own page, and real customer photos and videos. Wigs rarely look like their stock photos.</li>
<li>Be wary of "human hair" at a suspiciously low price. Alopecia UK warns these may be fully synthetic or contain little human hair.</li>
</ul>

<h2>Help with the cost</h2>
<p>Some insurers and health services pay towards a wig for alopecia, but NAAF says there is no guarantee, and in England an NHS wig usually needs a consultant's prescription and a contribution. NAAF lists charities that provide free wigs to children and young adults. The rules differ by country, so we checked them one by one: see the country guides below.</p>

<h2>Support</h2>
<p>You do not have to work this out alone. NAAF runs support groups across the US; Alopecia UK runs local and online groups; and the British Association of Dermatologists notes that your doctor can point you to a counsellor or peer support.</p>
"""

ALOPECIA_FAQ = [
    ("What kind of wig is best for alopecia totalis or universalis?",
     "One that fits well and holds without hair to clip into: an adjustable cap, a soft liner, and a grip band, with tape or glue only if needed. Hand-tied caps are the most comfortable on a bare scalp but cost the most (NAAF)."),
    ("How do I stop my wig slipping with no hair?",
     "Check the fit first, then add a grip band (silicone holds best, velvet is gentlest), choose a secure cap, and use tape or glue only after a patch test (NAAF)."),
    ("Can I buy a vacuum wig on AliExpress?",
     "No. Vacuum wigs are custom-moulded prostheses from specialist makers that cost thousands (NAAF; Alopecia UK gives about £3,000). A listing with a silicone strip is not a vacuum wig."),
    ("Will my hair grow back with alopecia areata?",
     "It cannot be predicted. The British Association of Dermatologists says about 4 in 5 people with limited loss regrow fully within a year, but with extensive or total loss the chance of full recovery is about 1 in 10. Ask a dermatologist about your own case."),
    ("Does a wig or topper treat alopecia?",
     "No. A wig, topper, fibres or powders cover hair loss; they do not treat it."),
    ("Is a cheap human hair wig really human hair?",
     "Not always. Alopecia UK and NAAF warn that very cheap \"human hair\" wigs may be synthetic or contain little human hair. Check real buyer photos, reviews and the return policy."),
]

ARTICLES = [
    dict(
        key="chemo",
        slug="wig-during-chemotherapy",
        title="Choosing a wig during chemotherapy: timing, size, colour and care",
        h1="Choosing a wig during chemotherapy",
        desc="When to choose a wig, how to match your colour, why your head size changes, which cap is gentlest, and how to buy online without regret. Checked against cancer charities' guidance.",
        lede="Losing your hair to treatment is hard, and choosing a wig while you are dealing with everything else can feel like one task too many. This guide brings together what the American Cancer Society, the National Cancer Institute, Cancer Research UK, Macmillan, Breastcancer.org and Look Good Feel Better actually advise, so you can choose once and choose well.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy"),
        shop=[("Short pixie wigs", "pixie cut wig human hair"), ("Bob wigs", "bob wig human hair"), ("Wigs with bangs", "wig with bangs human hair"),
              ("Hats with hair attached", "hat with hair attached"), ("Soft cotton caps", "chemo cap cotton"), ("Wig liners", "wig cap liner"),
              ("Wig grip bands", "wig grip band"), ("Satin sleep caps", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="wig-for-alopecia",
        title="Wigs for alopecia: fit, grip, glue and scalp care",
        h1="Wigs for alopecia: what holds, what is comfortable, what to avoid",
        desc="How to keep a wig on a bald scalp, grip bands vs tape vs glue, toppers for partial loss, brows and lashes, and how to buy online safely. Based on NAAF, Alopecia UK and dermatologists' guidance.",
        lede="With alopecia, a wig is not a fashion choice and it is not a treatment either: it is a way to feel like yourself while you live with an unpredictable condition. This guide gathers the practical advice of the National Alopecia Areata Foundation, Alopecia UK, the American Academy of Dermatology and the British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl"),
        shop=[("Glueless wigs", "glueless wig human hair"), ("Hair toppers", "hair topper human hair"), ("Short bob wigs", "bob wig human hair"),
              ("Wig grip bands", "wig grip band"), ("Wig liners", "wig cap liner"), ("Magnetic lashes", "magnetic eyelashes"),
              ("Men's hair systems", "toupee hair system")],
    ),
]


# ---- Coverage by country (research: coverage_us_uk.md, read 5 December 2026) ----
S.update({
    "cms_bp": ("CMS: Medicare Benefit Policy Manual, chapter 15, section 120 (prosthetic devices)", "https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/Downloads/bp102c15.pdf"),
    "mgov_pros": ("Medicare.gov: Prosthetic devices", "https://www.medicare.gov/coverage/prosthetic-devices"),
    "cms_mc4": ("CMS: Medicare Managed Care Manual, chapter 4, section 30.3 (supplemental benefits)", "https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/mc86c04.pdf"),
    "naaf_reimb": ("NAAF: How to get your wig costs reimbursed by health insurance", "https://www.naaf.org/wig-resources/how-to-get-your-wig-costs-reimbursed-by-health-insurance/"),
    "bcbsvt": ("Blue Cross Blue Shield of Vermont: Cranial/scalp/wig prosthesis policy (effective 1 May 2024)", "https://www.bluecrossvt.org/sites/default/files/2024-05/Cranial%20Scalp%20Wig%20Prothesis%20-%202024%20-%20PUBLICATION.pdf"),
    "mn": ("Minnesota Statutes 62A.28 (scalp hair prostheses)", "https://www.revisor.mn.gov/statutes/cite/62A.28"),
    "md": ("Maryland Insurance Article 15-836", "https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gin&section=15-836&enactments=false"),
    "de": ("Delaware Code title 18, section 3356", "https://delcode.delaware.gov/title18/c033/sc01/index.html"),
    "mo": ("Missouri Revised Statutes 376.1222", "https://revisor.mo.gov/main/OneSection.aspx?section=376.1222"),
    "mn_report": ("Minnesota Department of Commerce: evaluation of a wig coverage mandate (12 Feb 2024)", "https://mn.gov/commerce-stat/insurance/industry/policy-data-reports/62J/MN-AIR-Evaluation%20Report-Wigs-508.pdf"),
    "jaad": ("Kim et al., Legislative efforts to expand insurance coverage of wigs, J Am Acad Dermatol 2025", "https://escholarship.org/uc/item/7c07001r"),
    "irs502": ("IRS Publication 502 (2025): Medical and dental expenses", "https://www.irs.gov/publications/p502"),
    "irs969": ("IRS Publication 969 (2025): HSAs and other tax-favored health plans", "https://www.irs.gov/publications/p969"),
    "acs_everyou": ("American Cancer Society: EverYou (closed to new purchases 1 Apr 2026)", "https://www.cancer.org/support-programs-and-services/everyou.html"),
    "ebeauty": ("EBeauty Community", "https://www.ebeauty.com/"),
    "wfk": ("Wigs For Kids: eligibility", "https://www.wigsforkids.org/welcome-recipient-program/eligibility/"),
    "cwhl": ("Children With Hair Loss", "https://childrenwithhairloss.org/"),
    "hc11": ("NHSBSA: HC11 Help with health costs (applies from April 2026)", "https://www.nhsbsa.nhs.uk/sites/default/files/2026-04/HC11%20(V28)%2004.2026.pdf"),
    "nhsbsa_wigs": ("NHSBSA: Wigs and fabric supports", "https://www.nhsbsa.nhs.uk/help-travel-eye-care-wigs-and-fabric-support-costs/wigs-and-fabric-supports"),
    "uclh": ("UCLH: Wigs and other headwear (updated 24 Mar 2026)", "https://www.uclh.nhs.uk/patients-and-visitors/patient-information-pages/wigs-and-other-headwear"),
    "cuh": ("Cambridge University Hospitals: Wig service and hair loss support (approved 14 May 2026)", "https://www.cuh.nhs.uk/patient-information/wig-service-and-hair-loss-support/"),
    "worcs": ("Worcestershire Acute Hospitals: Wig referrals", "https://www.worcsacute.nhs.uk/leaflets/wig-referrals/"),
    "auk_nhs": ("Alopecia UK: Can I get a wig on prescription through the NHS? (updated 23 Jan 2026)", "https://www.alopecia.org.uk/faqs/can-i-get-a-wig-on-prescription-through-the-nhs"),
    "wales": ("NHSBSA: charges in Wales", "https://faq.nhsbsa.nhs.uk/knowledgebase/article/KA-03999/en-us"),
    "ni": ("nidirect: Help with health costs", "https://www.nidirect.gov.uk/articles/help-health-costs"),
    "wihb": ("NHS Western Isles: Wigs and hairpieces", "https://www.wihb.scot.nhs.uk/wp-content/uploads/2025/05/Wigs-and-Hairpieces.pdf"),
    "vat7017": ("HMRC: VAT Notice 701/7, reliefs for disabled and older people", "https://www.gov.uk/guidance/reliefs-from-vat-for-disabled-and-older-people-notice-7017"),
    "vrdp": ("HMRC manual VRDP15000", "https://www.gov.uk/hmrc-internal-manuals/vat-relief-for-disabled-people/vrdp15000"),
    "glenn": ("Mark Glenn Ltd v HMRC [2026] UKUT 34 (TCC)", "https://caselaw.nationalarchives.gov.uk/ukut/tcc/2026/34"),
    "mac_grants": ("Macmillan: Macmillan Grants", "https://www.macmillan.org.uk/cancer-information-and-support/get-help/financial-help/macmillan-grants"),
    "mac_benefits": ("Macmillan: Benefits and financial support (reviewed 1 Jun 2025)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/benefits-and-financial-support"),
    "lpt": ("The Little Princess Trust: Request a wig", "https://www.littleprincesses.org.uk/request-a-wig/"),
})

US_BODY = """
<div class="callout"><b>Short answer.</b> Original Medicare does not pay for wigs. Private insurance may, if your plan covers a "cranial prosthesis" and you have a prescription and the right invoice. Nine states require some insurance cover, mostly capped at $150 to $500 a year ($1,000 in Minnesota). Ask your insurer before you buy, because the seller and the paperwork can decide whether you are paid back.</div>

<h2>Medicare</h2>
<p><b>Original Medicare (Part B)</b> covers prosthetic devices that replace all or part of an internal body organ. Wigs are not among them: Medicare.gov's list of prosthetic devices does not mention wigs or hair, and the Medicare manuals have no wig category.</p>
<p><b>Medicare Advantage (Part C)</b> plans may offer wigs as an extra ("supplemental") benefit, but the CMS manual allows this only for hair loss caused by chemotherapy, not for alopecia or any other reason. It is the plan's choice, so check your plan's Evidence of Coverage or call the plan.</p>

<h2>Private health insurance</h2>
<p>Insurers usually call a wig a <b>cranial prosthesis</b> (or scalp prosthesis) and bill it under the code <b>HCPCS A9282</b> ("wig, any type, each"). Whether yours pays, how much, and how often depends on your plan. One insurer's published policy, Blue Cross Blue Shield of Vermont's, gives an idea of the criteria: it treats a wig as medically necessary for generalized hair loss from chemotherapy, radiation therapy, alopecia areata or totalis, scalp injury, third-degree burns or congenital baldness, not for age-related or pattern baldness, and limits replacement to once every 3 years. Other insurers set their own rules.</p>
<p>What the National Alopecia Areata Foundation and the American Cancer Society suggest you collect:</p>
<ol>
<li>A letter or prescription from your doctor stating the diagnosis and recommending a "cranial prosthesis", with the diagnosis code, the doctor's NPI and signature.</li>
<li>Before you buy, ask the insurer whether wigs are covered, up to what amount, and whether you must use an in-network or preferred vendor.</li>
<li>An itemised medical invoice from the seller naming the item "Cranial Prosthesis", with the price, the seller's Tax ID, the code A9282, and the seller's NPI if it has one.</li>
<li>Submit the claim. If it is denied, NAAF's advice is to appeal.</li>
</ol>

<h2>State laws that require cover</h2>
<p>A 2025 review in the Journal of the American Academy of Dermatology counted nine states with a wig mandate. These laws generally apply only to <b>fully insured</b> plans; many large employers' self-funded plans do not have to follow them.</p>
<div class="table-wrap"><table>
<thead><tr><th>State</th><th>Who is covered</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Minnesota</td><td>Hair loss from a health condition such as alopecia areata or cancer treatment; prescribed by a doctor</td><td>Up to $1,000 per benefit year (since a 2024 amendment)</td></tr>
<tr><td>Delaware</td><td>Alopecia areata</td><td>Up to $500 a year</td></tr>
<tr><td>Maryland</td><td>Hair loss from chemotherapy or radiation for cancer; prescribed by the oncologist</td><td>One hair prosthesis, up to $350</td></tr>
<tr><td>Missouri</td><td>Alopecia areata or totalis, age 18 or under; only MO HealthNet (Medicaid), CHIP and the state employees' plan</td><td>$200 a year, $3,200 lifetime</td></tr>
<tr><td>Connecticut*</td><td>Hair loss from chemotherapy; prescribed by an oncologist</td><td>At least $350 a year</td></tr>
<tr><td>Massachusetts*</td><td>Hair loss from cancer or leukemia treatment; written statement from the treating physician</td><td>Up to $350 a year</td></tr>
<tr><td>New Hampshire*</td><td>Alopecia areata or totalis, hair loss from cancer or leukemia treatment, permanent hair loss from injury</td><td>$350 a year</td></tr>
<tr><td>Rhode Island*</td><td>Hair loss from cancer treatment</td><td>$350 a year</td></tr>
<tr><td>Oklahoma*</td><td>Cancer and other conditions treated with chemotherapy or radiation</td><td>$150 a year</td></tr>
</tbody></table></div>
<p class="small muted">* We could not open these five statutes on the state websites; the figures come from the Minnesota Department of Commerce's 2024 report and the 2025 JAAD review. Ask your insurer to confirm. Bills in other states (for example New York) were pending and are not law as far as we could confirm.</p>

<h2>Taxes, HSA and FSA</h2>
<ul>
<li><b>Federal tax deduction.</b> IRS Publication 502 lets you include a wig in medical expenses only if it was bought on a physician's advice for the mental health of a patient who has lost <b>all</b> of their hair from disease. Medical expenses are deductible only if you itemize, and only the part above 7.5% of your adjusted gross income.</li>
<li><b>HSA.</b> HSA money can pay for "medical care" in the same tax-code sense, but no IRS text names wigs. Keep the doctor's advice in writing.</li>
<li><b>Health FSA.</b> What counts depends on your employer's plan. Ask the plan administrator.</li>
<li>You cannot claim the same expense twice: anything paid from an HSA or reimbursed by an FSA cannot also be deducted.</li>
</ul>

<h2>Buying online or from a marketplace</h2>
<p>We found no official rule that mentions marketplaces or overseas sellers. But the paperwork insurers ask for, an invoice naming a cranial prosthesis with the code A9282 and the seller's Tax ID, is something most marketplace sellers cannot provide, and some insurers require an in-network or preferred vendor. So if you hope to be reimbursed, check with your insurer before you buy and use a seller who can issue that invoice. The IRS deduction has no seller rule. An online wig can still make sense as a spare, or as a wig you pay for yourself.</p>

<h2>Free and low-cost wigs</h2>
<ul>
<li><b>EBeauty Community</b> gives free wigs to women in treatment, through partner hospitals in many states.</li>
<li><b>Wigs For Kids</b> gives free hair replacement to children up to 18 with medical hair loss, including chemotherapy, radiation and alopecia.</li>
<li><b>Children With Hair Loss</b> gives free hair replacement to children and young adults under 21 with medical hair loss.</li>
<li>The American Cancer Society's EverYou wig catalogue (formerly TLC) stopped taking orders on 1 April 2026. ACS's resource search can point to local help.</li>
</ul>

<h2>What we could not confirm</h2>
<ul>
<li>Whether TRICARE or the VA pay for wigs in your case: their pages were not reachable. Ask them directly.</li>
<li>The current text of the Connecticut, Massachusetts, New Hampshire, Rhode Island and Oklahoma laws (see the table note).</li>
<li>Whether any of the pending state bills or the federal wig bill has passed since.</li>
</ul>
"""

US_FAQ = [
    ("Does Medicare pay for a wig after chemotherapy?",
     "Original Medicare does not have a wig benefit. A Medicare Advantage plan may offer wigs as a supplemental benefit, but only for hair loss from chemotherapy, and only if your plan chooses to."),
    ("What is a cranial prosthesis?",
     "It is the term insurers use for a wig worn because of medical hair loss. It is usually billed under the code HCPCS A9282. Your doctor's prescription and the seller's invoice should use this term."),
    ("Which states require insurance to cover wigs?",
     "Nine states: Minnesota (up to $1,000 a year), Delaware ($500), Maryland ($350), Missouri (children, public plans only), Connecticut, Massachusetts, New Hampshire, Rhode Island ($350) and Oklahoma ($150). These laws generally do not bind self-funded employer plans."),
    ("Is a wig tax deductible?",
     "Only in a narrow case: IRS Publication 502 allows a wig bought on a physician's advice for someone who has lost all of their hair from disease, and only as part of itemized medical expenses above 7.5% of adjusted gross income."),
    ("Can I use my HSA or FSA for a wig?",
     "Possibly. HSA funds can pay for medical care as defined in the tax code, but no IRS text names wigs, and an FSA covers what your employer's plan specifies. Ask your plan and keep your doctor's advice in writing."),
    ("Will my insurer reimburse a wig I bought on AliExpress?",
     "Ask before buying. Insurers typically want an invoice naming a cranial prosthesis with code A9282 and the seller's Tax ID, and some require a preferred vendor. Most marketplace sellers cannot provide that invoice."),
]

UK_BODY = """
<div class="callout"><b>Short answer.</b> In Scotland, Wales and Northern Ireland NHS wigs are free. In England they cost £80.15 for a synthetic wig in 2026-27 unless you are exempt, and a cancer prescription exemption certificate does <b>not</b> make the wig free. NHS wigs come through a hospital or an approved supplier; we found no NHS rule that pays you back for a wig you buy yourself. Wigs for hair loss from illness can be VAT-free, but only if the seller applies it at the time of sale.</div>

<h2>NHS charges in England (from April 2026)</h2>
<div class="table-wrap"><table>
<thead><tr><th>NHS wig</th><th>Charge</th></tr></thead>
<tbody>
<tr><td>Stock synthetic (modacrylic) wig</td><td>£80.15</td></tr>
<tr><td>Partial human hair wig</td><td>£212.35</td></tr>
<tr><td>Full made-to-order human hair wig</td><td>£310.55</td></tr>
</tbody></table></div>
<p><b>Free in England</b> if you are under 16; 16 to 18 and in full-time education; a hospital inpatient; named on an HC2 certificate (NHS Low Income Scheme); getting Pension Credit Guarantee Credit, or Universal Credit with earnings within the limits in the HC11 leaflet; or a War Pension or Armed Forces Compensation Scheme exemption holder for the accepted disability. With an HC3 certificate you pay the amount on the certificate or the charge, whichever is lower.</p>
<p><b>Cancer and the exemption certificate.</b> The medical exemption certificate gives free prescriptions, but it is not on the list of wig exemptions. University College London Hospitals says so directly: the free prescriptions scheme for cancer does not include wigs. If you paid a charge you were entitled not to pay, you can claim it back on form HC5(W) within three months.</p>
<p><b>Alopecia in England.</b> Alopecia UK says local NHS bodies decide whether wigs are funded; where they are, it is commonly two synthetic wigs a year, some areas fund none, and human hair wigs are not routinely offered.</p>

<h2>Scotland, Wales and Northern Ireland</h2>
<ul>
<li><b>Wales:</b> no charge for NHS wigs.</li>
<li><b>Scotland:</b> NHS wigs from a hospital are free. How many you get depends on the health board; NHS Western Isles, for example, gives four synthetic wigs or one human hair wig a year.</li>
<li><b>Northern Ireland:</b> prescriptions are free for everyone, and nidirect says this includes wigs.</li>
</ul>
<p>Macmillan notes that synthetic wigs are free on prescription in these three nations, and that human hair wigs are generally prescribed only in particular cases, such as an allergy to synthetic fibre.</p>

<h2>How to get an NHS wig</h2>
<ol>
<li>Ask your cancer team, dermatologist or GP for a wig referral. NHS wigs are supplied through a hospital.</li>
<li>The hospital sends you to its wig service or an approved supplier, or gives you a voucher. For example, Cambridge University Hospitals refers patients to its approved supplier (one synthetic wig a year during treatment), and Worcestershire's acute trust gives £100 towards a wig or head covering.</li>
<li>Show proof of exemption to the fitter if you are entitled to a free wig.</li>
<li>If you choose a dearer wig, you usually pay the difference.</li>
</ol>
<p>Wait for approval before you pay anything: Worcestershire says costs paid before the voucher is approved cannot be recovered, and UCLH says its referral cannot be used elsewhere.</p>

<h2>VAT relief on wigs</h2>
<p>Wigs supplied to a person who is chronically sick or disabled can be zero-rated for VAT (VAT Notice 701/7; HMRC's own manual gives wigs worn during illness to mask hair loss as an example). In January 2026 the Upper Tribunal held, in Mark Glenn Ltd v HMRC, that severe hair loss in women is an impairment for these rules. In practice:</p>
<ul>
<li>The seller applies the relief at the time of sale, after you sign a declaration that you are eligible.</li>
<li>Not every seller offers it, and Macmillan says the VAT cannot be claimed back later.</li>
</ul>

<h2>Buying online or from abroad</h2>
<p>We found no NHS rule that reimburses a wig bought independently, online or anywhere else, so an NHS wig and a wig you buy yourself are two separate routes. For VAT, relief depends on the seller offering the eligibility declaration at sale; if a seller, including a marketplace seller, does not offer it, you pay VAT. On goods up to £135 ordered from abroad, VAT is usually added at checkout (see our <a href="/delivery/united-kingdom">UK delivery and tax guide</a>). We found no HMRC guidance on reclaiming VAT on wigs imported this way. An online wig can still make sense as a spare, or for a style the NHS service does not offer.</p>

<h2>Charities and other help</h2>
<ul>
<li><b>The Little Princess Trust</b> gives free real-hair wigs to children and young people up to 24 in the UK and Ireland who have lost their hair to cancer treatment, and to other hair loss conditions when possible.</li>
<li><b>NHS Low Income Scheme:</b> Macmillan notes that an HC2 or HC3 certificate can help with the cost of wigs.</li>
<li><b>Macmillan grants</b> are no longer a national service; they now run only as a local trial in some areas.</li>
<li><b>Alopecia UK</b> gives information and campaigns for fair NHS wig provision; we found no wig funding on its site.</li>
</ul>

<h2>What we could not confirm</h2>
<ul>
<li>Whether a prescription prepayment certificate (PPC) covers wigs: it is not on the wig exemption list, but no official sentence says so outright. Ask your wig service.</li>
<li>Voucher amounts at trusts other than Worcestershire: ask your own hospital.</li>
<li>Whether the Mark Glenn ruling has been appealed, or HMRC guidance updated since.</li>
</ul>
"""

UK_FAQ = [
    ("Are NHS wigs free for cancer patients?",
     "In Scotland, Wales and Northern Ireland, yes. In England, not automatically: the cancer prescription exemption does not cover wigs, so you pay £80.15 for a synthetic wig unless you are exempt for another reason, such as being an inpatient, under 16, or on an HC2 certificate."),
    ("How much does an NHS wig cost in England in 2026?",
     "From April 2026: £80.15 for a stock synthetic wig, £212.35 for a partial human hair wig and £310.55 for a full made-to-order human hair wig, unless you are exempt."),
    ("Can I get a wig on the NHS for alopecia?",
     "It depends on where you live. In England local NHS bodies decide, commonly two synthetic wigs a year where funded, and some areas fund none (Alopecia UK). In Scotland, Wales and Northern Ireland NHS wigs are free."),
    ("Do I pay VAT on a wig for hair loss?",
     "Not if the seller zero-rates it: wigs for people who are chronically sick or disabled can be VAT-free, but you sign a declaration at the time of sale, and Macmillan says the VAT cannot be claimed back later."),
    ("Will the NHS pay me back for a wig I bought online?",
     "We found no NHS rule that reimburses a wig you buy independently. NHS wigs are supplied through a hospital, an approved supplier or a voucher, and some trusts say costs paid before approval cannot be recovered."),
]

ARTICLES += [
    dict(
        key="coverage", region="en-US",
        slug="insurance-wig-coverage-united-states",
        title="Does insurance cover wigs in the US? Medicare, cranial prosthesis, state laws",
        h1="Does insurance pay for a wig in the United States?",
        desc="Medicare, Medicare Advantage, private insurance and the cranial prosthesis code A9282, the nine state laws, the IRS rule, HSA and FSA, and free wig programmes. Checked on official sources.",
        lede="A wig for medical hair loss can cost hundreds of dollars, and the rules on who pays are spread across Medicare manuals, insurance policies, state laws and the tax code. Here is what each one actually says, checked on the official texts on 5 December 2026.",
        body=US_BODY, faq=US_FAQ,
        sources=src("mgov_pros", "cms_bp", "cms_mc4", "naaf_reimb", "acs_wig", "bcbsvt", "mn", "md", "de", "mo", "mn_report", "jaad",
                    "irs502", "irs969", "acs_everyou", "ebeauty", "wfk", "cwhl"),
        shop=[("Short pixie wigs", "pixie cut wig human hair"), ("Bob wigs", "bob wig human hair"), ("Glueless wigs", "glueless wig human hair"),
              ("Hair toppers", "hair topper human hair"), ("Wig grip bands", "wig grip band"), ("Wig liners", "wig cap liner")],
    ),
    dict(
        key="coverage", region="en-GB",
        slug="nhs-wig-uk",
        title="NHS wigs in 2026: charges, who gets one free, VAT relief",
        h1="NHS wigs and VAT relief in the UK",
        desc="What an NHS wig costs in England from April 2026, who gets one free, why the cancer exemption certificate does not cover wigs, free wigs in Scotland, Wales and Northern Ireland, and VAT-free wigs.",
        lede="If you are losing your hair to cancer treatment or alopecia, the NHS may provide a wig, free or for a set charge, depending on where you live and your circumstances. These are the rules, checked on NHS, HMRC and hospital pages on 5 December 2026.",
        body=UK_BODY, faq=UK_FAQ,
        sources=src("hc11", "nhsbsa_wigs", "uclh", "cuh", "worcs", "auk_nhs", "wales", "wihb", "ni", "mac_wig", "vat7017", "vrdp", "glenn",
                    "mac_grants", "mac_benefits", "lpt"),
        shop=[("Short pixie wigs", "pixie cut wig human hair"), ("Bob wigs", "bob wig human hair"), ("Wigs with bangs", "wig with bangs human hair"),
              ("Hats with hair attached", "hat with hair attached"), ("Wig grip bands", "wig grip band"), ("Wig liners", "wig cap liner")],
    ),
]
