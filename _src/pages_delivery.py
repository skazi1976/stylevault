# -*- coding: utf-8 -*-
"""Delivery, duty and VAT on a human hair wig (HS 6704.20) bought from AliExpress, per country.
Source: ae-hair-search/outreach_kit/research_import_rules_2026-12.md (checked 5 Dec 2026). Every fact carries its source."""

V = '<span class="tag v">verified</span>'
P = '<span class="tag p">partly confirmed</span>'
EU_SRC = [
    ("European Commission, customs guidance on the €3 customs duty (Oct 2026)", "https://taxation-customs.ec.europa.eu/document/download/053e5b4e-f0be-4f20-9a23-3e3b659a6676_en?filename=Customs+Guidance+on+EUR+3+customs+duty.pdf"),
    ("European Commission, €3 duty on low-value parcels (29 Jun 2026)", "https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en"),
    ("European Commission, EU customs reform (handling fee)", "https://taxation-customs.ec.europa.eu/customs/eu-customs-reform_en"),
    ("EU tariff for 6704 20 00, as published by the UK Trade Tariff service (XI), queried 5 Dec 2026", "https://www.trade-tariff.service.gov.uk/xi/api/v2/commodities/6704200000"),
]
EU_FACTS = [
    ("Duty-free allowance up to €150", "Abolished. It applied until 30 June 2026 (Council Regulation (EU) 2026/382). " + V),
    ("€3 customs duty", "Since 1 July 2026, €3 per item on parcels worth up to €150, until 1 July 2028. “Per item” means per type of goods on the customs declaration: one wig is €3; a wig and a bottle of glue are €6. " + V),
    ("Who owes the €3", "The seller or its customs agent, not you. The European Commission says it is not a tax on consumers, but sellers may include it in the price. " + V),
    ("€2 handling fee", "Since 1 November 2026, €2 per item, at any value. VAT is charged on it too. " + V),
    ("Normal duty on a human hair wig", "2.2%, which applies above €150. " + V),
]

