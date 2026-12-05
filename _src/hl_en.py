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
