# -*- coding: utf-8 -*-
"""Hair loss guides (2026-12-05): cancer treatment and alopecia, in the languages that buy (en de fr es pt nl).

Content lives in hl_<lang>.py, one ARTICLES list per language. Each article is a dict:
  key      "chemo" | "alopecia" | "coverage"   (articles with the same key are translations; coverage = one per country)
  region   for coverage: hreflang code such as "en-US", "de-CH"
  slug, title, h1, desc, lede, body (HTML), faq [(q, a)], sources [(label, url)], shop [(label, query)]
Facts: ae-hair-search/outreach_kit/research_hairloss_2026-12/*.md (official sources, read in December 2026).
Nothing here is medical advice; every page says so.
"""
import html, importlib

LANGS = ["en", "de", "fr", "es", "pt", "nl"]
BASE = {"en": "/hair-loss/", "de": "/de/haarausfall/", "fr": "/fr/chute-cheveux/", "es": "/es/caida-cabello/",
        "pt": "/pt/queda-de-cabelo/", "nl": "/nl/haaruitval/"}
CHECKED = {"en": "5 December 2026", "de": "5. Dezember 2026", "fr": "5 décembre 2026", "es": "5 de diciembre de 2026",
           "pt": "5 de dezembro de 2026", "nl": "5 december 2026"}