COUNTRIES = [
 dict(slug="united-states", name="the United States", short="United States", cur="USD",
  title="Ordering a wig from AliExpress to the US: tariffs and fees (December 2026)",
  desc="US import rules for a human hair wig bought on AliExpress, checked 5 December 2026: no $800 de minimis, 12.5% Section 301 tariff on China, how mail duties are paid.",
  answer="Since 29 August 2025 there is no $800 duty-free allowance for any country. A human hair wig made in China pays about <b>12.5% of its value</b>: 0% normal duty plus the new 12.5% Section 301 tariff in force since 24 July 2026. For mail, the duty is paid by the shipper's side through CBP and is not collected from you at the door. A wig shipped from a US warehouse is not imported again and pays nothing.",
  facts=[
   ("$800 de minimis", "Suspended for all countries since 29 August 2025, and for China since 2 May 2025. The suspension was kept after the Supreme Court's IEEPA ruling of 20 February 2026. A law ends it permanently on 1 July 2027. " + V),
   ("Normal duty, HTS 6704.20", "Free (0%). " + V),
   ("Old Section 301 tariffs on China", "Do not apply: human hair wigs are on List 4B, which is suspended. Synthetic wigs are on List 4A at 7.5%. " + V),
   ("New Section 301 tariff on China", "12.5%, in force since 24 July 2026. Businesses and 25 states have challenged it in court; it was argued on 30 September 2026 and no ruling had been found by 5 December 2026. We have not been able to check whether wigs are in its exemption annex. " + P),
   ("IEEPA tariffs and the 10% surcharge", "The IEEPA tariffs ended on 20 February 2026. The temporary 10% Section 122 surcharge that replaced them for mail expired on 24 July 2026. " + V),
   ("How the duty is paid on mail", "Since 24 July 2026, a qualified party pays the duty to CBP through Pay.gov, and duties are not collected from the addressee on delivery. " + V),
   ("State sales tax", "Not covered here; it depends on your state."),
  ],
  examples=[("A $120 wig from China", "About $15 in tariff (12.5%), so about $135 if the full tariff is passed on to you."),
            ("The same wig from a US warehouse", "No import charge: $120 plus any state sales tax.")],
  tips=["Look for “Ships from: United States” in the listing. It is faster, and the import cost is already behind it.",
        "Compare the checkout total, not the listing price. If AliExpress adds an import charge line, that is where the tariff shows.",
        "Synthetic wigs are taxed differently (List 4A, 7.5% on top). Check that the material is human hair."],
  faq=[("Is there still an $800 duty-free limit for AliExpress orders?", "No. The $800 de minimis has been suspended for all countries since 29 August 2025, and for China since 2 May 2025. A law ends it permanently on 1 July 2027."),
       ("How much tariff is there on a human hair wig from China?", "About 12.5% of its value as of December 2026: no normal duty, plus the 12.5% Section 301 tariff in force since 24 July 2026. That tariff is being challenged in court."),
       ("Will the mail carrier ask me to pay duty at the door?", "For postal items, CBP's rule since 24 July 2026 says duties are not collected from the addressee on delivery; a qualified party pays them through Pay.gov. They may be passed on in the price.")],
  sources=[("Federal Register, CBP interim final rule on postal de minimis, 24 Jun 2026", "https://www.federalregister.gov/documents/2026/06/24/2026-12669/"),
           ("Executive Order 14388 (20 Feb 2026)", "https://www.whitehouse.gov/wp-content/uploads/2026/02/eo-14388.pdf"),
           ("Federal Register, USTR Section 301 action, 28 Jul 2026", "https://www.federalregister.gov/documents/2026/07/28/2026-15181/"),
           ("USITC Harmonized Tariff Schedule 2026, chapter 67 and chapter 99 notes", "https://hts.usitc.gov/")]),

 dict(slug="united-kingdom", name="the UK", short="United Kingdom", cur="GBP",
  title="Ordering a wig from AliExpress to the UK: VAT and duty (December 2026)",
  desc="UK import rules for a human hair wig from AliExpress, checked 5 December 2026: VAT at checkout up to £135, then 20% VAT, 2% duty and a carrier fee.",
  answer="Up to <b>£135</b>, the marketplace charges 20% VAT at checkout and there is no customs duty, so the checkout total is what you pay. Above £135 nothing is charged at checkout; you pay <b>20% VAT and 2% duty</b> to the carrier before delivery, plus its handling fee (£8 with Royal Mail).",
  facts=[
   ("Up to £135", "VAT 20% is charged by the seller or marketplace at checkout. No customs duty. " + V),
   ("Above £135", "Import VAT 20% and customs duty, paid to the delivery company before or at delivery. Duty is charged on the price plus postage and insurance. " + V),
   ("Duty on a human hair wig (6704200000)", "2%. VAT 20%. Goods from China get no reduced rate. " + V),
   ("Royal Mail handling fee", "£8 on items with a customs charge. Parcelforce and couriers charge their own fees. " + P),
   ("Changes ahead", "The government plans to remove the £135 duty relief “by October 2028 at the latest”. It was not in force in December 2026. " + V),
   ("Northern Ireland", "Goods that may enter the EU follow EU rules: €3 duty and a €2 handling fee per item on low-value parcels. " + V),
  ],
  examples=[("A £100 wig", "£100. VAT is already in the checkout price, and no duty is due."),
            ("A £180 wig", "Duty £3.60 + VAT £36.72 + Royal Mail fee £8 = about £48.32 at the door, about £228.32 in total.")],
  tips=["Check the checkout total on orders near £135: below the limit VAT is in the price, above it VAT and duty are billed separately at delivery.",
        "Keep the order confirmation: the carrier's bill should match the price you paid.",
        "A wig shipped from a UK warehouse is not imported and has no charge at the door."],
  faq=[("Do I pay customs on a wig from AliExpress in the UK?", "Not on orders up to £135: VAT is in the checkout price and there is no duty. Above £135 you pay 20% VAT and 2% duty to the carrier, plus its fee."),
       ("What is the UK duty rate on human hair wigs?", "2% (commodity code 6704200000), plus 20% VAT. It is charged only on orders above £135.")],
  sources=[("GOV.UK, tax and customs for goods sent from abroad", "https://www.gov.uk/goods-sent-from-abroad/tax-and-duty"),
           ("UK Trade Tariff, commodity 6704200000, queried 5 Dec 2026", "https://www.trade-tariff.service.gov.uk/api/v2/commodities/6704200000"),
           ("GOV.UK, reforming the customs treatment of low-value imports (updated 28 Oct 2026)", "https://www.gov.uk/government/publications/reforming-customs-rules-for-low-value-imports/reforming-the-customs-treatment-of-low-value-imports-into-the-uk"),
           ("Royal Mail, paying customs fees", "https://help.royalmail.com/personal/s/article/Pay-customs-fees")]),

 dict(slug="germany", name="Germany", short="Germany", cur="EUR", eu=True,
  title="Ordering a wig from AliExpress to Germany: duty, VAT and fees (December 2026)",
  desc="Import rules for a human hair wig from AliExpress to Germany, checked 5 December 2026: EU €3 duty and €2 handling fee per item, 19% VAT, Deutsche Post €7.50.",
  answer="Up to <b>€150</b>, VAT (19%) is normally in the checkout price, and the new EU charges of <b>€3 duty and €2 handling fee per item</b> are owed by the seller, who may build them into the price. Above €150, you pay 2.2% duty, the €2 fee and 19% VAT at delivery, plus Deutsche Post's €7.50.",
  facts=[("Import VAT (Einfuhrumsatzsteuer)", "19%. " + V),
         ("Zoll and customs fee", "German customs: “3 Euro je Warenkategorie” since 1 July 2026, and a €2 “Abfertigungspauschale” per category since 1 November 2026, at any value. " + V),
         ("Deutsche Post fee", "€7.50 “Auslagepauschale” when you have to pay duties or taxes on delivery. Not charged when nothing is owed, for example when VAT was paid at checkout. " + P)],
  examples=[("An €80 wig with VAT shown at checkout", "€80. Nothing more at the door in the normal case."),
            ("A €200 wig", "Duty €4.40 + fee €2 + VAT €39.22 + Deutsche Post €7.50 = about €53.12 at the door, about €253 in total.")],
  tips=["Look for “VAT included” at checkout on orders up to €150. If it is missing, VAT, the €3 and €2, and the carrier fee may be asked for at delivery.",
        "One wig is one item. A wig plus glue or a wig cap in the same parcel can be two or three items, each with €3 + €2.",
        "Stock from an EU warehouse is not imported again: none of these charges apply."],
  faq=[("Do I pay customs on a wig from AliExpress in Germany?", "Up to €150, VAT is normally in the checkout price and the €3 duty and €2 fee are owed by the seller. Above €150 you pay 2.2% duty, €2 and 19% VAT at delivery, plus the carrier fee.")],
  sources=[("Zoll: Internetbestellungen", "https://www.zoll.de/DE/Privatpersonen/Postsendungen-Internetbestellungen/Sendungen-aus-einem-Nicht-EU-Staat/Zoll-und-Steuern/Internetbestellungen/internetbestellungen_node.html"),
           ("Zoll: Pressemitteilung Abfertigungspauschale", "https://www.zoll.de/SharedDocs/Pressemitteilungen/DE/Sonstiges/2026/y99_union_handling_fee_gzd.html"),
           ("Deutsche Post: Fragen zu Kosten", "https://www.deutschepost.de/de/hilfe-kundenservice/post-international/zollinformation/fragen-zu-kosten.html")]),

 dict(slug="netherlands", name="the Netherlands", short="Netherlands", cur="EUR", eu=True,
  title="Ordering a wig from AliExpress to the Netherlands: duty, btw and fees (December 2026)",
  desc="Import rules for a human hair wig from AliExpress to the Netherlands, checked 5 December 2026: EU €3 duty and €2 fee per item, 21% btw, no extra Dutch fee.",
  answer="Up to <b>€150</b>, btw (21%) is normally in the checkout price, and the EU charges of <b>€3 duty and €2 handling fee per item</b> are owed by the seller. The Netherlands dropped its own planned fee and applies only the EU €2. Above €150 you pay 2.2% duty, €2 and 21% btw at delivery, plus PostNL's clearance fee.",
  facts=[("btw (VAT)", "21%. " + V),
         ("Dutch national fee", "None. The government dropped its planned national fee and applies only the European €2 (22 September 2026). " + V),
         ("PostNL clearance fee", "Reported as €10 per parcel up to €150 and €16 above, plus btw. PostNL's page did not load for us, so we could not confirm it, or whether it applies to parcels with btw paid at checkout. " + P)],
  examples=[("An €80 wig with btw shown at checkout", "€80 in the normal case."),
            ("A €200 wig", "Duty €4.40 + fee €2 + btw €43.34 = €49.74, plus PostNL's fee (reported €16 + btw): about €69 at the door.")],
  tips=["Check for “btw inbegrepen” or “VAT included” at checkout on orders up to €150.",
        "Each type of goods counts as an item: a wig and a wig cap can be €3 + €2 twice.",
        "From an EU warehouse there is no import and no charge."],
  faq=[("Do I pay import tax on a wig from AliExpress in the Netherlands?", "Up to €150, btw is normally in the checkout price and the €3 duty and €2 fee are owed by the seller. Above €150 you pay 2.2% duty, €2 and 21% btw at delivery, plus PostNL's fee."),
       ("Is there a Dutch handling fee on parcels from China?", "No national one. The Netherlands dropped its planned fee and applies only the EU €2 handling fee per item, in force since 1 November 2026.")],
  sources=[("Rijksoverheid, European €2 fee for parcels from outside the EU (22 Sep 2026)", "https://rijksoverheid.nl/actueel/nieuws/2026/09/22/europese-toeslag-van-euro-2-voor-pakketjes-van-buiten-de-eu"),
           ("PostNL, parcels from abroad", "https://www.postnl.nl/ontvangen/pakket-ontvangen/pakket-uit-het-buitenland/"),
           ("Your Europe, VAT rates", "https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm")]),

 dict(slug="spain", name="Spain", short="Spain", cur="EUR", eu=True,
  title="Ordering a wig from AliExpress to Spain: duty, IVA and fees (December 2026)",
  desc="Import rules for a human hair wig from AliExpress to Spain, checked 5 December 2026: EU €3 duty and €2 fee per item, 21% IVA, Correos import charges.",
  answer="Up to <b>€150</b>, IVA (21%) is normally collected by the platform at purchase, and the EU charges of <b>€3 duty and €2 handling fee per item</b> are owed by the seller. If they were not collected, Correos or the courier may ask for them before delivery. Above €150 you pay 2.2% duty, €2 and 21% IVA, plus Correos' import declaration charges.",
  facts=[("IVA", "21%. Without IOSS, the carrier collects it before delivery. " + V),
         ("€3 and €2 in Spain", "“3 euros por cada categoría de artículos” since 1 July 2026, and a €2 “tasa de tramitación” per category since 1 November 2026. " + V),
         ("Correos, above €150", "Import declaration (DUA) €26.39 plus €6.27 handling (2026 tariff, mainland and Balearics). " + V),
         ("Correos, up to €150", "Its fees for small parcels from outside the EU did not extract clearly from the 2026 tariff, so we do not quote them. " + P),
         ("Canary Islands", "The IGIC exemption up to €150 still applies, but the €3 and €2 are payable. " + P)],
  examples=[("An €80 wig with IVA charged at purchase", "€80 in the normal case."),
            ("A €200 wig", "Duty €4.40 + fee €2 + IVA €43.34 + Correos €32.66 = about €82.40 at the door, about €282 in total.")],
  tips=["The Spanish tax agency says the platform normally collects these charges at purchase; customs will not claim them from you directly.",
        "Each type of goods is an item: a wig and glue can be €3 + €2 twice.",
        "Above €150 the Correos import declaration alone is over €30, so consider whether a cheaper option or an EU warehouse makes sense."],
  faq=[("Do I pay customs on a wig from AliExpress in Spain?", "Up to €150, IVA is normally collected at purchase and the €3 duty and €2 fee are owed by the seller. Above €150 you pay 2.2% duty, €2, 21% IVA and the Correos import charges.")],
  sources=[("Agencia Tributaria, envíos de valor hasta 150 euros (updated 4 Dec 2026)", "https://sede.agenciatributaria.gob.es/Sede/aduanas/comercio-electronico-pipe-envios-particulares/compras-internet-envios-particulares/envios-valor-hasta-150-euros.html"),
           ("Correos, arancel para envíos de bajo valor en la UE", "https://www.correos.es/es/es/atencion-al-cliente/informacion-aduanera/arancel-para-envios-de-bajo-valor-en-la-ue"),
           ("Correos, 2026 tariffs (mainland and Balearics)", "https://www.correos.es/content/dam/correos/documentos/atc/tarifas/2026/Tarifas_Correos_2026_Peninsula_y_Baleares.pdf")]),

 dict(slug="switzerland", name="Switzerland", short="Switzerland", cur="CHF",
  title="Ordering a wig from AliExpress to Switzerland: VAT and fees (December 2026)",
  desc="Swiss import rules for a human hair wig from AliExpress, checked 5 December 2026: no duty, no VAT up to about CHF 62, otherwise 8.1% VAT plus Swiss Post's fee.",
  answer="Switzerland charges <b>no customs duty</b> on wigs, and import tax up to CHF 5 is not collected, so a wig up to about <b>CHF 62</b> normally arrives with nothing to pay. Above that you pay <b>8.1% VAT</b> at delivery plus Swiss Post's clearance fee (CHF 16 + 3% of the value). AliExpress is not on the Swiss list of registered platforms, so VAT is not taken at checkout.",
  facts=[("VAT", "8.1%. " + V),
         ("Small amounts", "Import tax up to CHF 5 is not collected, which covers goods up to about CHF 62. " + V),
         ("Customs duty", "None. Switzerland abolished duties on industrial goods, wigs included, on 1 January 2024. " + V),
         ("Is AliExpress registered for Swiss VAT?", "No AliExpress or Alibaba entity is on the official list of registered mail-order businesses and platforms dated 4 December 2026. Individual sellers may be listed under their own names. " + V),
         ("Swiss Post fee", "CHF 16 for parcels from outside the EU + 3% of the value, at most CHF 70; CHF 1.50 less if paid online. We could not confirm whether it is charged when no tax is due. " + P)],
  examples=[("A CHF 55 wig", "CHF 55. The VAT would be CHF 4.46, under the CHF 5 limit, so it is not collected."),
            ("A CHF 150 wig", "VAT CHF 12.15 + Swiss Post fee about CHF 20.86 = about CHF 33 at the door, about CHF 183 in total.")],
  tips=["Just over CHF 62 the clearance fee alone is CHF 16 or more, so a wig at CHF 70 can cost more delivered than one at CHF 60.",
        "Pay the Swiss Post bill online to save CHF 1.50."],
  faq=[("Do I pay import tax on a wig from AliExpress in Switzerland?", "No duty. No VAT on a wig up to about CHF 62. Above that, 8.1% VAT and Swiss Post's fee of CHF 16 + 3% of the value are paid at delivery.")],
  sources=[("Federal Office for Customs (BAZG), receipt of letters and parcels", "https://www.bazg.admin.ch/bazg/en/home/information-individuals/online-shopping--mail-and-courier-consignments/importation-into-switzerland/receipt-of-letters-and-parcels.html"),
           ("SECO, abolition of industrial tariffs", "https://www.seco.admin.ch/en/industrial-tariffs-abolition"),
           ("Federal Tax Administration, list of registered mail-order businesses and platforms (4 Dec 2026)", "https://www.estv2.admin.ch/versandhaendler/public/Versandhaendler_Plattformbetreiber_Publikation.pdf"),
           ("Swiss Post, import customs clearance", "https://www.post.ch/en/receiving-mail/import-customs-clearance")]),

 dict(slug="nigeria", name="Nigeria", short="Nigeria", cur="USD",
  title="Ordering a wig from AliExpress to Nigeria: customs duty and VAT (December 2026)",
  desc="Nigerian import rules for a human hair wig from AliExpress, checked 5 December 2026: no customs duty up to US$300 for four imports a year, 7.5% VAT.",
  answer="Since 8 September 2025, small e-commerce parcels worth up to <b>US$300</b> are exempt from customs duty, for up to <b>four imports a year</b>, as long as the goods are not prohibited. Wigs are not on any published version of the 2026 import prohibition list. Whether the 7.5% VAT is also waived is not stated clearly.",
  facts=[("De minimis", "US$300, effective 8 September 2025, limited to 4 imports a year, for goods that are not prohibited or restricted. Still reported in force in November 2026. " + P),
         ("VAT", "7.5% under the Nigeria Tax Act 2025. From 1 January 2026 import VAT is administered by the Nigeria Revenue Service, not Customs. " + P),
         ("Prohibition list", "Wigs and human hair are not mentioned in any published account of the revised list of 1 April 2026 (17 categories). The official list on customs.gov.ng did not load for us. " + P),
         ("Duty above US$300", "Commonly quoted as 20%, plus a 7% surcharge on the duty and 0.5% ECOWAS levy. We could not confirm the wig rate on an official Nigerian source.")],
  examples=[("A US$150 wig", "No customs duty, if it is one of your first four imports this year."),
            ("A US$350 wig", "Normal duty applies. If the commonly quoted rates apply: about US$70 duty, US$4.90 surcharge, US$1.75 levy and about US$31.50 VAT.")],
  tips=["Space out orders: the US$300 exemption counts imports, up to four a year.",
        "Ask the seller which courier delivers to Nigeria; some charge a handling fee on delivery.",
        "Keep the order total and invoice to show at clearance."],
  faq=[("Do I pay customs duty on a wig from AliExpress in Nigeria?", "Not on parcels worth up to US$300, for up to four imports a year, under the de minimis rule effective 8 September 2025. Above US$300 normal duty applies."),
       ("Are wigs banned from import into Nigeria?", "No published version of the 2026 revised import prohibition list mentions wigs or human hair. We could not load the official list itself.")],
  sources=[("GTAI (German trade agency): Nigeria introduces de minimis (6 Oct 2025)", "https://www.gtai.de/de/trade/nigeria/zoll/nigeria-fuehrt-de-minimis-regelung-fuer-kleinsendungen-ein-1934388"),
           ("PwC Tax Summaries, Nigeria other taxes (reviewed 29 May 2026)", "https://taxsummaries.pwc.com/nigeria/corporate/other-taxes"),
           ("Nigeria Customs Service, 2026 fiscal policy measures press release", "https://cms.customs.gov.ng/wp-content/uploads/2026/07/Press-Release-2026-Fiscal-Policy-Measure-puff.pdf")]),
]


