# -*- coding: utf-8 -*-
"""Dutch (nl) hair loss guides (2026-12-05): chemo + alopecia translated from hl_en.py, coverage for nl-NL and nl-BE from coverage_fr_be_nl.md."""

S = {  # bronnen, alle gelezen op 5 december 2026
    "acs_wig": ("American Cancer Society: pruiken bij haaruitval (herzien 5 sep 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society: haaruitval (herzien 20 dec 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society: de juiste hoed kiezen (herzien 5 sep 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute: haaruitval en kankerbehandeling (beoordeeld 15 jan 2020)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK: haaruitval en dunner wordend haar (beoordeeld 5 aug 2026)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK: pruiken en andere manieren om uw hoofd te bedekken (beoordeeld 28 apr 2026)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan: pruiken bij kankerbehandeling (in herziening sinds 1 dec 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan: haaruitval (in herziening sinds 1 dec 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan: hoofdhuidkoeling (in herziening sinds 1 dec 2026)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org: pruiken (bijgewerkt 25 jul 2024)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better: pruiken", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS: haaruitval (beoordeeld 24 jan 2024)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology: alopecia areata (bijgewerkt 30 aug 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology: alopecia areata, zelfzorg (bijgewerkt 30 aug 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation: alopecia areata", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF: pruiken en toppers, de basis", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF: pruiken en toppers kopen, verzorgen en dragen", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF: hoofdhuidverzorging en camouflagetechnieken", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF: wenkbrauwen, hulpmiddelen en technieken", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF: wimpers, hulpmiddelen en technieken", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF: informatie over pruiken", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF: steungroepen", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists: folder alopecia areata (april 2024)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK: pruiken (bijgewerkt 28 jan 2026) en de Guide to Wigs", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK: een steungroep vinden", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
    # Nederland
    "rzv_2026": ("Regeling zorgverzekering, art. 2.8 en 2.33 (versie geldend van 1 december 2026)", "https://wetten.overheid.nl/BWBR0018715/2026-12-01"),
    "rzv_2027": ("Regeling zorgverzekering, toekomstige tekst per 1 januari 2027 (kan nog wijzigen)", "https://wetten.overheid.nl/BWBR0018715/2027-01-01"),
    "zin_pruik": ("Zorginstituut Nederland: pruiken (Zvw) (geen paginadatum, gelezen 5 december 2026)", "https://www.zorginstituutnederland.nl/verzekerde-zorg/p/pruiken-zvw"),
    "zin_advies": ("Zorginstituut Nederland: advies passende vergoeding haarwerken (8 mei 2025)", "https://www.zorginstituutnederland.nl/documenten/2025/05/08/passende-vergoeding-haarwerken-pruiken"),
    "vgz_2026": ("VGZ: Reglement Hulpmiddelen 2026 (document D0202-202511, geldt voor de VGZ-groep)", "https://cdn.vgz.nl/sc/-/media/project/websites/shared/site-documents/2026/d0202-202511-reglement-hulpmiddelen-2026-web.pdf"),
    # België
    "riziv_pdf": ("RIZIV/INAMI: voorwaarden haarprothesen, in werking 1 maart 2025 (Frans-Nederlandse tekst, bestand van 10 feb 2025)", "https://www.inami.fgov.be/SiteCollectionDocuments/conditions_voorwaarden_DM_MH_protheses_capillaires_haarprothesen_FRNL.pdf"),
    "riziv_page": ("RIZIV: medisch materiaal, terugbetaling door het ziekenfonds (voorwaarden haarprothesen laatst bijgewerkt 1 maart 2025)", "https://www.riziv.fgov.be/nl/themas/kost-terugbetaling/door-ziekenfonds/medisch-hulpmiddel-materiaal/medisch-materiaal-apotheek/Paginas/default.aspx"),
    "stk_help": ("Stichting tegen Kanker: criteria en voorwaarden voor financiële hulp (Franstalig document, juni 2026)", "https://cancer.be/wp-content/uploads/2026/06/Criteres-et-conditions-pour-loctroi-de-laide-financiere.pdf"),
}


def src(*keys):
    return [S[k] for k in keys]


NL_COV = "/nl/haaruitval/pruik-vergoeding-nederland"
BE_COV = "/nl/haaruitval/pruik-terugbetaling-belgie"

CHEMO_BODY = """
<h2>Valt uw haar uit door uw behandeling?</h2>
<p>Niet elke chemotherapie doet dat. Cancer Research UK zegt het duidelijk: slechts een deel van de chemotherapiemiddelen veroorzaakt haaruitval of licht dunner wordend haar. Sommige middelen laten het haar volledig uitvallen, andere maken het alleen dunner en weer andere hebben geen effect op het haar. Bij een lagere dosis, bij tabletten en bij wekelijkse schema's is haaruitval minder waarschijnlijk dan bij hoge doses, en doelgerichte middelen en hormoontherapie maken het haar meestal dunner in plaats van dat het helemaal uitvalt. Uw oncologisch team weet wat uw behandeling meestal doet, dus vraag het hun voordat u iets koopt.</p>
<p>Als het haar uitvalt, begint dat meestal ongeveer 2 tot 3 weken na de start van de behandeling, en meestal geleidelijk. Veel mensen knippen hun haar heel kort of scheren het af voordat het uitvalt: dat maakt het uitvallen minder onaangenaam, geeft een gevoel van controle en maakt het passen van een pruik makkelijker.</p>

<h2>Wanneer kiest u de pruik?</h2>
<p>De American Cancer Society, Cancer Research UK, Macmillan en Breastcancer.org raden allemaal aan om zo mogelijk een pruik te kiezen voordat uw haar uitvalt. Dan is het makkelijker om uw kleur en model te evenaren zolang u die nog hebt, en hebt u tijd om aan het dragen te wennen. Sommige mensen dragen de pruik een tijdje over of naast hun eigen haar, zodat hij al vertrouwd voelt.</p>
<p>U hoeft zich echter niet onder druk te laten zetten. U kunt net zo goed een pruik kiezen als uw haar al weg is: neem dan een paar foto's mee van uw haar van voor de behandeling.</p>

<h2>Uw kleur treffen</h2>
<ul>
<li>Bewaar een klein lokje haar van de bovenkant voorin, waar het meestal het lichtst is (American Cancer Society).</li>
<li>Maak foto's van uw huidige kapsel van voren, van opzij en van achteren.</li>
<li>Vergelijk kleuren bij daglicht, buiten of bij een raam, en niet onder winkelverlichting.</li>
<li>Vaak wordt een tint aangeraden die gelijk is aan uw eigen kleur of iets lichter, omdat het gezicht door de behandeling bleker kan lijken. De American Cancer Society merkt op dat mensen met zwart haar misschien liever donkerbruin kiezen.</li>
</ul>
<p>Online is een kleur op een scherm nooit precies. Vraag de verkoper vóór uw bestelling om een foto van de echte kleur bij daglicht, en kijk wat er gebeurt als de kleur niet klopt.</p>

<h2>Uw hoofd kan kleiner worden: kies een verstelbare pasvorm</h2>
<p>Na haaruitval kan uw hoofd volgens de American Cancer Society "tot een maat kleiner" zijn, en Macmillan zegt hetzelfde: als uw haar uitvalt, hebt u een kleinere maat nodig. Een pruik die u kocht voor een vol hoofd haar kan later gaan schuiven. Kies daarom een verstelbare kap (bandjes of klittenbandlipjes achterin) en houd rekening met een onderkapje of een grip band om het verschil op te vangen.</p>
<p>Zo meet u, volgens de American Cancer Society:</p>
<ul>
<li>Maak uw haar eerst nat of strijk het plat.</li>
<li>Meet de omtrek rondom, van de haarlijn voorin tot de nek (van voor naar achter) en van oor tot oor over de bovenkant.</li>
<li>De maattabel van de American Cancer Society (die per merk verschilt): Petite ongeveer 21 inch (53 cm) rondom, Average ongeveer 21,5 inch (55 cm), Large ongeveer 23 inch (58 cm). Veel pruiken zijn met klittenbandlipjes tot wel 5 inch (13 cm) verstelbaar.</li>
<li>Valt u tussen twee maten, ga dan uit van de maat die het dichtst bij uw grootste meting ligt.</li>
</ul>
<p>Bij het passen: de voorkant hoort ongeveer een inch (2,5 cm) voorbij uw natuurlijke haarlijn te zitten, de pruik hoort vrij van uw oren te blijven en de oorlipjes horen voor de oren op de slapen te zitten. Kruipt hij omhoog, dan is hij te klein. Draag een nieuwe pruik eerst een paar uur thuis voordat u beslist (Look Good Feel Better).</p>

<h2>Welke kap is het zachtst?</h2>
<ul>
<li><b>Lace front</b>: een fijne kanten rand aan de voorkant die een natuurlijk ogende haarlijn geeft.</li>
<li><b>Monofilament bovenkant</b>: een ademend gaas op de kruin waarin elke haar met de hand is ingezet, zodat u de scheiding op meer dan één plek kunt leggen.</li>
<li><b>Handgeknoopte kap</b>: volgens de American Cancer Society licht en ademend, en geschikt voor een gevoelige hoofdhuid tijdens chemotherapie. Meestal is hij duurder.</li>
</ul>
<p>Breastcancer.org raadt aan te letten op een lace front en een monofilament bovenkant. De meeste pruiken op online marktplaatsen zijn machinaal gemaakt met een lace front; een volledig handgeknoopte kap is bij lage prijzen zeldzamer, dus lees de beschrijving van de kap goed.</p>

<h2>Synthetisch of echt haar</h2>
<p>Geen van beide is "beter". Synthetische pruiken zijn goedkoper, worden in model geleverd en vragen minder verzorging. Pruiken van echt haar zijn duurder en vragen meer onderhoud, maar u kunt ze knippen, stylen en verven zoals uw eigen haar. Het advies van de American Cancer Society: kies wat u het beste gevoel geeft.</p>
<p>Twee dingen om te weten:</p>
<ul>
<li><b>Hitte.</b> Gewone synthetische vezel kan smelten of pluizig worden. Houd hem uit de buurt van föhn, krultang en stijltang, tenzij hij als hittebestendig is aangeduid, en ook van een open oven, kookplaten en open vuur (American Cancer Society).</li>
<li><b>Hoe lang hij meegaat.</b> De bronnen lopen sterk uiteen. Voor synthetische pruiken noemen ze 3 tot 9 maanden dragen, voor echt haar van ongeveer 9 maanden tot 3 of 4 jaar. Echt haar gaat meestal langer mee, maar neem elk los getal met een korrel zout.</li>
</ul>
<p>Sommige mensen hebben twee pruiken, zodat er altijd een is om te dragen terwijl de andere gewassen wordt (Macmillan, Cancer Research UK).</p>

<h2>Een eerlijk woord over goedkope aanbiedingen van "echt haar"</h2>
<p>Alopecia UK en de National Alopecia Areata Foundation waarschuwen allebei voor pruiken van "echt haar" die online voor extreem lage prijzen worden verkocht: die kunnen volledig synthetisch zijn of maar een klein deel echt haar bevatten, en stockfoto's lijken zelden op de pruik die bij u aankomt. Pruiken van echt haar bij gespecialiseerde pruikensalons kosten meestal honderden tot duizenden (Breastcancer.org noemt ongeveer $800 tot $3.000 of meer). Een pruik van een marktplaats is een ander product voor een andere prijs. Het kan een goede pruik voor elke dag of als reserve zijn, maar lees echte kopersrecensies met foto's, controleer de retourvoorwaarden en vertrouw niet alleen op de beschrijving van de verkoper.</p>

<h2>Comfort en hoofdhuidverzorging tijdens de behandeling</h2>
<ul>
<li>Terwijl het haar uitvalt, kan uw hoofdhuid jeuken, pijnlijk of gevoelig zijn, en gevoeliger voor kou, wind en zon.</li>
<li>Draag een zacht onderkapje of pruikenkapje onder de pruik. Macmillan raadt een dun katoenen kapje aan dat zweet opneemt; katoen, bamboe en zijde horen bij de zachtste stoffen.</li>
<li>Gebruik buiten op onbedekte huid een breedspectrum zonnebrandcrème met minstens SPF 30, of draag een hoed (American Cancer Society, National Cancer Institute).</li>
<li>Ga voorzichtig om met het haar dat u nog hebt: een milde shampoo, niet vaker dan twee keer per week (American Cancer Society), een zachte borstel, en dep het droog.</li>
<li>Zet de pruik af wanneer het kan, 's nachts en onder de douche. Een zacht slaapmutsje vermindert het schuren op het kussen.</li>
<li><b>Tape en lijm:</b> volgens Macmillan kunt u hypoallergene dubbelzijdige tape gebruiken, maar overleg eerst met uw arts of verpleegkundige, omdat de huid tijdens de behandeling gevoelig kan zijn. Een gevoerde grip band is een alternatief zonder kleefmiddel.</li>
<li>Voelt een pruik warm aan, dan helpt een lichter, korter model, of een "halo" (alleen haar rondom aan de zijkanten, gedragen onder een hoed).</li>
</ul>

<h2>Hoofdhuidkoeling: vraag het uw team</h2>
<p>Hoofdhuidkoeling (een "koude kap") koelt de hoofdhuid tijdens de chemotherapie, zodat er minder van het middel bij de haarzakjes komt, en sommige mensen houden zo meer van hun haar. Cancer Research UK en Macmillan zeggen dat het niet bij iedereen werkt, alleen bij bepaalde middelen werkt en meestal niet wordt aangeboden bij bloedkanker of bij chemotherapie via een pompje of in tabletvorm. Of het voor u geschikt is, is een vraag voor uw oncologisch team, niet voor een winkel.</p>

<h2>U hoeft geen pruik te dragen</h2>
<p>Sjaals, tulbanden, zachte katoenen mutsjes, beanies en hoeden zijn net zo goed een keuze, in plaats van een pruik of op de dagen dat een pruik u te veel is. Er zijn hoeden en sjaals met een pony of met haar eraan, en toppers voor dunner wordend haar bovenop. Sommige mensen gaan onbedekt. Ook wenkbrauwen en wimpers kunnen uitvallen; Macmillan raadt daarom aan om wenkbrauw- en wimperproducten van tevoren te kopen en te leren gebruiken zolang u zich goed voelt.</p>

<h2>Na de behandeling</h2>
<p>Het haar groeit meestal terug. Volgens het National Cancer Institute komt het vaak 2 tot 3 maanden na het einde van de behandeling terug; Cancer Research UK zegt binnen 3 tot 6 maanden. De eerste nieuwe groei is vaak anders: fijner, krulliger of steiler, of een andere kleur, en die veranderingen zijn bijna altijd tijdelijk. Bij een klein aantal mensen kan de haaruitval blijvend zijn; Cancer Research UK verbindt dat vooral met het middel docetaxel. Vraag uw team wat u van uw eigen behandeling kunt verwachten.</p>

<h2>Hulp bij de kosten</h2>
<p>In Nederland valt een pruik bij kaalheid door een medische aandoening of behandeling onder de basisverzekering, tot een maximumbedrag en onder voorwaarden van uw zorgverzekeraar. In België betaalt het ziekenfonds een vast bedrag terug als u aan de voorwaarden van het RIZIV voldoet. De regels zijn precies en verschillen per land, dus we hebben ze een voor een nagekeken op officiële bronnen: zie <a href=\"""" + NL_COV + """\">pruik vergoed in Nederland</a> en <a href=\"""" + BE_COV + """\">terugbetaling van een pruik in België</a>.</p>

<h2>Steun</h2>
<p>Look Good Feel Better organiseert gratis workshops, online en ter plaatse, voor mensen in een kankerbehandeling over de gevolgen voor het uiterlijk. In het Verenigd Koninkrijk heeft Macmillan een hulplijn en een online community. In België kan Stichting tegen Kanker onder voorwaarden financieel bijspringen, ook voor een pruik of hoofdbedekking (zie de gids voor België). De ondersteunende dienst of pruikenservice van uw ziekenhuis kan u ook helpen bij het passen.</p>
"""

CHEMO_FAQ = [
    ("Valt bij elke chemotherapie het haar uit?",
     "Nee. Slechts een deel van de chemotherapiemiddelen veroorzaakt haaruitval; andere maken het haar licht dunner of hebben geen effect (Cancer Research UK, American Cancer Society). Vraag uw oncologisch team wat uw behandeling meestal doet."),
    ("Wanneer koop ik een pruik voor chemotherapie?",
     "Zo mogelijk voordat uw haar uitvalt: dan is het makkelijker om uw kleur en model te treffen en hebt u tijd om eraan te wennen. Haaruitval begint meestal ongeveer 2 tot 3 weken na de start van de behandeling. Er is geen haast; u kunt ook daarna een pruik kiezen."),
    ("Welke maat pruik neem ik als mijn haar uitvalt?",
     "Uw hoofd kan tot een maat kleiner zijn als het haar weg is (American Cancer Society). Kies daarom een verstelbare kap en meet met nat of platgestreken haar. Valt u tussen twee maten, ga dan uit van uw grootste meting."),
    ("Mag ik pruikentape of lijm gebruiken tijdens chemotherapie?",
     "Overleg eerst met uw arts of verpleegkundige, want uw huid kan gevoelig zijn (Macmillan). Een gevoerde grip band houdt een pruik op zijn plaats zonder kleefmiddel."),
    ("Hoe lang gaat een pruik mee?",
     "De bronnen verschillen: van ongeveer 3 tot 9 maanden voor synthetische pruiken en van ongeveer 9 maanden tot 3 of 4 jaar voor echt haar, afhankelijk van dragen en verzorging. Echt haar gaat meestal langer mee."),
    ("Groeit mijn haar na chemotherapie hetzelfde terug?",
     "In het begin vaak niet. Het nieuwe haar kan fijner, krulliger of steiler zijn, of een andere kleur hebben, en die veranderingen zijn bijna altijd tijdelijk. Bij een klein aantal mensen kan de haaruitval blijvend zijn."),
]

ALOPECIA_BODY = """
<h2>De vormen in het kort</h2>
<p>Alopecia areata is een auto-immuunaandoening: het afweersysteem valt de haarzakjes aan, meestal met ronde kale plekken op het hoofd als gevolg. Ook de baard, wenkbrauwen, wimpers en het lichaam kunnen getroffen worden. Er ontstaat geen littekenweefsel, dus de haarzakjes kunnen nog steeds haar aanmaken. <b>Alopecia totalis</b> is het verlies van al het hoofdhaar; <b>alopecia universalis</b> is het verlies van het haar op hoofd, gezicht en lichaam, en is zeldzaam (American Academy of Dermatology).</p>
<p>Niemand kan het verloop voorspellen. De National Alopecia Areata Foundation zegt dat haaruitval en hergroei niet te voorspellen zijn, en de British Association of Dermatologists merkt op dat de meeste mensen nieuwe episodes krijgen. Haar cijfers: bij beperkt haarverlies groeit het haar bij ongeveer 4 op de 5 mensen binnen een jaar volledig terug zonder behandeling; is aan het begin meer dan de helft van het haar weg, of op enig moment al het haar, dan is de kans op volledig herstel ongeveer 1 op 10. Terugkomend haar is in het begin vaak wit.</p>
<p>Een pruik behandelt alopecia niet, en niets op deze pagina is behandeladvies. Wat de dermatologen wel zeggen, is dat sommige mensen liever een pruik dragen terwijl ze op herstel wachten, en dat een pruik voor sommige patiënten een wezenlijk deel is van zich weer zichzelf voelen.</p>

<h2>Volledige pruik, topper of camouflage</h2>
<ul>
<li><b>Plekken, licht haarverlies:</b> haarvezels (die hebben wat haar nodig om aan te hechten), hoofdhuidpoeders en uitgroeisprays kunnen plekken verbergen. Ze behandelen de haaruitval niet (NAAF).</li>
<li><b>Haarverlies op de kruin of gedeeltelijk:</b> een topper, een gedeeltelijk haarstuk dat met kammetjes aan uw eigen haar wordt vastgezet, gaat op in het haar dat u nog hebt.</li>
<li><b>Uitgebreid of volledig haarverlies:</b> een volledige pruik.</li>
<li><b>Extensions</b> kunnen plekken in lang haar verbergen, maar de British Association of Dermatologists waarschuwt voor te veel trekkracht, die tractiealopecia kan veroorzaken.</li>
</ul>

<h2>Een pruik laten zitten op een kale hoofdhuid</h2>
<p>Zonder haar om aan vast te klemmen, moet een pruik op een andere manier blijven zitten. In de volgorde waarin u het het best kunt proberen:</p>
<ol>
<li><b>Pasvorm.</b> Meet zorgvuldig (zie hieronder). Een pruik die schuift, heeft meestal eerst de verkeerde maat en pas daarna de verkeerde grip.</li>
<li><b>Een grip band.</b> NAAF beschrijft de afwegingen: siliconen grips houden goed op een kale huid, maar sommige dragers vinden ze plakkerig of warm; fluweel is zachter voor een gevoelige hoofdhuid; gaas is koeler maar houdt zonder haar misschien niet goed; een band van fluweel en siliconen combineert comfort en houvast.</li>
<li><b>Een kap die goed vastzit.</b> Medische kappen hebben een zachte voering of een siliconen grip; handgeknoopte kappen zijn het comfortabelst bij volledig haarverlies of een gevoelige hoofdhuid, en het duurst.</li>
<li><b>Tape of lijm</b>, als u nog meer houvast nodig hebt (zie de volgende paragraaf).</li>
</ol>
<p>Hebt u nog wat haar, dan kunnen kleine clipjes die in de pruik zijn genaaid hem op zijn plaats houden. Volgens Alopecia UK hoort een goed passende pruik ook bij sport en harde wind stevig te voelen.</p>

<h2>Tape en lijm, veilig gebruikt</h2>
<ul>
<li>"Test nieuwe producten altijd eerst op een klein stukje huid", adviseert NAAF: breng een kleine hoeveelheid op uw huid aan en let op irritatie door kleefmiddelen, clipjes of nikkel.</li>
<li>Maak de hoofdhuid voor het aanbrengen schoon en droog. Breng een dun laagje lijm aan langs de haarlijn, laat het kleverig worden en druk de lace dan van het midden naar buiten aan (NAAF).</li>
<li>Gebruik om te verwijderen een remover voor pruikenlijm (of 91% alcohol, waarvan NAAF opmerkt dat het een gevoelige hoofdhuid kan irriteren), wacht een minuut of twee en veeg voorzichtig af. Verwijder tape na elke keer dragen.</li>
<li>Voor zwemmen houden waterbestendige lijm of dubbelzijdige tape beter.</li>
</ul>

<h2>Wat vacuümpruiken zijn, en waarom ze niet op AliExpress staan</h2>
<p>Een vacuümpruik (zuigpruik) wordt op maat gemaakt naar een mal of scan van uw hoofd en blijft zitten door zuigkracht, zonder tape of lijm. NAAF zegt dat ze meestal duizenden dollars kosten, en Alopecia UK noemt ongeveer £3.000. Ze vragen een volledig haarloze hoofdhuid en regelmatig onderhoud, en u mag er niet in slapen. Het zijn op maat gemaakte prothesen van gespecialiseerde makers. Een pruik van een marktplaats met een siliconen strip of een kap met siliconen voering is geen vacuümpruik, wat de advertentie ook beweert.</p>

<h2>Warmte en zweet</h2>
<p>De suggesties van NAAF voor warm weer en sporten: een kortere pruik met minder haardichtheid; een eenvoudige kap met tressen of een monofilament scheiding, die meer lucht doorlaten; en een grip van gaas. Halo- of "hat fall"-pruiken, met alleen haar rondom aan de zijkanten en gedragen onder een hoed, zijn de koelste keuze. Dunne, huidachtige randen en siliconen kappen zien er natuurlijk uit, maar kunnen warm worden omdat het materiaal niet ademt.</p>

<h2>Meten</h2>
<p>Uit de gids van NAAF: de omtrek is het belangrijkst. Begin bij de haarlijn ongeveer vier vingers boven uw wenkbrauwen, ga net boven de oren langs naar de nek en weer rond, nauwsluitend met ruimte voor een vinger. Meet ook van voor naar de nek, van oor tot oor over de bovenkant en van slaap tot slaap achterlangs. Zit u tussen twee maten, neem dan de grotere: een pruik is makkelijker kleiner te maken dan groter. Alopecia UK voegt toe dat een pruik die "op een pruik lijkt" vaak gewoon te groot is, en dat verstelbare bandjes maar zoveel kunnen doen. Petite en grote maten zijn moeilijker te vinden.</p>

<h2>Synthetisch, hittebestendig of echt haar</h2>
<ul>
<li><b>Gewoon synthetisch</b> (NAAF): in model geleverd, vriendelijker voor uw portemonnee, kan tegen vochtigheid, meestal niet met hitte te stylen, ongeveer 4 tot 6 maanden dagelijks dragen, en kan glanzend ogen.</li>
<li><b>Hittebestendig synthetisch:</b> beperkt met hitte te stylen, maar wordt pluizig door wrijving tegen kragen, sjaals en hoofdsteunen in de auto.</li>
<li><b>Echt haar:</b> de natuurlijkste uitstraling; te knippen, te verven en te stylen; vraagt de meeste verzorging, reageert het sterkst op vochtigheid, droogt langzaam en kan met goede zorg jaren meegaan.</li>
</ul>
<p>Wat is koeler of lichter? De organisaties spreken elkaar tegen, dus we gaan niet doen alsof we het weten. In de praktijk hangt het comfort meer af van de kap en de haardichtheid dan van de vezel.</p>

<h2>De pruik verzorgen</h2>
<p>NAAF raadt aan om na elke 10 tot 14 keer dragen te wassen. Synthetisch: koel water en producten voor synthetische pruiken, aan de lucht laten drogen, en alleen hitte als de pruik als hittebestendig is aangeduid. Echt haar: sulfaatvrije shampoo, een hittebeschermer voor het stylen, bewaren op een standaard, en niet in slapen of douchen.</p>

<h2>De hoofdhuid verzorgen</h2>
<ul>
<li>Was een paar keer per week met een milde, sulfaatvrije reiniger; gebruik een ongeparfumeerde vochtinbrengende crème als de huid droog is of jeukt (NAAF).</li>
<li>Een zacht onderkapje onder de pruik vermindert wrijving.</li>
<li>Buiten raadt de American Academy of Dermatology op onbedekte huid een breedspectrum, waterbestendige zonnebrandcrème met SPF 30 of hoger aan, elke 2 uur opnieuw aangebracht en na zweten of zwemmen, of een hoed of pruik.</li>
<li>Haar waarschuwt u normaal gesproken voordat u uw hoofd stoot: let zonder haar op lage deuren, kastjes en takken (British Association of Dermatologists).</li>
</ul>

<h2>Wenkbrauwen en wimpers</h2>
<ul>
<li><b>Wenkbrauwen:</b> potloden, poeders en sjablonen (test de tint eerst op een klein stukje), tijdelijke wenkbrauwtransfers, of wenkbrauwpruikjes: kleine haarstukjes die op de wenkbrauwboog worden gelijmd.</li>
<li><b>Semipermanente wenkbrauwen:</b> volgens NAAF gaat microblading ongeveer 18 tot 24 maanden mee, kan het littekens geven en is het niet voor elk huidtype ideaal; kies een behandelaar met veel ervaring.</li>
<li><b>Wimpers:</b> strip- of clusterwimpers (lichtere zitten prettiger), of magnetische wimpers met magnetische eyeliner, waarvoor geen lijm nodig is. Gebruikt u wimperlijm, dan raadt NAAF een latexvrije lijm aan die gemaakt is voor gevoelige ogen, en een remover in plaats van trekken.</li>
<li>Zonder wenkbrauwen en wimpers zijn de ogen minder beschermd: een bril, een hoed of een zweetband helpt (American Academy of Dermatology).</li>
</ul>

<h2>Online kopen zonder spijt</h2>
<p>Voor een eerste pruik raadt Alopecia UK een pruikensalon aan voor advies over maat en pasvorm, en NAAF stelt een medische of onafhankelijke pruikenzaak voor waar u pruiken kunt passen. Toch kopen veel mensen online, vooral een tweede pruik of een pruik voor elke dag. De checklist van NAAF voor online kopen:</p>
<ul>
<li>Een verkoper met een duidelijk retourbeleid en klantenservice. Vraag vooraf naar kosten bij terugsturen; op maat gemaakte pruiken kunnen vaak niet terug.</li>
<li>Recensies van buiten de eigen pagina van de verkoper, en echte foto's en video's van klanten. Pruiken lijken zelden op hun stockfoto's.</li>
<li>Wees op uw hoede voor "echt haar" tegen een verdacht lage prijs. Alopecia UK waarschuwt dat zulke pruiken volledig synthetisch kunnen zijn of weinig echt haar kunnen bevatten.</li>
</ul>

<h2>Hulp bij de kosten</h2>
<p>In Nederland valt een pruik bij kaalheid door een medische aandoening, zoals alopecia, onder de basisverzekering, tot een maximumbedrag en onder voorwaarden van uw zorgverzekeraar. In België betaalt het ziekenfonds een vast bedrag terug bij alopecia areata als meer dan 30% van de oppervlakte is aangetast en de behandelende dermatoloog de aanvraag invult. Een vergoeding is nooit vanzelfsprekend en de regels verschillen per land, dus we hebben ze een voor een nagekeken op officiële bronnen: zie <a href=\"""" + NL_COV + """\">pruik vergoed in Nederland</a> en <a href=\"""" + BE_COV + """\">terugbetaling van een pruik in België</a>.</p>

<h2>Steun</h2>
<p>U hoeft dit niet alleen uit te zoeken. NAAF organiseert steungroepen in de Verenigde Staten; Alopecia UK heeft lokale en online groepen; en de British Association of Dermatologists merkt op dat uw arts u kan doorverwijzen naar een counselor of lotgenotencontact.</p>
"""

ALOPECIA_FAQ = [
    ("Welke pruik is het best bij alopecia totalis of universalis?",
     "Een pruik die goed past en blijft zitten zonder haar om aan vast te klemmen: een verstelbare kap, een zacht onderkapje en een grip band, met tape of lijm alleen als het nodig is. Handgeknoopte kappen zijn het comfortabelst op een kale hoofdhuid, maar ook het duurst (NAAF)."),
    ("Hoe voorkom ik dat mijn pruik schuift als ik geen haar heb?",
     "Controleer eerst de pasvorm, gebruik dan een grip band (siliconen houdt het best, fluweel is het zachtst), kies een kap die goed vastzit en gebruik tape of lijm pas na een test op een klein stukje huid (NAAF)."),
    ("Kan ik een vacuümpruik op AliExpress kopen?",
     "Nee. Vacuümpruiken zijn op maat gemaakte prothesen van gespecialiseerde makers die duizenden kosten (NAAF; Alopecia UK noemt ongeveer £3.000). Een advertentie met een siliconen strip is geen vacuümpruik."),
    ("Groeit mijn haar terug bij alopecia areata?",
     "Dat is niet te voorspellen. Volgens de British Association of Dermatologists groeit het haar bij ongeveer 4 op de 5 mensen met beperkt haarverlies binnen een jaar volledig terug, maar bij uitgebreid of volledig haarverlies is de kans op volledig herstel ongeveer 1 op 10. Vraag een dermatoloog naar uw eigen situatie."),
    ("Behandelt een pruik of topper alopecia?",
     "Nee. Een pruik, topper, haarvezels of poeders bedekken haarverlies; ze behandelen het niet."),
    ("Is een goedkope pruik van echt haar wel echt haar?",
     "Niet altijd. Alopecia UK en NAAF waarschuwen dat heel goedkope pruiken van “echt haar” synthetisch kunnen zijn of weinig echt haar kunnen bevatten. Bekijk echte foto's van kopers, recensies en het retourbeleid."),
]

NL_BODY = """
<h2>Kort antwoord</h2>
<div class="callout"><p>Ja: de basisverzekering vergoedt een pruik (haarwerk) als u geheel of gedeeltelijk kaal bent door een medische aandoening of een medische behandeling, zoals chemotherapie of alopecia. In 2026 is dat maximaal € 497,50; wat de pruik meer kost, betaalt u zelf, en het vergoede deel valt onder uw verplicht eigen risico. De belangrijkste voorwaarde: uw zorgverzekeraar bepaalt bij welke leverancier u de pruik koopt en of u vooraf toestemming nodig hebt.</p></div>

<h2>Wie betaalt en hoeveel</h2>
<div class="table-wrap"><table>
<thead><tr><th>Regeling</th><th>Bedrag</th><th>Voorwaarden</th></tr></thead>
<tbody>
<tr><td>Basisverzekering (Regeling zorgverzekering art. 2.8 en 2.33), 2026</td><td>Maximaal € 497,50; boven dat bedrag betaalt u het verschil zelf (eigen bijdrage)</td><td>Gehele of gedeeltelijke kaalheid door een medische aandoening of behandeling. Het vergoede deel valt onder het verplicht eigen risico. Niet vergoed volgens het Zorginstituut: gewone mannelijke kaalheid (alopecia androgenetica), het maken en verzorgen van de pruik, en hoedjes of mutsjes.</td></tr>
<tr><td>Basisverzekering, 2027</td><td>€ 571,50 aangekondigd</td><td>Staat in de toekomstige wettekst per 1 januari 2027, die volgens wetten.overheid.nl voor de inwerkingtreding nog kan wijzigen.</td></tr>
<tr><td>Voorbeeld van één verzekeraar: de VGZ-groep, 2026 (VGZ, IZA, IZZ, UMC, Univé, UC, Gewoon ZEKUR)</td><td>Gebruikstermijn 1 jaar; een reservepruik eens per 5 jaar, maximaal € 497,50, als die redelijkerwijs nodig is</td><td>Voorgeschreven door een medisch specialist, physician assistant, verpleegkundig specialist of oncologieverpleegkundige. Leverancier met SEMH-erkenning (HWK) of een door ANKO erkende haarwerkspecialist. Eigen risico vanaf 18 jaar.</td></tr>
<tr><td>Aanvullende verzekering</td><td>Verschilt per verzekeraar en polis</td><td>Niet gecontroleerd op een officieel polisdocument: vraag het uw verzekeraar.</td></tr>
</tbody>
</table></div>
<p>De regels van de VGZ-groep gelden alleen voor die verzekeraars. Volgens het Zorginstituut bepaalt elke verzekeraar zelf welke zorgaanbieder de zorg levert, dus andere verzekeraars kunnen andere eisen stellen.</p>
<p>Het Zorginstituut adviseerde op 8 mei 2025 om het maximumbedrag te verhogen naar € 560 of € 700, met een voorkeur voor € 700. De minister zei dat daar voor 2026 geen budget voor was en dat 2027 werd bekeken. In de wettekst voor 2027 staat € 571,50.</p>

<h2>Zo vraagt u de vergoeding aan, stap voor stap</h2>
<ol>
<li>Bespreek het met uw behandelend arts. Volgens het Zorginstituut beoordeelt de behandelend arts of u in aanmerking komt.</li>
<li>Zoek het reglement hulpmiddelen van uw eigen zorgverzekeraar op: wie mag voorschrijven, bij welke leveranciers u terechtkunt en of u vooraf toestemming nodig hebt. Bij de VGZ-groep is toestemming vooraf bij een gecontracteerde leverancier nodig voor vrouwen die binnen de gebruikstermijn vervangen en voor mannen altijd; bij een niet-gecontracteerde leverancier altijd.</li>
<li>Vraag zo nodig die toestemming aan voordat u koopt.</li>
<li>Kies uw pruik bij een leverancier die aan de eisen van uw verzekeraar voldoet.</li>
<li>Reken op een eigen bijdrage als de pruik meer kost dan € 497,50, en op uw eigen risico voor het vergoede deel. Vraag de leverancier of hij de rekening rechtstreeks naar uw verzekeraar stuurt of dat u die zelf moet indienen.</li>
</ol>

<h2>Online of in het buitenland kopen</h2>
<p>Geen enkele wettekst die we lazen gaat over een pruik die online of bij een verkoper in het buitenland is gekocht. De verzekeraars stellen wel eisen aan de leverancier. Bij de VGZ-groep moet dat in 2026 een leverancier met SEMH-erkenning (HWK) of een door ANKO erkende haarwerkspecialist zijn. Een algemene online marktplaats zoals AliExpress voldoet niet aan die eis zoals hij er staat, dus reken er niet op dat zo'n pruik daar wordt vergoed. De eisen van andere verzekeraars hebben we niet gecontroleerd. Een pruik die u online koopt, kan wel zinvol zijn als reservepruik of als pruik die u zelf betaalt.</p>

<h2>Goede doelen en andere hulp</h2>
<p>We hebben goede doelen in Nederland niet op primaire bronnen gecontroleerd, dus we noemen er hier geen. Vraag bij uw ziekenhuis of uw zorgverzekeraar naar andere hulp, en kijk in uw aanvullende verzekering of die iets bijdraagt.</p>

<h2>Wat we niet konden bevestigen</h2>
<ul>
<li>Welke leveranciers, voorschrijvers en toestemmingsregels gelden bij andere verzekeraars, zoals Zilveren Kruis, CZ, Menzis, DSW en ONVZ: vraag het uw eigen verzekeraar.</li>
<li>Hoeveel de VGZ-groep vergoedt bij een niet-gecontracteerde leverancier (dat staat in artikel 1.4 van de polisvoorwaarden, dat we niet hebben gelezen): vraag het uw verzekeraar.</li>
<li>Wat aanvullende verzekeringen voor een pruik vergoeden.</li>
<li>Of een pruik die bij een verkoper in het buitenland is gekocht ooit wordt vergoed: vraag het vóór uw aankoop.</li>
<li>Het bedrag voor 2027 (€ 571,50) staat in een toekomstige tekst en kan nog wijzigen.</li>
</ul>
"""

NL_FAQ = [
    ("Wordt een pruik vergoed door de zorgverzekering?",
     "Ja, uit de basisverzekering, als u geheel of gedeeltelijk kaal bent door een medische aandoening of behandeling, zoals chemotherapie of alopecia. Uw zorgverzekeraar bepaalt de voorwaarden, zoals de leverancier en of u vooraf toestemming nodig hebt."),
    ("Hoeveel vergoedt de basisverzekering voor een pruik in 2026?",
     "Maximaal € 497,50. Kost de pruik meer, dan betaalt u het verschil zelf als eigen bijdrage (Regeling zorgverzekering art. 2.33)."),
    ("Gaat een pruik van mijn eigen risico af?",
     "Ja. Volgens het Zorginstituut vallen de kosten van haarwerken onder het verplicht eigen risico; dat geldt voor het vergoede deel, niet voor de eigen bijdrage boven het maximum."),
    ("Wordt een pruik van AliExpress of een andere webwinkel vergoed?",
     "Reken er niet op. Verzekeraars stellen eisen aan de leverancier; bij de VGZ-groep moet dat een SEMH-erkende (HWK) of door ANKO erkende haarwerkspecialist zijn. Geen wettekst die we lazen gaat over aankopen in het buitenland. Vraag het uw verzekeraar voordat u koopt."),
    ("Wat verandert er in 2027?",
     "In de toekomstige wettekst per 1 januari 2027 staat een maximum van € 571,50. Die tekst kan voor de inwerkingtreding nog wijzigen."),
    ("Wordt een pruik vergoed bij gewone mannelijke kaalheid?",
     "Nee. Volgens het Zorginstituut valt gewone mannelijke kaalheid (alopecia androgenetica) niet onder de vergoeding."),
]

BE_BODY = """
<h2>Kort antwoord</h2>
<div class="callout"><p>De verplichte ziekteverzekering betaalt via uw ziekenfonds € 180 terug voor een pruik bij volledige kaalheid door chemotherapie of radiotherapie, of bij alopecia areata of littekenalopecia over meer dan 30% van de oppervlakte, en € 270 bij littekenalopecia door radiotherapie. Kiest u in plaats daarvan hoofdbedekking, dan is dat maximaal € 120 voor maximaal drie accessoires; beide samen kan niet. De belangrijkste voorwaarde: de aanvraag wordt ingevuld door uw behandelend arts of dermatoloog, samen met een bewijs van betaling, en de terugbetaling is nooit hoger dan wat u echt betaald hebt.</p></div>

<h2>Wie betaalt en hoeveel</h2>
<div class="table-wrap"><table>
<thead><tr><th>Regeling</th><th>Bedrag</th><th>Voorwaarden</th></tr></thead>
<tbody>
<tr><td>Verplichte ziekteverzekering (RIZIV), pruik, voorwaarden in werking sinds 1 maart 2025</td><td>€ 180 bij indicatie 1, 2 of 3; € 270 bij indicatie 4</td><td>1: volledige kaalhoofdigheid door radiotherapie en/of antimitotische chemotherapie. 2: alopecia areata over meer dan 30% van de oppervlakte. 3: littekenalopecia (fysisch-chemische, traumatische of ontstekingsoorzaak) over meer dan 30%. 4: littekenalopecia door radiotherapie. Nooit meer dan het bedrag dat u werkelijk betaald hebt.</td></tr>
<tr><td>Verplichte ziekteverzekering (RIZIV), hoofdbedekking</td><td>Maximaal € 120, voor maximaal drie accessoires</td><td>Voor indicaties 1 tot 4. Kan niet gecumuleerd worden met de terugbetaling van een pruik.</td></tr>
<tr><td>Voorbeeld van een extra voordeel van een ziekenfonds: Partenamut</td><td>Nog een tegemoetkoming van hetzelfde bedrag</td><td>Alleen als de verplichte verzekering eerst betaalt, en alleen in België. Volgens de Franstalige pagina van Partenamut, die geen datum vermeldt: controleer het bij het ziekenfonds zelf.</td></tr>
<tr><td>Stichting tegen Kanker, financiële hulp</td><td>Maximaal € 1.000 per jaar per patiënt, maximaal twee opeenvolgende jaren</td><td>Afhankelijk van het inkomen, alleen voor kosten die na de verplichte en de aanvullende verzekering overblijven; pruiken en andere hoofdbedekking komen in aanmerking. Aanvraag alleen via een maatschappelijk werker.</td></tr>
</tbody>
</table></div>

<h2>Zo vraagt u de terugbetaling aan, stap voor stap</h2>
<ol>
<li>Ga na of u onder een van de vier indicaties valt (zie de tabel).</li>
<li>Laat de aanvraag invullen door uw behandelend arts bij kaalheid door chemotherapie of radiotherapie, of door uw behandelend dermatoloog bij alopecia areata of littekenalopecia.</li>
<li>Kies een pruik of hoofdbedekking, niet allebei, en bewaar een afdoend bewijs van betaling.</li>
<li>Bezorg de aanvraag en het betalingsbewijs aan uw ziekenfonds.</li>
<li>Vraag uw ziekenfonds of het via de aanvullende verzekering nog iets bijpast.</li>
<li>Blijft er een bedrag over en is uw inkomen beperkt, vraag dan een maatschappelijk werker naar de financiële hulp van Stichting tegen Kanker.</li>
</ol>
<p>Een nieuwe terugbetaling: bij kaalheid door chemotherapie of radiotherapie alleen na een nieuwe volledige kaalheid door een nieuwe behandeling, en ten vroegste twee jaar na de datum van de eerste factuur van de vorige levering. Bij de andere indicaties na twee jaar, gerekend vanaf de eerste factuur.</p>

<h2>Online of in het buitenland kopen</h2>
<p>De voorwaarden van het RIZIV stellen geen eis aan het soort verkoper en zeggen niets over online of buitenlandse aankopen; ze vragen wel een afdoend bewijs van betaling. Of een factuur van een buitenlandse online marktplaats zoals AliExpress door uw ziekenfonds als bewijs wordt aanvaard, staat in geen enkele bron die we lazen. Vraag dat dus aan uw ziekenfonds voordat u koopt. Het extra voordeel van Partenamut geldt volgens die ziekenfondspagina alleen in België. Een pruik die u online koopt, kan wel zinvol zijn als reservepruik of als pruik die u zelf betaalt.</p>

<h2>Goede doelen en andere hulp</h2>
<p>Stichting tegen Kanker geeft financiële hulp die afhangt van het inkomen. Een pruik of andere hoofdbedekking komt in aanmerking, maar pas nadat de verplichte en de aanvullende verzekering hebben betaald. Het gaat om maximaal € 1.000 per jaar per patiënt, gedurende maximaal twee opeenvolgende jaren; na een herval of een nieuwe kanker kan dat opnieuw beginnen. U kunt de hulp niet zelf aanvragen: dat gebeurt via een maatschappelijk werker van uw ziekenfonds, van het ziekenhuis of van het OCMW, via financialhelp.cancer.be.</p>
<p>Ook ziekenfondsen hebben eigen extra voordelen, maar de bedragen verschillen per ziekenfonds en per product. Behalve bij Partenamut hebben we ze niet kunnen controleren.</p>

<h2>Wat we niet konden bevestigen</h2>
<ul>
<li>Of een factuur van een buitenlandse webwinkel of marktplaats als bewijs van betaling wordt aanvaard: vraag het vóór uw aankoop aan uw ziekenfonds.</li>
<li>De extra voordelen van andere ziekenfondsen, zoals CM, Solidaris en Helan: vraag het uw eigen ziekenfonds.</li>
<li>De Partenamut-pagina vermeldt geen datum: controleer of het voordeel nog geldt.</li>
<li>Geen enkele RIZIV-tekst die we lazen gaat over pruiken die online of in het buitenland zijn gekocht.</li>
</ul>
"""

BE_FAQ = [
    ("Hoeveel betaalt het ziekenfonds terug voor een pruik?",
     "€ 180 bij volledige kaalheid door chemotherapie of radiotherapie, bij alopecia areata over meer dan 30% van de oppervlakte of bij littekenalopecia over meer dan 30%, en € 270 bij littekenalopecia door radiotherapie. Nooit meer dan wat u werkelijk betaald hebt."),
    ("Wie vult de aanvraag voor een pruik in?",
     "Uw behandelend arts bij kaalheid door chemotherapie of radiotherapie, en uw behandelend dermatoloog bij alopecia areata of littekenalopecia. U voegt een bewijs van betaling toe."),
    ("Krijg ik zowel een pruik als mutsjes of sjaals terugbetaald?",
     "Nee. U krijgt maximaal € 180 of € 270 voor een pruik, of maximaal € 120 voor hoofdbedekking (maximaal drie accessoires), maar die bedragen kunnen niet gecumuleerd worden."),
    ("Wanneer kan ik een nieuwe pruik terugbetaald krijgen?",
     "Ten vroegste twee jaar na de eerste factuur van de vorige levering. Bij chemotherapie of radiotherapie bovendien alleen na een nieuwe volledige kaalheid door een nieuwe behandeling."),
    ("Wordt een pruik die ik online of op AliExpress koop terugbetaald?",
     "Dat is niet bevestigd. De RIZIV-voorwaarden noemen geen soort verkoper en zeggen niets over online of buitenlandse aankopen. Vraag uw ziekenfonds vóór de aankoop of een factuur van een buitenlandse marktplaats als bewijs van betaling wordt aanvaard."),
    ("Krijg ik een pruik terugbetaald bij alopecia areata?",
     "Ja, als meer dan 30% van de oppervlakte is aangetast en uw behandelend dermatoloog de aanvraag invult: dan gaat het om € 180."),
]

ARTICLES = [
    dict(
        key="chemo",
        slug="pruik-bij-chemotherapie",
        title="Een pruik kiezen tijdens chemotherapie: moment, maat, kleur en verzorging",
        h1="Een pruik kiezen tijdens chemotherapie",
        desc="Wanneer u een pruik kiest, hoe u uw kleur treft, waarom uw hoofdmaat verandert, welke kap het zachtst is en hoe u online koopt zonder spijt. Getoetst aan de adviezen van kankerorganisaties.",
        lede="Uw haar verliezen door een behandeling is zwaar, en een pruik kiezen terwijl u met al het andere bezig bent, kan voelen als een taak te veel. Deze gids zet op een rij wat de American Cancer Society, het National Cancer Institute, Cancer Research UK, Macmillan, Breastcancer.org en Look Good Feel Better echt adviseren, zodat u één keer en goed kunt kiezen.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy"),
        shop=[("Korte pixiepruiken", "pixie cut wig human hair"), ("Bobpruiken", "bob wig human hair"), ("Pruiken met pony", "wig with bangs human hair"),
              ("Hoeden met haar", "hat with hair attached"), ("Zachte katoenen mutsjes", "chemo cap cotton"), ("Onderkapjes voor pruiken", "wig cap liner"),
              ("Grip bands voor pruiken", "wig grip band"), ("Satijnen slaapmutsjes", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="pruik-bij-alopecia",
        title="Pruiken bij alopecia: pasvorm, grip, lijm en hoofdhuidverzorging",
        h1="Pruiken bij alopecia: wat blijft zitten, wat is comfortabel, wat kunt u beter vermijden",
        desc="Hoe een pruik op een kale hoofdhuid blijft zitten, grip band, tape of lijm, toppers bij gedeeltelijk haarverlies, wenkbrauwen en wimpers, en veilig online kopen. Gebaseerd op NAAF, Alopecia UK en dermatologen.",
        lede="Bij alopecia is een pruik geen modekeuze en ook geen behandeling: het is een manier om uzelf te blijven terwijl u leeft met een onvoorspelbare aandoening. Deze gids bundelt de praktische adviezen van de National Alopecia Areata Foundation, Alopecia UK, de American Academy of Dermatology en de British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl"),
        shop=[("Pruiken zonder lijm", "glueless wig human hair"), ("Haartoppers", "hair topper human hair"), ("Korte bobpruiken", "bob wig human hair"),
              ("Grip bands voor pruiken", "wig grip band"), ("Onderkapjes voor pruiken", "wig cap liner"), ("Magnetische wimpers", "magnetic eyelashes"),
              ("Haarsystemen voor mannen", "toupee hair system")],
    ),
    dict(
        key="coverage",
        region="nl-NL",
        slug="pruik-vergoeding-nederland",
        title="Pruik vergoed in Nederland: wat betaalt de basisverzekering in 2026?",
        h1="Pruik vergoed door de zorgverzekering in Nederland (2026)",
        desc="Wat de basisverzekering in Nederland vergoedt voor een pruik bij chemotherapie of alopecia: maximaal € 497,50 in 2026, eigen bijdrage, eigen risico, leveranciers en online kopen. Gecontroleerd op de wettekst.",
        lede="Verliest u uw haar door een ziekte of een medische behandeling, dan betaalt de basisverzekering mee aan een pruik. Hier staat wat de Regeling zorgverzekering en het Zorginstituut zeggen, met als voorbeeld de regels van één verzekeraarsgroep, en wat dat betekent als u een pruik online wilt kopen.",
        body=NL_BODY,
        faq=NL_FAQ,
        sources=src("rzv_2026", "rzv_2027", "zin_pruik", "zin_advies", "vgz_2026"),
        shop=[("Pruiken met pony", "wig with bangs human hair"), ("Korte bobpruiken", "bob wig human hair"), ("Korte pixiepruiken", "pixie cut wig human hair"),
              ("Haartoppers", "hair topper human hair"), ("Zachte katoenen mutsjes", "chemo cap cotton"), ("Onderkapjes voor pruiken", "wig cap liner")],
    ),
    dict(
        key="coverage",
        region="nl-BE",
        slug="pruik-terugbetaling-belgie",
        title="Pruik terugbetaald in België: wat betaalt het ziekenfonds (RIZIV)?",
        h1="Terugbetaling van een pruik in België: RIZIV, ziekenfonds en Stichting tegen Kanker",
        desc="Wat het ziekenfonds in België terugbetaalt voor een pruik bij chemotherapie, radiotherapie of alopecia: € 180 of € 270, hoofdbedekking tot € 120, wie de aanvraag invult en online kopen. Gecontroleerd op de RIZIV-voorwaarden.",
        lede="In België betaalt de verplichte ziekteverzekering een vast bedrag terug voor een pruik of hoofdbedekking, maar alleen bij bepaalde oorzaken van haarverlies. Hier staat wat de voorwaarden van het RIZIV zeggen, wat ziekenfondsen en Stichting tegen Kanker daarbovenop kunnen doen, en wat dat betekent als u een pruik online wilt kopen.",
        body=BE_BODY,
        faq=BE_FAQ,
        sources=src("riziv_pdf", "riziv_page", "stk_help"),
        shop=[("Korte pixiepruiken", "pixie cut wig human hair"), ("Bobpruiken", "bob wig human hair"), ("Pruiken met pony", "wig with bangs human hair"),
              ("Hoeden met haar", "hat with hair attached"), ("Zachte katoenen mutsjes", "chemo cap cotton"), ("Onderkapjes voor pruiken", "wig cap liner")],
    ),
]