T = {
    "en": dict(hub_title="Wigs for hair loss from cancer treatment and alopecia", hub_h1="Hair loss: wigs for cancer treatment and alopecia",
               hub_desc="Plain guides to choosing a wig during chemotherapy or with alopecia, and what insurance or the health service pays, country by country.",
               hub_lede="Practical guides for choosing and wearing a wig when hair loss is not a choice: during cancer treatment and with alopecia. Every rule about money is checked on an official source and dated.",
               updated="Updated", note="This guide is general information about wigs and costs. It is not medical advice: ask your care team about your treatment and your scalp.",
               shop="Find these wigs on StyleVault", shop_note="Live AliExpress listings for your country, priced for delivery to you.",
               sources="Sources", more="More hair loss guides", cover="What insurance pays, by country"),
    "de": dict(hub_title="Perücken bei Haarausfall durch Krebstherapie und Alopezie", hub_h1="Haarausfall: Perücken bei Chemotherapie und Alopezie",
               hub_desc="Verständliche Ratgeber zur Perücke bei Chemotherapie oder Alopezie und dazu, was Krankenkasse, IV oder ÖGK zahlen.",
               hub_lede="Praktische Ratgeber, wenn der Haarverlust keine Wahl ist: während einer Krebstherapie und bei Alopezie. Jede Angabe zu Kosten ist an einer amtlichen Quelle geprüft und datiert.",
               updated="Aktualisiert am", note="Dieser Ratgeber informiert allgemein über Perücken und Kosten. Er ist keine medizinische Beratung: Fragen Sie Ihr Behandlungsteam zu Therapie und Kopfhaut.",
               shop="Diese Perücken auf StyleVault finden", shop_note="Aktuelle AliExpress-Angebote für Ihr Land, mit Preis für die Lieferung zu Ihnen.",
               sources="Quellen", more="Weitere Ratgeber zum Haarausfall", cover="Was die Versicherung zahlt, nach Land"),
    "fr": dict(hub_title="Perruques pour la chute de cheveux due au cancer et à l'alopécie", hub_h1="Chute de cheveux : perruques pendant la chimiothérapie et l'alopécie",
               hub_desc="Des guides clairs pour choisir une perruque pendant une chimiothérapie ou en cas d'alopécie, et ce que l'Assurance maladie ou la mutualité rembourse.",
               hub_lede="Des guides pratiques quand la perte de cheveux n'est pas un choix : pendant un traitement contre le cancer et en cas d'alopécie. Chaque règle de remboursement est vérifiée sur une source officielle et datée.",
               updated="Mis à jour le", note="Ce guide donne des informations générales sur les perruques et leur coût. Ce n'est pas un avis médical : interrogez votre équipe soignante sur votre traitement et votre cuir chevelu.",
               shop="Trouver ces perruques sur StyleVault", shop_note="Annonces AliExpress du jour pour votre pays, prix de livraison chez vous.",
               sources="Sources", more="Autres guides sur la chute de cheveux", cover="Ce qui est remboursé, par pays"),
    "es": dict(hub_title="Pelucas para la caída del cabello por cáncer y alopecia", hub_h1="Caída del cabello: pelucas durante la quimioterapia y con alopecia",
               hub_desc="Guías claras para elegir una peluca durante la quimioterapia o con alopecia, y qué ayudas existen en cada país.",
               hub_lede="Guías prácticas para cuando perder el pelo no es una elección: durante un tratamiento contra el cáncer y con alopecia. Cada dato sobre ayudas está comprobado en una fuente oficial y fechado.",
               updated="Actualizado el", note="Esta guía es información general sobre pelucas y costes. No es consejo médico: consulta a tu equipo sanitario sobre tu tratamiento y tu cuero cabelludo.",
               shop="Encuentra estas pelucas en StyleVault", shop_note="Anuncios de AliExpress de hoy para tu país, con el precio de envío a tu casa.",
               sources="Fuentes", more="Más guías sobre la caída del cabello", cover="Qué ayudas hay, por país"),
    "pt": dict(hub_title="Perucas para queda de cabelo por câncer e alopecia", hub_h1="Queda de cabelo: perucas na quimioterapia e na alopecia",
               hub_desc="Guias claros para escolher uma peruca durante a quimioterapia ou com alopecia, e quais direitos existem no Brasil.",
               hub_lede="Guias práticos para quando perder o cabelo não é uma escolha: durante o tratamento do câncer e com alopecia. Cada informação sobre direitos e custos foi conferida em fonte oficial e tem data.",
               updated="Atualizado em", note="Este guia traz informações gerais sobre perucas e custos. Não é orientação médica: fale com sua equipe de saúde sobre o tratamento e o couro cabeludo.",
               shop="Encontre estas perucas no StyleVault", shop_note="Anúncios do AliExpress de hoje para o seu país, com o preço de entrega para você.",
               sources="Fontes", more="Mais guias sobre queda de cabelo", cover="O que é coberto, por país"),
    "nl": dict(hub_title="Pruiken bij haaruitval door kankerbehandeling en alopecia", hub_h1="Haaruitval: pruiken bij chemotherapie en alopecia",
               hub_desc="Duidelijke gidsen voor het kiezen van een pruik tijdens chemotherapie of bij alopecia, en wat de zorgverzekering of het ziekenfonds vergoedt.",
               hub_lede="Praktische gidsen voor als haarverlies geen keuze is: tijdens een kankerbehandeling en bij alopecia. Elke regel over vergoeding is gecontroleerd op een officiële bron en gedateerd.",
               updated="Bijgewerkt op", note="Deze gids geeft algemene informatie over pruiken en kosten. Het is geen medisch advies: vraag uw behandelteam naar uw behandeling en uw hoofdhuid.",
               shop="Vind deze pruiken op StyleVault", shop_note="Actuele AliExpress-aanbiedingen voor uw land, met de prijs voor levering bij u.",
               sources="Bronnen", more="Meer gidsen over haaruitval", cover="Wat de verzekering vergoedt, per land"),
}


def load():
    arts = []
    for lang in LANGS:
        try:
            m = importlib.import_module("hl_" + lang)
        except ModuleNotFoundError:
            continue
        for a in m.ARTICLES:
            a = dict(a); a["lang"] = lang; a["path"] = BASE[lang] + a["slug"]
            arts.append(a)
    return arts