def build(b):
    rows = "".join(f'<a class="tile" href="/delivery/{c["slug"]}"><b>{c["short"]}</b><span>{c["desc"].split(": ", 1)[-1]}</span></a>' for c in COUNTRIES)
    hub_faq = [("Do I pay import tax on a wig from AliExpress?", "It depends on the country and the order value. In the EU and UK, VAT is normally in the checkout price on small orders, with extra charges at delivery above €150 or £135. In the US there is no duty-free allowance any more. In Switzerland a wig up to about CHF 62 pays nothing."),
               ("What if the wig ships from a warehouse in my country?", "Then it is not imported when it reaches you, and no import VAT, duty or clearance fee applies to you.")]
    hub = f"""
<div class="wrap page">
{b.crumbs([("Delivery, duty and VAT", None)])}
<h1>Delivery, duty and VAT on a wig from AliExpress, by country</h1>
<p class="lede prose">What a human hair wig costs once it reaches you: what is included at checkout, and what you may pay at the door. Each page uses official sources and says where we could only partly confirm a figure. Rules checked on {b.CHECKED}.</p>
<p><a class="btn" href="/tools/delivered-price">Work out your delivered price</a></p>
<div class="tiles" style="margin-top:22px">{rows}</div>
<div class="prose">
<h2>One rule for every country</h2>
<p>A wig that ships from a warehouse inside your country, or inside the EU for an EU address, is not imported when it reaches you. None of the import charges on these pages apply to it.</p>
{b.faq_html(hub_faq)}
</div></div>"""
    b.add("/delivery/", "delivery/index.html", "delivery", "Import tax on a wig from AliExpress by country (December 2026)",
          "VAT, customs duty and carrier fees on a human hair wig from AliExpress for the US, UK, Germany, Netherlands, Spain, Switzerland and Nigeria, from official sources.",
          hub, [b.crumb_ld([("Delivery, duty and VAT", None)]), b.faq_ld(hub_faq)])

    for c in COUNTRIES:
        path = "/delivery/" + c["slug"]
        h1 = c.get("h1") or c["title"].split(" (")[0]
        facts = list(c["facts"]) + (EU_FACTS if c.get("eu") else [])
        dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
        ex = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["examples"])
        tips = "".join(f"<li>{t}</li>" for t in c["tips"])
        srcs = list(c["sources"]) + (EU_SRC if c.get("eu") else [])
        src = "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in srcs)
        others = "".join(f'<a class="chip" href="/delivery/{o["slug"]}">{o["short"]}</a>' for o in COUNTRIES if o is not c)
        doc = f"""
<article class="wrap page">
{b.crumbs([("Delivery, duty and VAT", "/delivery/"), (c["short"], None)])}
<h1>{h1}</h1>
<p class="muted small">Rules checked on official sources on {b.CHECKED}. A human hair wig is tariff code 6704.20.</p>
<div class="prose">
<div class="callout"><b>In short.</b> {c["answer"]}</div>
<p><a class="btn" href="/tools/delivered-price">Calculate your delivered price</a></p>
<h2>The rules</h2>
<dl class="facts">{dl}</dl>
<h2>Examples</h2>
<p class="small muted">Prices include shipping. Carrier fees can differ from the post's.</p>
<dl class="facts">{ex}</dl>
<h2>Tips</h2>
<ul>{tips}</ul>
<div class="callout warn">Not yet confirmed anywhere official: whether AliExpress itself collects these duties at checkout for every order. Look at the checkout total for an import or tax line before you pay.</div>
{b.faq_html(c["faq"])}
<div class="sources"><b>Sources</b> (read on {b.CHECKED})<ul>{src}</ul></div>
</div>
<h2>Other countries</h2>
<div class="chips">{others}</div>
</article>"""
        b.add(path, "delivery/" + c["slug"] + ".html", "delivery:" + c["slug"], c["title"], c["desc"], doc,
              [b.article_ld(path, c["title"], c["desc"]), b.crumb_ld([("Delivery, duty and VAT", "/delivery/"), (c["short"], None)]), b.faq_ld(c["faq"])])