def alternates(a, arts):
    if a["key"] == "coverage":
        group = [(x["region"], x["path"]) for x in arts if x["key"] == "coverage"]
        xd = next((x["path"] for x in arts if x["key"] == "coverage" and x.get("region") == "en-US"), None)
    else:
        group = [(x["lang"], x["path"]) for x in arts if x["key"] == a["key"]]
        xd = next((x["path"] for x in arts if x["key"] == a["key"] and x["lang"] == "en"), None)
    return group + ([("x-default", xd)] if xd else []) if len(group) > 1 else []


def build(b):
    arts = load()
    if not arts:
        return
    hubs = [l for l in LANGS if any(a["lang"] == l for a in arts)]
    hub_alt = [(l, BASE[l]) for l in hubs] + ([("x-default", BASE["en"])] if "en" in hubs else [])
    for lang in hubs:
        t = T[lang]
        mine = [a for a in arts if a["lang"] == lang]
        guides = "".join(f'<a class="tile" href="{a["path"]}"><b>{html.escape(a["h1"])}</b><span>{html.escape(a["desc"])}</span></a>' for a in mine if a["key"] != "coverage")
        cov = "".join(f'<a class="tile" href="{a["path"]}"><b>{html.escape(a["h1"])}</b><span>{html.escape(a["desc"])}</span></a>' for a in mine if a["key"] == "coverage")
        body = f"""
<div class="wrap page">
{b.crumbs([(t["hub_h1"], None)], lang)}
<h1>{html.escape(t["hub_h1"])}</h1>
<p class="lede prose">{html.escape(t["hub_lede"])}</p>
<div class="tiles">{guides}</div>
{f'<h2>{html.escape(t["cover"])}</h2><div class="tiles">{cov}</div>' if cov else ""}
<p class="muted small">{html.escape(t["note"])}</p>
</div>"""
        b.add(BASE[lang], BASE[lang].strip("/") + "/index.html", "hl", t["hub_title"], t["hub_desc"], body,
              [b.crumb_ld([(t["hub_h1"], None)], lang)], lang=lang, alternates=hub_alt)
    for a in arts:
        lang, t = a["lang"], T[a["lang"]]
        shop = "".join(f'<a class="btn" href="/?q={html.escape(q.replace(" ", "+"))}">{html.escape(lbl)}</a>' for lbl, q in a.get("shop", []))
        src = "".join(f'<li><a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(lbl)}</a></li>' for lbl, u in a.get("sources", []))
        others = "".join(f'<a class="tile" href="{x["path"]}"><b>{html.escape(x["h1"])}</b></a>' for x in arts if x["lang"] == lang and x is not a)
        crumb = [(t["hub_h1"], BASE[lang]), (a["h1"], None)]
        doc = f"""
<article class="wrap page">
{b.crumbs(crumb, lang)}
<h1>{html.escape(a["h1"])}</h1>
<p class="muted small">{t["updated"]} {CHECKED[lang]}</p>
<div class="prose">
<p class="lede">{a["lede"]}</p>
<div class="callout">{html.escape(t["note"])}</div>
{a["body"]}
{f'<div class="callout"><b>{html.escape(t["shop"])}</b><br>{html.escape(t["shop_note"])}<div class="btns">{shop}</div></div>' if shop else ""}
{b.faq_html(a["faq"], lang) if a.get("faq") else ""}
{f'<h2>{html.escape(t["sources"])}</h2><ul class="small">{src}</ul>' if src else ""}
</div>
{f'<h2>{html.escape(t["more"])}</h2><div class="tiles">{others}</div>' if others else ""}
</article>"""
        schema = [b.article_ld(a["path"], a["title"], a["desc"], lang), b.crumb_ld(crumb, lang)] + ([b.faq_ld(a["faq"])] if a.get("faq") else [])
        b.add(a["path"], a["path"].strip("/") + ".html", "hl:" + a["key"], a["title"], a["desc"], doc, schema,
              lang=lang, alternates=alternates(a, arts))
