# -*- coding: utf-8 -*-
"""German hair loss guides (2026-12-05): chemo + alopecia translations and coverage for Germany, Switzerland, Austria."""
# Facts: ae-hair-search/outreach_kit/research_hairloss_2026-12/guidance_chemo_alopecia.md and coverage_de_ch_at.md.
# Rules kept: formal "Sie", no treatment claims, both BAD figures together, no phone numbers, marketplace wigs never
# called medical wigs or reimbursable. The de-CH article uses Swiss spelling (ss instead of sz).

S = {  # sources, all read 5 December 2026
    "acs_wig": ("American Cancer Society: Perücken bei Haarausfall (englisch, überarbeitet 5.9.2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society: Haarausfall (englisch, überarbeitet 20.12.2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society: Den richtigen Hut wählen (englisch, überarbeitet 5.9.2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute: Haarausfall und Krebsbehandlung (englisch, geprüft 15.1.2020)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK: Haarausfall und dünner werdendes Haar (englisch, geprüft 5.8.2026)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK: Perücken und andere Kopfbedeckungen (englisch, geprüft 28.4.2026)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan: Perücken bei Krebsbehandlung (englisch, in Überarbeitung seit 1.12.2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan: Haarausfall (englisch, in Überarbeitung seit 1.12.2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan: Kopfhautkühlung (englisch, in Überarbeitung seit 1.12.2026)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org: Perücken (englisch, aktualisiert 25.7.2024)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better: Perücken (englisch)", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS: Haarausfall (englisch, geprüft 24.1.2024)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology: Alopecia areata (englisch, aktualisiert 30.8.2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology: Alopecia areata, Selbstfürsorge (englisch, aktualisiert 30.8.2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation: Alopecia areata (englisch)", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF: Perücken und Topper, die Grundlagen (englisch)", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF: Perücken und Topper kaufen, pflegen und tragen (englisch)", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF: Kopfhautpflege und Kaschieren (englisch)", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF: Augenbrauen, Hilfsmittel und Techniken (englisch)", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF: Wimpern, Hilfsmittel und Techniken (englisch)", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF: Informationen zu Perücken (englisch)", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF: Selbsthilfegruppen (englisch)", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists: Patienteninformation Alopecia areata (englisch, April 2024)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK: Perücken (englisch, aktualisiert 28.1.2026) und Guide to Wigs", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK: Selbsthilfegruppe finden (englisch)", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
}


def src(*keys):
    return [S[k] for k in keys]


BASE = "/de/haarausfall/"
SLUG_DE = "peruecke-krankenkasse-deutschland"
SLUG_CH = "peruecke-iv-ahv-schweiz"
SLUG_AT = "peruecke-oegk-oesterreich"

COUNTRY_LINKS = f"""<ul>
<li><a href="{BASE}{SLUG_DE}">Deutschland: Perücke auf Rezept von der Krankenkasse</a></li>
<li><a href="{BASE}{SLUG_CH}">Schweiz: Perücke von IV und AHV</a></li>
<li><a href="{BASE}{SLUG_AT}">Österreich: Perücke von der ÖGK</a></li>
</ul>"""

CHEMO_BODY = """
<h2>Fallen Ihnen durch die Behandlung die Haare aus?</h2>
<p>Nicht bei jeder Chemotherapie. Cancer Research UK sagt es deutlich: Nur manche Chemotherapie-Medikamente verursachen Haarausfall oder machen das Haar etwas dünner. Manche führen zu vollständigem Haarverlust, manche nur zu dünnerem Haar, manche zu gar keinem. Niedrig dosierte Therapien, Tabletten und wöchentliche Gaben führen seltener zu Haarausfall als hohe Dosen, und zielgerichtete Medikamente und Hormontherapien lassen das Haar meist eher dünner werden, als dass es ganz ausfällt. Ihr onkologisches Behandlungsteam weiß, was bei Ihrer Therapie üblich ist. Fragen Sie dort nach, bevor Sie etwas kaufen.</p>
<p>Wenn die Haare ausfallen, beginnt das meist etwa 2 bis 3 Wochen nach Therapiebeginn, und es geschieht meist nach und nach. Viele Menschen schneiden ihr Haar vorher sehr kurz oder rasieren es ab: Das kann den Ausfall weniger unangenehm machen, gibt ein Gefühl von Kontrolle und erleichtert das Anpassen einer Perücke.</p>

<h2>Wann Sie die Perücke aussuchen</h2>
<p>Die American Cancer Society, Cancer Research UK, Macmillan und Breastcancer.org raten alle dazu, die Perücke nach Möglichkeit auszusuchen, bevor die Haare ausfallen. Farbe und Frisur lassen sich leichter treffen, solange Sie sie noch haben, und Sie haben Zeit, sich an das Tragen zu gewöhnen. Manche tragen die Perücke eine Weile über oder neben dem eigenen Haar, damit sie schon vertraut ist.</p>
<p>Unter Druck setzen müssen Sie sich aber nicht. Sie können eine Perücke genauso gut aussuchen, wenn die Haare schon ausgefallen sind: Nehmen Sie dann einige Fotos Ihrer Frisur aus der Zeit vor der Behandlung mit.</p>

<h2>Die Haarfarbe treffen</h2>
<ul>
<li>Bewahren Sie eine kleine Haarsträhne vom vorderen Oberkopf auf, wo das Haar meist am hellsten ist (American Cancer Society).</li>
<li>Fotografieren Sie Ihre jetzige Frisur von vorn, von der Seite und von hinten.</li>
<li>Vergleichen Sie Farben bei Tageslicht, draußen oder am Fenster, nicht unter Ladenbeleuchtung.</li>
<li>Oft wird ein Farbton empfohlen, der Ihrem eigenen entspricht oder etwas heller ist, weil die Behandlung das Gesicht blasser wirken lassen kann. Die American Cancer Society merkt an, dass Menschen mit schwarzem Haar vielleicht ein dunkles Braun bevorzugen.</li>
</ul>
<p>Online ist die Farbe auf dem Bildschirm nie ganz genau. Bitten Sie den Verkäufer vor der Bestellung um ein Foto der tatsächlichen Farbe bei Tageslicht und klären Sie, was geschieht, wenn sie nicht passt.</p>

<h2>Ihr Kopf kann kleiner werden: Wählen Sie eine verstellbare Passform</h2>
<p>Nach dem Haarausfall kann Ihr Kopf nach den Worten der American Cancer Society „bis zu eine Größe kleiner“ sein, und Macmillan sagt dasselbe: Wenn die Haare ausfallen, brauchen Sie eine kleinere Größe. Eine Perücke, die für volles Haar gekauft wurde, kann später rutschen. Achten Sie deshalb auf eine verstellbare Montur (Bänder oder Klettlaschen im Nacken) und planen Sie eine Unterziehhaube oder ein Haltband ein, um den Unterschied auszugleichen.</p>
<p>So messen Sie nach der American Cancer Society:</p>
<ul>
<li>Machen Sie das Haar vorher nass oder streichen Sie es flach an.</li>
<li>Messen Sie den Kopfumfang, die Strecke vom vorderen Haaransatz bis zum Nacken (von vorn nach hinten) und von Ohr zu Ohr über den Oberkopf.</li>
<li>Ihre Größentabelle, die je nach Marke abweicht: Petite etwa 21 Zoll Umfang (53 cm), Average etwa 21,5 Zoll (55 cm), Large etwa 23 Zoll (58 cm). Viele Perücken lassen sich mit Klettlaschen um bis zu 5 Zoll (13 cm) verstellen.</li>
<li>Liegen Sie zwischen zwei Größen, richten Sie sich nach der Größe, die Ihrem größten Messwert am nächsten kommt.</li>
</ul>
<p>Beim Anprobieren: Der vordere Rand sollte etwa 1 Zoll (2,5 cm) über Ihren natürlichen Haaransatz hinaus sitzen, die Perücke sollte die Ohren frei lassen, und die Ohrlaschen gehören vor die Ohren an die Schläfen. Rutscht sie nach oben, ist sie zu klein. Tragen Sie eine neue Perücke einige Stunden zu Hause, bevor Sie sich entscheiden (Look Good Feel Better).</p>

<h2>Welche Montur am sanftesten ist</h2>
<ul>
<li><b>Lace-Front</b>: ein feiner Tüllrand vorn, der einen natürlich wirkenden Haaransatz ergibt.</li>
<li><b>Monofilament-Oberkopf</b>: ein atmungsaktives Netz am Oberkopf, in das jedes Haar von Hand eingesetzt ist, sodass Sie den Scheitel an mehr als einer Stelle ziehen können.</li>
<li><b>Handgeknüpfte Montur</b>: laut American Cancer Society leicht und atmungsaktiv und für eine empfindliche Kopfhaut während der Chemotherapie geeignet. Sie kostet meist mehr.</li>
</ul>
<p>Breastcancer.org rät zu einer Lace-Front und einem Monofilament-Oberkopf. Die meisten Marktplatz-Perücken sind maschinell gefertigt und haben eine Lace-Front; eine vollständig handgeknüpfte Montur ist im niedrigen Preisbereich seltener. Lesen Sie die Beschreibung der Montur daher genau.</p>

<h2>Kunsthaar oder Echthaar</h2>
<p>Keines von beiden ist „besser“. Kunsthaarperücken kosten weniger, sind fertig frisiert und brauchen weniger Pflege. Echthaarperücken kosten mehr und brauchen mehr Pflege, lassen sich aber wie Ihr eigenes Haar schneiden, frisieren und färben. Die American Cancer Society rät, das zu wählen, womit Sie sich am wohlsten fühlen.</p>
<p>Zwei Dinge sollten Sie wissen:</p>
<ul>
<li><b>Hitze.</b> Gewöhnliche Kunstfaser kann schmelzen oder kraus werden. Halten Sie sie von Föhn, Lockenstab und Glätteisen fern, sofern sie nicht als hitzebeständig gekennzeichnet ist, und ebenso von offenen Backöfen, Herdplatten und offenen Flammen (American Cancer Society).</li>
<li><b>Haltbarkeit.</b> Die Quellen gehen hier weit auseinander. Für Kunsthaarperücken nennen sie 3 bis 9 Monate Tragezeit, für Echthaar etwa 9 Monate bis 3 oder 4 Jahre. Echthaar hält meist länger, aber nehmen Sie einzelne Zahlen mit Vorsicht.</li>
</ul>
<p>Manche haben zwei Perücken, damit immer eine zum Tragen da ist, während die andere gewaschen wird (Macmillan, Cancer Research UK).</p>

<h2>Ein ehrliches Wort zu billigen „Echthaar“-Angeboten</h2>
<p>Alopecia UK und die National Alopecia Areata Foundation warnen beide vor „Echthaar“-Perücken, die online zu extrem niedrigen Preisen verkauft werden: Sie können vollständig aus Kunstfaser bestehen oder nur einen kleinen Anteil Echthaar enthalten, und Katalogfotos sehen der gelieferten Perücke selten ähnlich. Echthaarperücken aus dem Fachgeschäft kosten meist Hunderte oder Tausende (Breastcancer.org nennt etwa 800 bis 3.000 US-Dollar oder mehr). Eine Marktplatz-Perücke ist ein anderes Produkt zu einem anderen Preis. Sie kann eine gute Perücke für jeden Tag oder als Ersatz sein, aber lesen Sie echte Kundenbewertungen mit Fotos, prüfen Sie die Rückgabebedingungen und verlassen Sie sich nicht auf die Beschreibung des Verkäufers.</p>

<h2>Komfort und Kopfhautpflege während der Behandlung</h2>
<ul>
<li>Wenn die Haare ausfallen, kann die Kopfhaut jucken, wund oder druckempfindlich sein und empfindlicher auf Kälte, Wind und Sonne reagieren.</li>
<li>Tragen Sie unter der Perücke eine weiche Unterziehhaube. Macmillan empfiehlt eine dünne Baumwollhaube, die Schweiß aufnimmt; Baumwolle, Bambus und Seide gehören zu den sanftesten Stoffen.</li>
<li>Auf unbedeckter Haut im Freien verwenden Sie ein Breitband-Sonnenschutzmittel mit mindestens Lichtschutzfaktor 30 oder tragen einen Hut (American Cancer Society, National Cancer Institute).</li>
<li>Gehen Sie behutsam mit dem Haar um, das Sie noch haben: ein mildes Shampoo, höchstens zweimal pro Woche (American Cancer Society), eine weiche Bürste, und tupfen Sie das Haar trocken.</li>
<li>Nehmen Sie die Perücke ab, wann immer es geht, nachts und unter der Dusche. Eine weiche Schlafhaube verringert die Reibung am Kissen.</li>
<li><b>Klebeband und Kleber:</b> Macmillan sagt, hypoallergenes doppelseitiges Klebeband könne verwendet werden, aber sprechen Sie vorher mit Ihrer Ärztin, Ihrem Arzt oder dem Pflegeteam, weil die Haut während der Behandlung empfindlich sein kann. Ein gepolstertes Perücken-Haltband ist eine Alternative ganz ohne Kleber.</li>
<li>Ist Ihnen eine Perücke zu warm, hilft ein leichteres, kürzeres Modell oder ein „Halo“ (Haare nur seitlich, unter einem Hut getragen).</li>
</ul>

<h2>Kopfhautkühlung: Fragen Sie Ihr Behandlungsteam</h2>
<p>Bei der Kopfhautkühlung (einer „Kühlhaube“, englisch cold cap) wird die Kopfhaut während der Chemotherapie gekühlt, sodass weniger Medikament die Haarwurzeln erreicht; manche behalten dadurch mehr Haare. Cancer Research UK und Macmillan sagen, dass sie nicht bei allen wirkt, nur bei bestimmten Medikamenten funktioniert und bei Blutkrebs sowie bei Chemotherapie über eine Pumpe oder in Tablettenform meist nicht angeboten wird. Ob sie für Sie in Frage kommt, klären Sie mit Ihrem onkologischen Team, nicht mit einem Geschäft.</p>

<h2>Sie müssen keine Perücke tragen</h2>
<p>Tücher, Turbane, weiche Baumwollmützen, Beanies und Hüte sind genauso richtig, ob statt einer Perücke oder an Tagen, an denen Ihnen die Perücke zu viel ist. Es gibt Hüte und Tücher mit Pony oder angesetzten Haaren und Topper für dünnes Haar am Oberkopf. Manche gehen ohne Kopfbedeckung. Auch Augenbrauen und Wimpern können ausfallen; Macmillan empfiehlt deshalb, Produkte für Brauen und Wimpern im Voraus zu kaufen und den Umgang damit zu üben, solange es Ihnen gut geht.</p>

<h2>Nach der Behandlung</h2>
<p>Die Haare wachsen meist nach. Das National Cancer Institute sagt, sie kämen oft 2 bis 3 Monate nach Ende der Behandlung zurück; Cancer Research UK spricht von 3 bis 6 Monaten. Das erste nachwachsende Haar ist oft anders: feiner, lockiger oder glatter oder in einer anderen Farbe, und diese Veränderungen sind fast immer vorübergehend. Bei einer kleinen Zahl von Menschen kann der Haarausfall dauerhaft sein; Cancer Research UK bringt das vor allem mit dem Medikament Docetaxel in Verbindung. Fragen Sie Ihr Behandlungsteam, womit Sie bei Ihrer Therapie rechnen müssen.</p>

<h2>Hilfe bei den Kosten</h2>
<p>In Deutschland, Österreich und der Schweiz kann ein Teil der Kosten oder ein Betrag bis zu einer Höchstgrenze übernommen werden: von der Krankenkasse, der ÖGK oder der IV und AHV. Das gilt oft nur mit ärztlicher Verordnung, über bestimmte Anbieter oder mit bestimmten Belegen, und es lohnt sich, das vor dem Kauf zu klären. Die Regeln unterscheiden sich stark, deshalb haben wir sie Land für Land an amtlichen Quellen geprüft:</p>
""" + COUNTRY_LINKS + """

<h2>Unterstützung</h2>
<p>Look Good Feel Better bietet kostenlose Workshops online und vor Ort für Menschen in Krebsbehandlung zu den Veränderungen des Aussehens an. In Großbritannien hat Macmillan ein Beratungstelefon und eine Online-Community. In Deutschland informiert die Deutsche Krebshilfe in ihren Blauen Ratgebern auch über Hilfsmittel wie Perücken, in der Schweiz die Krebsliga über Perücken und ihre Finanzierung. Auch der Beratungsdienst für Krebspatienten oder der Perückendienst Ihrer Klinik kann beim Anpassen helfen.</p>
"""

CHEMO_FAQ = [
    ("Fallen bei jeder Chemotherapie die Haare aus?",
     "Nein. Nur manche Chemotherapie-Medikamente verursachen Haarausfall, andere machen das Haar etwas dünner oder gar nichts (Cancer Research UK, American Cancer Society). Fragen Sie Ihr onkologisches Team, was bei Ihrer Therapie üblich ist."),
    ("Wann sollte ich die Perücke für die Chemotherapie kaufen?",
     "Wenn möglich, bevor die Haare ausfallen: Farbe und Frisur lassen sich leichter treffen, und Sie haben Zeit, sich daran zu gewöhnen. Der Haarausfall beginnt meist etwa 2 bis 3 Wochen nach Therapiebeginn. Sie stehen aber nicht unter Druck und können eine Perücke auch danach aussuchen."),
    ("Welche Perückengröße brauche ich, wenn ich meine Haare verliere?",
     "Ohne Haare kann der Kopf bis zu eine Größe kleiner sein (American Cancer Society). Wählen Sie deshalb eine verstellbare Montur und messen Sie mit nassem oder flach angelegtem Haar. Liegen Sie zwischen zwei Größen, richten Sie sich nach Ihrem größten Messwert."),
    ("Darf ich während der Chemotherapie Perückenkleber oder Klebeband benutzen?",
     "Fragen Sie vorher Ihre Ärztin, Ihren Arzt oder das Pflegeteam, weil die Haut empfindlich sein kann (Macmillan). Ein gepolstertes Haltband hält die Perücke ohne Kleber."),
    ("Wie lange hält eine Perücke?",
     "Die Quellen sind sich nicht einig: etwa 3 bis 9 Monate bei Kunsthaar und etwa 9 Monate bis 3 oder 4 Jahre bei Echthaar, je nach Tragen und Pflege. Echthaar hält meist länger."),
    ("Wachsen meine Haare nach der Chemotherapie genauso nach?",
     "Anfangs oft nicht. Das nachwachsende Haar kann feiner, lockiger oder glatter sein oder eine andere Farbe haben; diese Veränderungen sind fast immer vorübergehend. Bei einer kleinen Zahl von Menschen kann der Haarausfall dauerhaft sein."),
]

ALOPECIA_BODY = """
<h2>Die Formen, kurz erklärt</h2>
<p>Alopecia areata (kreisrunder Haarausfall) ist eine Autoimmunerkrankung: Das Immunsystem greift die Haarwurzeln an, meist entstehen runde kahle Stellen auf der Kopfhaut. Betroffen sein können auch Bart, Augenbrauen, Wimpern und Körper. Sie hinterlässt keine Narben, die Haarwurzeln können also wieder Haare bilden. <b>Alopecia totalis</b> ist der Verlust aller Kopfhaare; <b>Alopecia universalis</b> ist der Verlust der Haare an Kopf, Gesicht und Körper und ist selten (American Academy of Dermatology).</p>
<p>Den Verlauf kann niemand vorhersagen. Die National Alopecia Areata Foundation sagt, es gebe keine Möglichkeit, Haarausfall und Nachwachsen vorherzusagen, und die British Association of Dermatologists weist darauf hin, dass die meisten Menschen weitere Schübe haben. Ihre Zahlen: Bei begrenztem Haarverlust wachsen die Haare bei etwa 4 von 5 Menschen innerhalb eines Jahres ohne Behandlung vollständig nach; geht zu Beginn mehr als die Hälfte der Haare verloren oder zu irgendeinem Zeitpunkt alle, liegt die Chance auf vollständige Erholung bei etwa 1 von 10. Nachwachsendes Haar ist anfangs oft weiß.</p>
<p>Eine Perücke behandelt keine Alopezie, und nichts hier ist ein Behandlungsrat. Die Dermatologen sagen aber: Manche tragen lieber eine Perücke, während sie auf die Besserung warten, und für manche Patientinnen und Patienten ist eine Perücke ein wichtiger Teil davon, sich wie sie selbst zu fühlen.</p>

<h2>Vollperücke, Topper oder Kaschieren</h2>
<ul>
<li><b>Kahle Stellen, leichter Haarverlust:</b> Streuhaar (Haarfasern, die etwas Haar zum Anhaften brauchen), Kopfhautpuder und Ansatzsprays können Stellen verdecken. Sie behandeln den Haarausfall nicht (NAAF).</li>
<li><b>Haarverlust am Oberkopf oder teilweise:</b> ein Topper, ein Haarteil, das mit Kämmchen im eigenen Haar befestigt wird und sich mit dem vorhandenen Haar verbindet.</li>
<li><b>Großflächiger oder vollständiger Haarverlust:</b> eine Vollperücke.</li>
<li><b>Extensions</b> können kahle Stellen in langem Haar verdecken, aber die British Association of Dermatologists warnt vor zu viel Zug, der zu Haarausfall durch Zug (Traktionsalopezie) führen kann.</li>
</ul>

<h2>Wie die Perücke auf kahler Kopfhaut hält</h2>
<p>Ohne Haare, an denen man sie befestigen kann, muss eine Perücke anders halten. In der Reihenfolge, in der Sie es versuchen sollten:</p>
<ol>
<li><b>Passform.</b> Messen Sie sorgfältig (siehe unten). Eine Perücke, die rutscht, hat meist zuerst die falsche Größe und erst dann den falschen Halt.</li>
<li><b>Ein Haltband (Grip-Band).</b> Die NAAF beschreibt die Vor- und Nachteile: Silikon hält gut auf nackter Haut, manche empfinden es aber als klebrig oder warm; Samt ist sanfter zu empfindlicher Kopfhaut; Netz ist kühler, hält ohne Haare aber unter Umständen schlecht; ein Band aus Samt und Silikon verbindet Komfort und Halt.</li>
<li><b>Eine sicher sitzende Montur.</b> Medizinisch ausgelegte Monturen haben weiche Futter oder einen Silikonhalt; handgeknüpfte Monturen sind bei vollständigem Haarverlust oder empfindlicher Kopfhaut am angenehmsten und am teuersten.</li>
<li><b>Klebeband oder Kleber</b>, wenn Sie noch mehr Halt brauchen (siehe nächster Abschnitt).</li>
</ol>
<p>Haben Sie noch etwas Haar, können kleine, in die Perücke eingenähte Clips sie halten. Alopecia UK sagt, eine gut sitzende Perücke sollte sich auch beim Sport und bei Wind sicher anfühlen.</p>

<h2>Klebeband und Kleber, sicher verwendet</h2>
<ul>
<li>„Testen Sie neue Produkte immer zuerst an einer kleinen Hautstelle“, rät die NAAF: Probieren Sie eine kleine Menge auf der Haut aus und achten Sie auf Reizungen durch Kleber, Clips oder Nickel.</li>
<li>Reinigen und trocknen Sie die Kopfhaut vor dem Auftragen. Tragen Sie eine dünne Schicht Kleber am Haaransatz auf, lassen Sie ihn anziehen und drücken Sie den Tüll dann von der Mitte nach außen an (NAAF).</li>
<li>Zum Lösen verwenden Sie einen Perückenkleber-Entferner (oder 91-prozentigen Alkohol, der laut NAAF empfindliche Kopfhaut reizen kann), warten ein bis zwei Minuten und wischen sanft ab. Entfernen Sie Klebeband nach jedem Tragen.</li>
<li>Zum Schwimmen halten wasserfester Kleber oder doppelseitiges Klebeband besser.</li>
</ul>

<h2>Was Vakuumperücken sind und warum es sie nicht auf AliExpress gibt</h2>
<p>Eine Vakuumperücke (Saugperücke) wird nach einem Abdruck oder Scan Ihres Kopfes individuell angefertigt und hält durch Unterdruck, ohne Klebeband oder Kleber. Die NAAF sagt, sie koste meist Tausende Dollar, Alopecia UK nennt etwa 3.000 Pfund. Sie braucht eine völlig haarlose Kopfhaut und regelmäßige Wartung, und Sie dürfen nicht darin schlafen. Es sind maßgefertigte Prothesen von spezialisierten Herstellern. Eine Marktplatz-Perücke mit Silikonstreifen oder silikonbeschichteter Montur ist keine Vakuumperücke, ganz gleich, was im Angebot steht.</p>

<h2>Wärme und Schweiß</h2>
<p>Die Vorschläge der NAAF für warmes Wetter und Sport: eine kürzere Perücke mit geringerer Haardichte; eine einfache Tressenmontur oder ein Monofilament-Scheitel, die mehr Luft durchlassen; und ein Netz-Haltband. Halo- oder „Hat-Fall“-Perücken mit Haaren nur seitlich, unter einem Hut getragen, sind am luftigsten. Dünne, hautähnliche Ränder und Silikonmonturen sehen natürlich aus, können aber warm werden, weil das Material nicht atmet.</p>

<h2>Messen</h2>
<p>Aus dem Ratgeber der NAAF: Am wichtigsten ist der Kopfumfang. Beginnen Sie am Haaransatz etwa vier Finger breit über den Augenbrauen, führen Sie das Maßband knapp über den Ohren zum Nacken und wieder zurück, eng anliegend mit einem Finger Spielraum. Messen Sie außerdem von vorn bis zum Nacken, von Ohr zu Ohr über den Oberkopf und von Schläfe zu Schläfe über den Hinterkopf. Liegen Sie zwischen zwei Größen, nehmen Sie die größere: Eine Perücke lässt sich leichter enger als weiter stellen. Alopecia UK ergänzt, dass eine Perücke, die „wie eine Perücke aussieht“, oft einfach zu groß ist, und dass verstellbare Bänder nur begrenzt helfen. Petite- und Large-Größen sind schwerer zu finden.</p>

<h2>Kunsthaar, hitzebeständiges Kunsthaar oder Echthaar</h2>
<ul>
<li><b>Herkömmliches Kunsthaar</b> (NAAF): fertig frisiert, günstiger, kommt mit Luftfeuchtigkeit zurecht, meist kein Styling mit Hitze, etwa 4 bis 6 Monate bei täglichem Tragen, kann glänzend wirken.</li>
<li><b>Hitzebeständiges Kunsthaar:</b> verträgt begrenztes Styling mit Hitze, wird aber durch Reibung an Kragen, Schals und Kopfstützen im Auto kraus.</li>
<li><b>Echthaar:</b> wirkt am natürlichsten; kann geschnitten, gefärbt und frisiert werden; braucht die meiste Pflege, reagiert am stärksten auf Luftfeuchtigkeit, trocknet langsam und kann bei guter Pflege Jahre halten.</li>
</ul>
<p>Was ist kühler oder leichter? Die Organisationen widersprechen sich hier, deshalb behaupten wir nicht, es zu wissen. In der Praxis hängt der Komfort mehr von der Montur und der Haardichte ab als von der Faser.</p>

<h2>Die Perücke pflegen</h2>
<p>Die NAAF empfiehlt, die Perücke nach 10 bis 14 Mal Tragen zu waschen. Kunsthaar: kühles Wasser und Pflegeprodukte für Kunsthaar, an der Luft trocknen lassen, Hitze nur, wenn sie als hitzebeständig gekennzeichnet ist. Echthaar: sulfatfreies Shampoo, Hitzeschutz vor dem Styling, auf einem Ständer aufbewahren und nicht darin schlafen oder duschen.</p>

<h2>Die Kopfhaut pflegen</h2>
<ul>
<li>Waschen Sie die Kopfhaut einige Male pro Woche mit einem milden, sulfatfreien Reinigungsmittel; bei trockener oder juckender Haut hilft eine parfümfreie Feuchtigkeitspflege (NAAF).</li>
<li>Eine weiche Unterziehhaube unter der Perücke verringert die Reibung.</li>
<li>Im Freien rät die American Academy of Dermatology auf unbedeckter Haut zu einem wasserfesten Breitband-Sonnenschutz mit Lichtschutzfaktor 30 oder höher, alle 2 Stunden und nach dem Schwitzen oder Schwimmen erneut aufgetragen, oder zu einem Hut oder einer Perücke.</li>
<li>Normalerweise warnen die Haare Sie, bevor Sie sich den Kopf stoßen: Ohne sie sollten Sie auf niedrige Türen, Schranktüren und Äste achten (British Association of Dermatologists).</li>
</ul>

<h2>Augenbrauen und Wimpern</h2>
<ul>
<li><b>Brauen:</b> Stifte, Puder und Schablonen (testen Sie den Farbton zuerst an einer kleinen Stelle), temporäre Brauen-Transfers oder Brauenperücken, kleine Haarteile, die auf den Brauenknochen geklebt werden.</li>
<li><b>Semipermanente Brauen:</b> Laut NAAF hält Microblading etwa 18 bis 24 Monate, kann Narben hinterlassen und ist nicht für jeden Hauttyp ideal; wählen Sie eine Fachkraft mit viel Erfahrung.</li>
<li><b>Wimpern:</b> Wimpernbänder oder Einzelbüschel (leichtere sind angenehmer) oder magnetische Wimpern mit magnetischem Eyeliner, die ohne Kleber auskommen. Wenn Sie Wimpernkleber verwenden, rät die NAAF zu einem latexfreien Kleber für empfindliche Augen und zu einem Entferner statt Abziehen.</li>
<li>Ohne Brauen und Wimpern sind die Augen weniger geschützt: Eine Brille, ein Hut oder ein Schweißband helfen (American Academy of Dermatology).</li>
</ul>

<h2>Online kaufen, ohne es zu bereuen</h2>
<p>Für die erste Perücke empfiehlt Alopecia UK ein Perückenstudio, das bei Größe und Anpassung berät, und die NAAF rät zu einem medizinischen oder unabhängigen Perückengeschäft, in dem Sie Perücken anprobieren können. Viele kaufen trotzdem online, besonders eine zweite Perücke oder eine für jeden Tag. Die Checkliste der NAAF für den Online-Kauf:</p>
<ul>
<li>Ein Verkäufer mit klaren Rückgabebedingungen und Kundendienst. Fragen Sie vorher nach Wiedereinlagerungsgebühren; individuell angepasste Perücken sind oft von der Rückgabe ausgeschlossen.</li>
<li>Bewertungen außerhalb der Seite des Verkäufers und echte Kundenfotos und -videos. Perücken sehen ihren Katalogfotos selten ähnlich.</li>
<li>Seien Sie vorsichtig bei „Echthaar“ zu einem verdächtig niedrigen Preis. Alopecia UK warnt, dass solche Perücken vollständig aus Kunstfaser bestehen oder wenig Echthaar enthalten können.</li>
</ul>

<h2>Hilfe bei den Kosten</h2>
<p>Ob und wie viel für eine Perücke bei Alopezie gezahlt wird, hängt vom Land und von der Form des Haarausfalls ab. In Deutschland nennt der Vertrag der Ersatzkassen Alopecia totalis und Alopecia universalis für höherwertige Folgeperücken; Alopecia areata als solche steht nicht auf dieser Liste. In Österreich braucht krankhafter Haarausfall eine fachärztliche Verordnung und die vorherige Bewilligung der ÖGK. In der Schweiz zahlt die IV bei Haarausfall durch einen Gesundheitsschaden; Alopezie wird dort nicht ausdrücklich genannt. Die Einzelheiten haben wir Land für Land an amtlichen Quellen geprüft:</p>
""" + COUNTRY_LINKS + """

<h2>Unterstützung</h2>
<p>Sie müssen das nicht allein herausfinden. Die NAAF hat Selbsthilfegruppen in den ganzen USA, Alopecia UK hat Gruppen vor Ort und online, und die British Association of Dermatologists weist darauf hin, dass Ihre Ärztin oder Ihr Arzt Sie an eine Beratung oder an Menschen mit derselben Erfahrung vermitteln kann.</p>
"""

ALOPECIA_FAQ = [
    ("Welche Perücke ist bei Alopecia totalis oder universalis am besten?",
     "Eine, die gut sitzt und ohne Haare zum Befestigen hält: eine verstellbare Montur, eine weiche Unterziehhaube und ein Haltband, Klebeband oder Kleber nur bei Bedarf. Handgeknüpfte Monturen sind auf kahler Kopfhaut am angenehmsten, aber am teuersten (NAAF)."),
    ("Wie verhindere ich, dass die Perücke ohne Haare rutscht?",
     "Prüfen Sie zuerst die Passform, nehmen Sie dann ein Haltband (Silikon hält am besten, Samt ist am sanftesten), wählen Sie eine sicher sitzende Montur und verwenden Sie Klebeband oder Kleber erst nach einem Test an einer kleinen Hautstelle (NAAF)."),
    ("Kann ich eine Vakuumperücke auf AliExpress kaufen?",
     "Nein. Vakuumperücken sind nach Abdruck gefertigte Prothesen von spezialisierten Herstellern, die Tausende kosten (NAAF; Alopecia UK nennt etwa 3.000 Pfund). Ein Angebot mit Silikonstreifen ist keine Vakuumperücke."),
    ("Wachsen die Haare bei Alopecia areata wieder nach?",
     "Das lässt sich nicht vorhersagen. Laut British Association of Dermatologists wachsen die Haare bei etwa 4 von 5 Menschen mit begrenztem Haarverlust innerhalb eines Jahres vollständig nach, bei großflächigem oder vollständigem Haarverlust liegt die Chance auf vollständige Erholung aber bei etwa 1 von 10. Fragen Sie eine Hautärztin oder einen Hautarzt nach Ihrem Fall."),
    ("Behandelt eine Perücke oder ein Topper die Alopezie?",
     "Nein. Perücke, Topper, Streuhaar oder Puder verdecken den Haarausfall; sie behandeln ihn nicht."),
    ("Ist eine billige Echthaarperücke wirklich aus Echthaar?",
     "Nicht immer. Alopecia UK und die NAAF warnen, dass sehr billige „Echthaar“-Perücken aus Kunstfaser bestehen oder wenig Echthaar enthalten können. Prüfen Sie echte Kundenfotos, Bewertungen und die Rückgabebedingungen."),
]

ARTICLES = [
    dict(
        key="chemo",
        slug="peruecke-chemotherapie",
        title="Perücke bei Chemotherapie: Zeitpunkt, Größe, Farbe und Pflege",
        h1="Die richtige Perücke bei Chemotherapie",
        desc="Wann Sie die Perücke aussuchen, wie Sie Ihre Haarfarbe treffen, warum sich die Kopfgröße ändert, welche Montur am sanftesten ist und wie Sie online ohne Reue kaufen. Abgeglichen mit den Empfehlungen von Krebsorganisationen.",
        lede="Die Haare durch eine Behandlung zu verlieren, ist schwer, und neben allem anderen noch eine Perücke auszusuchen, kann sich wie eine Aufgabe zu viel anfühlen. Dieser Ratgeber fasst zusammen, was die American Cancer Society, das National Cancer Institute, Cancer Research UK, Macmillan, Breastcancer.org und Look Good Feel Better tatsächlich empfehlen, damit Sie einmal wählen und gut wählen.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy"),
        shop=[("Kurze Pixie-Perücken", "pixie cut wig human hair"), ("Bob-Perücken", "bob wig human hair"), ("Perücken mit Pony", "wig with bangs human hair"),
              ("Hüte mit angesetzten Haaren", "hat with hair attached"), ("Weiche Baumwollmützen", "chemo cap cotton"), ("Unterziehhauben", "wig cap liner"),
              ("Perücken-Haltebänder", "wig grip band"), ("Satin-Schlafhauben", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="peruecke-alopezie",
        title="Perücke bei Alopezie: Passform, Halt, Kleber und Kopfhautpflege",
        h1="Perücken bei Alopezie: was hält, was angenehm ist, was Sie meiden sollten",
        desc="Wie eine Perücke auf kahler Kopfhaut hält, Haltband, Klebeband oder Kleber, Topper bei teilweisem Haarverlust, Brauen und Wimpern und sicherer Online-Kauf. Nach den Empfehlungen von NAAF, Alopecia UK und Dermatologen.",
        lede="Bei Alopezie ist eine Perücke weder eine Modefrage noch eine Behandlung: Sie ist eine Möglichkeit, sich wie Sie selbst zu fühlen, während Sie mit einer unberechenbaren Erkrankung leben. Dieser Ratgeber bündelt die praktischen Hinweise der National Alopecia Areata Foundation, von Alopecia UK, der American Academy of Dermatology und der British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl"),
        shop=[("Perücken ohne Kleber", "glueless wig human hair"), ("Haarteile und Topper", "hair topper human hair"), ("Kurze Bob-Perücken", "bob wig human hair"),
              ("Perücken-Haltebänder", "wig grip band"), ("Unterziehhauben", "wig cap liner"), ("Magnetische Wimpern", "magnetic eyelashes"),
              ("Haarsysteme für Männer", "toupee hair system")],
    ),
]


# ---- Coverage by country (research: coverage_de_ch_at.md, read 5 December 2026) ----
S.update({
    # Germany
    "sgb5_33": ("Sozialgesetzbuch V, § 33 Hilfsmittel (gelesen am 5.12.2026)", "https://www.gesetze-im-internet.de/sgb_5/__33.html"),
    "sgb5_61": ("Sozialgesetzbuch V, § 61 Zuzahlungen", "https://www.gesetze-im-internet.de/sgb_5/__61.html"),
    "sgb5_13": ("Sozialgesetzbuch V, § 13 Kostenerstattung", "https://www.gesetze-im-internet.de/sgb_5/__13.html"),
    "vdek34": ("vdek: Referenzvertrag Produktgruppe 34 Haarersatz mit Preisvereinbarung (in Kraft ab 1.2.2026)", "https://www.vdek.com/content/dam/vdeksite/vdek/themen_vertragspartner/Heilmittel-Hilfsmittel/Referenzvertrag34.pdf"),
    "tk_kv": ("Techniker Krankenkasse: Verzicht auf Kostenvoranschlag (veröffentlicht 13.10.2026)", "https://www.tk.de/leistungserbringer/personengruppen/hilfsmittelanbieter/leistungen-abrechnen/verzicht-auf-kostenvoranschlag-2061744"),
    "bsg2015": ("Bundessozialgericht, Urteil vom 22.4.2015, B 3 KR 3/14 R", "https://www.rechtsprechung-im-internet.de/jportal/?quelle=jlink&docid=KSRE141251517&psml=bsjrsprod.psml&max=true"),
    "lsg_by": ("Bayerisches Landessozialgericht, Entscheidung vom 26.1.2021, L 4 KR 108/19", "https://www.gesetze-bayern.de/Content/Document/Y-300-Z-BECKRS-B-2021-N-1150"),
    "lsg_nds": ("Landessozialgericht Niedersachsen-Bremen, Urteil vom 26.3.2019, L 4 KR 50/16", "https://landessozialgericht.niedersachsen.de/download/143932"),
    "dak": ("DAK-Gesundheit: Haarersatz und Perücken (aktualisiert 1.10.2026)", "https://www.dak.de/dak/leistungen/haarersatz-und-peruecken-2075934.html"),
    "barmer": ("BARMER: Haarersatz (aktualisiert 8.9.2026)", "https://www.barmer.de/unsere-leistungen/leistungen-a-z/hilfsmittel/hilfsmittel-a-z/haarersatz-1056032"),
    "hkk": ("hkk: Steckbrief Haarersatz (Stand März 2026)", "https://assets.hkk.de/fileadmin/dateien/partner-der-hkk/hilfsmittel/versicherteninformation-zu-vertraegen/haarersatz/260310_steckbrief_haarersatz.pdf"),
    "dkh_rg": ("Deutsche Krebshilfe: Blauer Ratgeber Sozialleistungen bei Krebs (Stand 07/2026)", "https://www.krebshilfe.de/infomaterial/Blaue_Ratgeber/Sozialleistungen-bei-Krebs_BlaueRatgeber_DeutscheKrebshilfe.pdf"),
    "estdv64": ("Einkommensteuer-Durchführungsverordnung, § 64 Nachweis von Krankheitskosten", "https://www.gesetze-im-internet.de/estdv_1955/__64.html"),
    # Switzerland
    "khmi": ("BSV: Kreisschreiben KHMI über die Hilfsmittel der IV, Rz 1004, 1024, 2035-2036 (Stand 1. Januar 2027)", "https://sozialversicherungen.admin.ch/de/d/6380/download"),
    "mb403": ("AHV/IV: Merkblatt 4.03 (Stand 1. Januar 2024)", "https://www.ahv-iv.ch/p/4.03.d"),
    "mb302": ("AHV/IV: Merkblatt 3.02 (Stand 1. Januar 2024)", "https://www.ahv-iv.ch/p/3.02.d"),
    "ksha": ("BSV: Kreisschreiben KSHA über die Hilfsmittel der AHV, Rz 5.56 (gültig ab 1. Januar 2023)", "https://sozialversicherungen.admin.ch/de/d/6412/download"),
    "migel": ("BAG: Mittel- und Gegenständeliste MiGeL (Ausgabe 1. Januar 2026)", "https://www.bag.admin.ch/dam/de/sd-web/DKV3bmJOvdSj/Mittel-und%20Gegenst%C3%A4ndeliste%20per%2001.01.2026.pdf"),
    "estv11a": ("ESTV: Kreisschreiben Nr. 11a vom 26.5.2026 (ab Steuerperiode 2027)", "https://www.estv.admin.ch/dam/de/sd-web/zmpC2043uHr7/1-011a-D-2026-de.pdf"),
    # Austria
    "oegk_hb": ("ÖGK: Heilbehelfe und Hilfsmittel (ohne Datum, Werte 2026)", "https://www.oegk.at/heilbehelfe"),
    "oegk_per": ("ÖGK: Versorgung mit Perücken (ohne Datum, Werte 2026)", "https://www.oegk.at/cdscontent/?contentid=10007.899329&portal=oegkportal"),
    "bmf_ab": ("BMF: Außergewöhnliche Belastungen mit Selbstbehalt (aktualisiert 1. Jänner 2026)", "https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/was-kann-ich-geltend-machen/aussergewoehnliche-belastungen/aussergewoehnliche-belastungen-mit-selbstbehalt.html"),
    "bmf_beh": ("BMF: Außergewöhnliche Belastungen bei Behinderung (aktualisiert 1. Jänner 2026)", "https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/was-kann-ich-geltend-machen/aussergewoehnliche-belastungen/aussergewoehnliche-belastungen-bei-behinderung.html"),
    "ufs2010": ("Unabhängiger Finanzsenat Wien, RV/2532-W/10, Entscheidung vom 31.8.2010 (BMF-Findok)", "https://findok.bmf.gv.at/findok/resources/pdf/ec90edef-8399-44e1-9221-b8f47c3b4c2d/49035.1.1.1.pdf"),
})

DE_BODY = """
<div class="callout"><b>Kurz gesagt.</b> Die gesetzliche Krankenversicherung (GKV) zahlt eine Perücke als Hilfsmittel, wenn eine Ärztin oder ein Arzt sie verordnet, zum Beispiel bei Haarausfall durch Chemotherapie oder Bestrahlung. Sie bekommen die Perücke über einen Vertragspartner Ihrer Krankenkasse bis zum Vertragspreis und zahlen 10 % Zuzahlung, mindestens 5 € und höchstens 10 €; unter 18 Jahren entfällt die Zuzahlung. Frauen haben bei krankheitsbedingter Kahlheit nach dem Bundessozialgericht regelmäßig Anspruch, Männer nur ausnahmsweise. Bei einem Anbieter ohne Vertrag mit Ihrer Kasse brauchen Sie vorher deren Zustimmung.</div>

<h2>Wer zahlt wie viel</h2>
<p>Rechtsgrundlage ist § 33 SGB V: Gesetzlich Versicherte haben Anspruch auf Hilfsmittel, die nötig sind, um „eine Behinderung auszugleichen“. Die Deutsche Krebshilfe zählt Perücken ausdrücklich zu diesen Hilfsmitteln und betont, dass die Ärztin oder der Arzt sie verordnen muss, bevor die Krankenkasse zahlt. Im Hilfsmittelverzeichnis gehören Perücken zur Produktgruppe 34 „Haarersatz“: konfektioniert 34.18.01, individuell gefertigt 34.18.02.</p>
<p>Der Referenzvertrag der Ersatzkassen nennt als Anlass „großflächigen, massiven“ Haarausfall durch Krankheit, unter anderem durch Chemotherapie, Strahlenbehandlung, Medikamente, Operationen, Infektionen oder entzündliche Erkrankungen, Stoffwechselerkrankungen, psychische Erkrankungen mit Haarausfall, andere Erkrankungen mit Haarausfall, Kopfdeformitäten und Unfallverletzungen.</p>
<div class="table-wrap"><table>
<thead><tr><th>Leistung</th><th>Betrag</th><th>Bedingungen</th></tr></thead>
<tbody>
<tr><td>GKV: Kunsthaar-Vollperücke, Erwachsene</td><td>bis 370,06 € netto (2026)</td><td>Ärztliche Verordnung, Vertragspartner der Kasse; die erste Kunsthaar-Vollperücke braucht grundsätzlich keine Genehmigung; Tragedauer mindestens 6 Monate</td></tr>
<tr><td>GKV: Kunsthaar-Vollperücke als Folgeversorgung bei bestimmten Diagnosen</td><td>bis 703,15 € netto (2026)</td><td>Höherwertige Folgeperücke, Tragedauer mindestens 12 Monate; bei Alopecia totalis (L63.0), Alopecia universalis (L63.1), androgenetischer, vernarbender oder angeborener Alopezie. Alopecia areata als solche (L63.8/L63.9) steht nicht auf dieser Liste</td></tr>
<tr><td>GKV: Kunsthaar-Teilperücke, Erwachsene</td><td>bis 353,06 € netto (2026)</td><td>Ärztliche Verordnung, Vertragspartner der Kasse</td></tr>
<tr><td>GKV: Echthaar-Vollperücke, Erwachsene</td><td>bis 973,54 € netto (2026)</td><td>Nur bei fachärztlich nachgewiesener Allergie oder anderer Unverträglichkeit; Genehmigung der Kasse nötig; Tragedauer mindestens 15 Monate</td></tr>
<tr><td>GKV: Echthaar-Teilperücke, Erwachsene</td><td>bis 787,50 € netto (2026)</td><td>Wie bei Echthaar allgemein: fachärztlicher Nachweis, Genehmigung</td></tr>
<tr><td>GKV: Kinder unter 16 Jahren</td><td>Kunsthaar-Vollperücke bis 495,23 €; Kunsthaar-Vollperücke mit 12 Monaten Tragedauer bis 940,94 €; Echthaar-Vollperücke bis 1.206,69 € (jeweils netto, 2026)</td><td>Ärztliche Verordnung; keine Zuzahlung unter 18 Jahren</td></tr>
<tr><td>GKV: individuell gefertigte Perücke</td><td>nach Kostenvoranschlag</td><td>Genehmigung der Kasse nötig</td></tr>
<tr><td>GKV: Zuzahlung</td><td>10 % des Abgabepreises, mindestens 5 €, höchstens 10 €, nie mehr als der Preis</td><td>Keine Zuzahlung unter 18 Jahren. Wählen Sie mehr als das Notwendige, zahlen Sie die Mehrkosten selbst</td></tr>
<tr><td>Private Krankenversicherung (PKV)</td><td>je nach Tarif</td><td>Es gibt keinen einheitlichen Hilfsmittelkatalog; manche Tarife zahlen alle medizinisch notwendigen Hilfsmittel, andere zählen die erstatteten Hilfsmittel abschließend auf (PKV-Verband). Perücken werden dort nicht eigens genannt</td></tr>
<tr><td>Einkommensteuer</td><td>nicht geklärt</td><td>Als Nachweis für Hilfsmittel genügt eine ärztliche Verordnung (§ 64 EStDV). Eine amtliche Quelle, die Perücken ausdrücklich nennt, haben wir nicht gefunden</td></tr>
</tbody></table></div>
<p class="small muted">Die GKV-Beträge sind Höchstpreise ohne Mehrwertsteuer aus der Preisvereinbarung des Referenzvertrags 34 der Ersatzkassen (vdek), gültig ab 1. Februar 2026, also für TK, BARMER, DAK, KKH, hkk und HEK. Es handelt sich um eine Vertragsvorlage; Preise von AOK, IKK und BKK haben wir nicht gefunden. Fragen Sie Ihre Krankenkasse, welcher Preis für Sie gilt.</p>

<h3>Frauen und Männer</h3>
<p>Das Bundessozialgericht hat am 22. April 2015 entschieden (B 3 KR 3/14 R): Kahlheit begründet bei Frauen regelmäßig einen Anspruch auf eine Perücke. Ein Mann mit vollständigem Haarverlust (im entschiedenen Fall eine „alopecia areata universalis“) bekommt dagegen nur dann eine Perücke, „wenn sein Aussehen objektiv als entstellend wirkend empfunden werden kann“, und das bei Männern nur „ausnahmsweise - und dann in jüngeren Jahren“. Eine unzulässige Benachteiligung wegen des Geschlechts sah das Gericht darin nicht. Der Vertrag der Ersatzkassen folgt dieser Linie: Haarersatz für Männer ist grundsätzlich nicht umfasst, außer nach diesem Maßstab. Die DAK nennt die Chemotherapie als Beispiel für einen Ausnahmefall. Das Urteil von 2015 ergänzt eine frühere Entscheidung des Bundessozialgerichts vom 23. Juli 2002 (B 3 KR 66/01 R).</p>

<h3>Kunsthaar oder Echthaar</h3>
<p>Regelversorgung ist Kunsthaar. Echthaar bezahlt die Kasse nur, wenn eine Fachärztin oder ein Facharzt eine Allergie oder eine andere Unverträglichkeit nachweist; so steht es im Vertrag der Ersatzkassen und bei Barmer und hkk. Gerichte haben im Einzelfall unterschiedlich entschieden: Das Landessozialgericht Niedersachsen-Bremen bestätigte 2019 (L 4 KR 50/16) die Erstattung eines maßgefertigten Echthaarteils für eine Frau mit teilweisem Haarausfall bei Schuppenflechte. Das Bayerische Landessozialgericht lehnte 2021 (L 4 KR 108/19) die Mehrkosten einer langen Echthaarperücke ab, weil ein kurzes Modell zum Vertragspreis ausreichte.</p>

<h3>Auswahl und neue Perücke</h3>
<p>Der Vertragspartner muss Ihnen mindestens zwei für Sie geeignete Modelle ohne Mehrkosten anbieten; das erste Frisieren und ein Perückenständer sind im Vertragspreis enthalten. Eine neue Kunsthaarperücke ist nach mindestens 6 Monaten vorgesehen (12 Monate bei den oben genannten Alopezie-Diagnosen), eine Echthaarperücke nach 12 bis 15 Monaten. In der Praxis kommt es auf den tatsächlichen Verschleiß an.</p>

<h2>So beantragen Sie die Perücke</h2>
<ol>
<li>Lassen Sie sich die Perücke ärztlich verordnen. Bei der hkk ist die Verordnung 28 Tage ab Ausstellung gültig, bei einer Verordnung aus dem Krankenhaus 7 Tage nach der Entlassung; fragen Sie Ihre Kasse nach ihrer Frist.</li>
<li>Fragen Sie Ihre Krankenkasse nach ihren Vertragspartnern für Haarersatz. Sie können unter allen Vertragspartnern Ihrer Kasse wählen.</li>
<li>Lassen Sie sich beim Vertragspartner beraten, in seinen Geschäftsräumen oder bei Ihnen zu Hause. Er muss präqualifiziert sein und geschultes Fachpersonal einsetzen.</li>
<li>Für die erste Kunsthaar-Vollperücke ist nach dem Vertrag der Ersatzkassen grundsätzlich keine Genehmigung nötig; die TK verzichtet bis zum Vertragspreis auch auf einen Kostenvoranschlag. Echthaar, Maßanfertigung und vorzeitiger Ersatz müssen genehmigt werden: Warten Sie die Genehmigung ab.</li>
<li>Den Vertragspreis trägt die Krankenkasse. Sie zahlen die Zuzahlung von 5 bis 10 € und, wenn Sie ein teureres Modell wählen, die Mehrkosten.</li>
</ol>

<h2>Online oder im Ausland kaufen</h2>
<p>Keine Quelle der Krankenkassen äußert sich ausdrücklich zu Online-Marktplätzen. Die Regeln, die es gibt, sind aber deutlich:</p>
<ul>
<li>Der normale Weg führt über einen Vertragspartner Ihrer Krankenkasse (§ 33 Abs. 6 SGB V). Hilfsmittel dürfen nach dem Bayerischen Landessozialgericht nur „auf Grundlage von Verträgen nach § 127 SGB V“ abgegeben werden.</li>
<li>Wenn Sie Kostenerstattung wählen, dürfen Sie einen Anbieter ohne Vertrag nur „nach vorheriger Zustimmung der Krankenkasse“ in Anspruch nehmen (§ 13 Abs. 2 SGB V).</li>
<li>Eine selbst gekaufte Perücke wird nur erstattet, wenn die Kasse eine unaufschiebbare Leistung nicht rechtzeitig erbringen konnte oder sie zu Unrecht abgelehnt hat (§ 13 Abs. 3 SGB V). Wer kauft, ohne sich vorher mit der Kasse in Verbindung zu setzen, bekommt nach dem Bayerischen Landessozialgericht nichts erstattet; das Landessozialgericht Niedersachsen-Bremen gab einer Versicherten recht, die erst nach der Ablehnung gekauft hatte.</li>
<li>Bei Käufen im Ausland (§ 13 Abs. 4 SGB V) kommen nur Anbieter in der EU, im EWR und in der Schweiz in Frage, die dort Patienten im Rahmen des Krankenversicherungssystems versorgen dürfen. Erstattet wird höchstens, was die Kasse im Inland gezahlt hätte.</li>
</ul>
<p>Eine Perücke, die Sie ohne vorherige Zustimmung Ihrer Krankenkasse auf einem Marktplatz wie AliExpress bestellen, wird nach diesen Regeln also voraussichtlich nicht erstattet. Wenn Sie auf eine Erstattung hoffen, fragen Sie Ihre Krankenkasse schriftlich, bevor Sie online bestellen. Als Zweitperücke oder als Perücke, die Sie ohnehin selbst bezahlen, kann ein Online-Kauf trotzdem sinnvoll sein.</p>

<h2>Hilfsorganisationen und weitere Hilfe</h2>
<ul>
<li><b>Deutsche Krebshilfe:</b> Ihr Blauer Ratgeber „Sozialleistungen bei Krebs“ (Stand 07/2026) erklärt Hilfsmittel wie Perücken und den Weg über die ärztliche Verordnung.</li>
<li>Die Deutsche Krebshilfe hat außerdem einen Härtefonds für Krebspatientinnen und -patienten in finanzieller Not. Ob er bei den Kosten einer Perücke hilft, konnten wir nicht bestätigen (siehe unten).</li>
<li>Bei einer privaten Krankenversicherung gibt Ihr Tarif Auskunft; eine allgemeine Regel für Perücken gibt es nicht.</li>
</ul>

<h2>Was wir nicht bestätigen konnten</h2>
<ul>
<li>Die Fortschreibung der Produktgruppe 34 durch den GKV-Spitzenverband vom 29. Juli 2026 konnten wir nicht lesen. Fragen Sie Ihre Krankenkasse, welche Anlässe dort genannt sind, zum Beispiel ob Alopecia areata dazugehört.</li>
<li>Die Vertragspreise von AOK, IKK und BKK haben wir nicht gefunden; AOK-Preise werden regional vereinbart. Fragen Sie Ihre Kasse.</li>
<li>Die Preise in der Tabelle sind netto. Wie hoch der Preis mit Mehrwertsteuer und damit Ihre genaue Zuzahlung ist, hängt vom Steuersatz ab, den wir nicht geprüft haben.</li>
<li>Einen Festbetrag für Perücken haben wir nicht gefunden; nach § 33 Abs. 7 SGB V zahlt die Kasse die vertraglich vereinbarten Preise. Ausdrücklich bestätigt, dass es keinen Festbetrag gibt, hat keine Quelle.</li>
<li>Die Frist von 28 Tagen für die Verordnung stammt von der hkk; andere Kassen haben wir dazu nicht geprüft.</li>
<li>Steuer: Weder BMF noch BFH noch ein Finanzamt nennen Perücken als außergewöhnliche Belastung. Fragen Sie Ihr Finanzamt oder eine Steuerberatung, ob Sie die Kosten geltend machen können.</li>
<li>Den Härtefonds der Deutschen Krebshilfe kennen wir nur aus einem Auszug der Seite: eine einmalige Zuwendung, die nicht zurückgezahlt werden muss, mit Einkommensgrenzen und ärztlicher Bescheinigung. Perücken werden dort nicht erwähnt. Fragen Sie direkt nach.</li>
</ul>
"""

DE_FAQ = [
    ("Zahlt die Krankenkasse eine Perücke bei Chemotherapie?",
     "Ja, als Hilfsmittel auf ärztliche Verordnung. Der Vertrag der Ersatzkassen nennt Chemotherapie und Strahlenbehandlung ausdrücklich als Anlass. Sie bekommen die Perücke über einen Vertragspartner Ihrer Kasse bis zum Vertragspreis und zahlen 5 bis 10 € zu; unter 18 Jahren nichts. Bei Männern zahlt die Kasse nur ausnahmsweise; die DAK nennt die Chemotherapie als Beispiel."),
    ("Wie viel zahlt die Krankenkasse für eine Perücke?",
     "Bei TK, BARMER, DAK, KKH, hkk und HEK gelten seit 1. Februar 2026 Höchstpreise ohne Mehrwertsteuer aus dem Referenzvertrag der Ersatzkassen, zum Beispiel 370,06 € für eine Kunsthaar-Vollperücke und 973,54 € für eine Echthaar-Vollperücke bei Erwachsenen. Preise von AOK, IKK und BKK haben wir nicht gefunden."),
    ("Bekommen Männer eine Perücke von der Krankenkasse?",
     "Nur ausnahmsweise. Nach dem Bundessozialgericht (22.4.2015, B 3 KR 3/14 R) muss das Aussehen ohne Haare objektiv als entstellend empfunden werden können, und das kommt bei Männern nur ausnahmsweise und in jüngeren Jahren in Betracht. Die DAK nennt eine Chemotherapie als Beispiel für einen Ausnahmefall."),
    ("Zahlt die Krankenkasse eine Echthaarperücke?",
     "Nur wenn eine Fachärztin oder ein Facharzt eine Allergie oder eine andere Unverträglichkeit gegen Kunsthaar nachweist, und nur mit Genehmigung. Regelversorgung ist Kunsthaar. Wählen Sie Echthaar ohne diesen Nachweis, zahlen Sie die Mehrkosten selbst."),
    ("Zahlt die Krankenkasse eine Perücke bei Alopecia areata?",
     "Der Vertrag der Ersatzkassen nennt großflächigen, massiven Haarausfall durch Krankheit allgemein als Anlass. Für höherwertige Folgeperücken nennt er Alopecia totalis und universalis, Alopecia areata als solche aber nicht. Die aktuelle Liste des GKV-Spitzenverbands konnten wir nicht lesen; fragen Sie Ihre Krankenkasse."),
    ("Erstattet die Krankenkasse eine online gekaufte Perücke?",
     "Keine Quelle äußert sich ausdrücklich zu Marktplätzen. Ohne Vertragspartner brauchen Sie vorher die Zustimmung der Kasse, eine nachträgliche Erstattung gibt es nur in engen Fällen, und die Auslandsregel gilt nur für Anbieter in EU, EWR und Schweiz. Fragen Sie Ihre Kasse schriftlich, bevor Sie bestellen."),
]

CH_BODY = """
<div class="callout"><b>Kurz gesagt.</b> In der Schweiz zahlt nicht die Grundversicherung, sondern die Invalidenversicherung (IV): bis CHF 1 500 pro Kalenderjahr inklusive MWST, längstens bis zum AHV-Referenzalter. Danach zahlt die AHV bis CHF 1 000 pro Jahr. Voraussetzung ist, dass die Haare wegen eines Gesundheitsschadens oder seiner Behandlung ausgefallen sind, zum Beispiel durch Bestrahlung oder Chemotherapie, und dass dies den sozialen Kontakt oder das Auftreten in der Öffentlichkeit beeinträchtigt. Der Einkaufspreis muss belegt und die Rechnung von Ihnen unterschrieben sein.</div>

<h2>Wer zahlt wie viel</h2>
<p>Perücken stehen auf der Hilfsmittelliste der IV (HVI Ziffer 5.06). Die Zahlen unten stammen aus den Kreisschreiben des Bundesamts für Sozialversicherungen (BSV) und den Merkblättern von AHV und IV.</p>
<div class="table-wrap"><table>
<thead><tr><th>Leistung</th><th>Betrag</th><th>Bedingungen</th></tr></thead>
<tbody>
<tr><td>Invalidenversicherung (IV)</td><td>bis CHF 1 500 pro Kalenderjahr inkl. MWST; der volle Betrag gilt schon im ersten Jahr (Stand 1. Januar 2027, unverändert seit 2022)</td><td>Haarausfall wegen eines Gesundheitsschadens oder seiner Behandlung, „z.B. durch Bestrahlung oder Chemotherapie“, der den sozialen Kontakt oder das Auftreten in der Öffentlichkeit beeinträchtigt. Bei Frauen genügt eine erhebliche Beeinträchtigung des Aussehens; Männer brauchen zusätzliche Voraussetzungen, zum Beispiel eine vorübergehende Glatze wegen Chemotherapie oder psychische Probleme. Normaler Haarausfall ist ausgeschlossen. Anspruch längstens bis Ende des Monats, in dem Sie das AHV-Referenzalter erreichen, oder bis zum vollen Vorbezug der Altersrente</td></tr>
<tr><td>Was der IV-Betrag abdeckt</td><td>im Rahmen der CHF 1 500</td><td>Kauf einschliesslich Anpassen, Färben, Frisieren, Reinigen und Reparaturen. Zubehör wie Shampoo oder Kämme ist nicht gedeckt</td></tr>
<tr><td>Alters- und Hinterlassenenversicherung (AHV)</td><td>bis CHF 1 000 pro Kalenderjahr (Stand 1. Januar 2024)</td><td>Wohnsitz in der Schweiz und AHV-Referenzalter erreicht, volle Altersrente vorbezogen oder Ergänzungsleistungen. Das Aussehen muss beeinträchtigt sein; altersbedingt dünner werdendes Haar ist ausgeschlossen. Wer schon Hilfsmittel der IV hatte, behält sie (Besitzstand)</td></tr>
<tr><td>Grundversicherung (KVG)</td><td>nichts</td><td>Perücken stehen nicht in der Mittel- und Gegenständeliste (MiGeL, Ausgabe 1. Januar 2026). IV und AHV gehen der Krankenversicherung vor</td></tr>
<tr><td>Zusatzversicherung</td><td>unterschiedlich</td><td>Laut Krebsliga Bern übernimmt bei einigen Krankenkassen die Zusatzversicherung einen Kostenanteil. Fragen Sie Ihre Versicherung</td></tr>
<tr><td>Steuern (direkte Bundessteuer)</td><td>Abzug der selbst getragenen Kosten</td><td>Krankheitskosten sind abziehbar, soweit sie 5 % des Nettoeinkommens übersteigen; behinderungsbedingte Kosten ohne Schwelle. Ab Steuerperiode 2027 gelten nach Kreisschreiben Nr. 11a alle Personen mit IV-Leistungen und alle, die Hilfsmittel der AHV erhalten, als Menschen mit Behinderung, und „Hilfsmittel ... aller Art“ zählen zu den Behinderungskosten. Perücken sind nicht ausdrücklich genannt</td></tr>
</tbody></table></div>

<h2>So beantragen Sie die Perücke</h2>
<ol>
<li>Melden Sie sich bei der IV-Stelle Ihres Kantons an, mit dem Formular 001.002 „Anmeldung für Erwachsene: Hilfsmittel“.</li>
<li>Haben Sie das AHV-Referenzalter erreicht, beziehen Sie die volle Altersrente vorzeitig oder erhalten Sie Ergänzungsleistungen, nehmen Sie stattdessen das Formular 009.001 „Anmeldung Hilfsmittel der AHV“; auch dieses geht an die kantonale IV-Stelle.</li>
<li>Fragen Sie die IV-Stelle vor dem Kauf, welche Belege sie für die Perücke verlangt.</li>
<li>Kaufen Sie die Perücke. Der Einkaufspreis muss belegt sein; das Kreisschreiben nennt dafür den „Perückenzulieferer der Abgabestelle“. Die Rechnung muss von Ihnen unterschrieben sein.</li>
<li>Die IV übernimmt den tatsächlichen Preis bis zu CHF 1 500 im Kalenderjahr (die AHV bis CHF 1 000). Anpassen, Färben, Frisieren, Reinigen und Reparaturen zählen ebenfalls zu diesem Betrag.</li>
</ol>

<h2>Online oder im Ausland kaufen</h2>
<p>Das Kreisschreiben der IV erlaubt ausdrücklich, ein Hilfsmittel, auf das Sie Anspruch haben, selbst zu kaufen, „im In- oder Ausland“; die IV kann dann den tatsächlichen Preis bis zu ihrem Höchstbetrag übernehmen. Für Perücken gilt aber zusätzlich: Der Einkaufspreis muss belegt sein, und Sie müssen die Rechnung unterschreiben. Ob eine Rechnung von einem Online-Marktplatz diese Bedingung erfüllt, regelt keine Quelle, die wir gefunden haben. Eine Bestellung auf einem Marktplatz wie AliExpress liefert unter Umständen keine unterschriebene Rechnung mit belegtem Einkaufspreis. Fragen Sie deshalb die IV-Stelle, bevor Sie bestellen. Als Ersatzperücke oder als Perücke, die Sie selbst bezahlen, kann ein Online-Kauf trotzdem sinnvoll sein.</p>

<h2>Hilfsorganisationen und weitere Hilfe</h2>
<ul>
<li><b>Krebsliga Schweiz:</b> verweist für die Kosten auf IV und AHV und rät, die Perücke in einem Spezialgeschäft auszusuchen. Ihre Seite nennt neben Perücken auch Kopftücher und eine veraltete Altersgrenze; massgebend sind die amtlichen Regeln oben.</li>
<li><b>Krebsliga Bern:</b> führt eine Liste von Coiffeurgeschäften für Perücken (aktualisiert 2024) und weist darauf hin, dass bei einigen Krankenkassen die Zusatzversicherung einen Kostenanteil übernimmt.</li>
</ul>

<h2>Was wir nicht bestätigen konnten</h2>
<ul>
<li>Den Text des Anhangs der HVI auf fedlex haben wir nicht direkt gelesen; die Zahlen stammen aus den Kreisschreiben des BSV (KHMI, KSHA) und den Merkblättern von AHV und IV.</li>
<li>Ob eine Rechnung von einem Online-Marktplatz die Regel „Einkaufspreis belegt“ erfüllt: Fragen Sie die IV-Stelle vor dem Kauf.</li>
<li>Ob IV oder AHV auch Kopftücher bezahlen: Die Krebsliga schreibt das, die amtlichen Regeln zu Perücken erwähnen Kopftücher nicht. Fragen Sie die IV-Stelle.</li>
<li>Alopezie wird in den IV-Regeln nicht ausdrücklich genannt. Fragen Sie die IV-Stelle, ob Ihr Haarausfall als Folge eines Gesundheitsschadens gilt.</li>
<li>Was Ihre Zusatzversicherung zahlt, hängt vom Produkt ab; eine allgemeine Regel gibt es nicht.</li>
<li>Steuern: Die Angaben betreffen die direkte Bundessteuer ab Steuerperiode 2027; für frühere Jahre gilt das Kreisschreiben Nr. 11 von 2005. Perücken sind nicht ausdrücklich genannt. Fragen Sie Ihre Steuerverwaltung.</li>
</ul>
"""

CH_FAQ = [
    ("Zahlt die Krankenkasse in der Schweiz eine Perücke?",
     "Die Grundversicherung nicht: Perücken stehen nicht in der MiGeL (Ausgabe 1. Januar 2026). Bezahlt wird über die IV, bis CHF 1 500 pro Kalenderjahr, und ab dem AHV-Referenzalter über die AHV, bis CHF 1 000 pro Jahr. Laut Krebsliga Bern übernimmt bei einigen Krankenkassen die Zusatzversicherung einen Kostenanteil."),
    ("Wie viel zahlt die IV an eine Perücke?",
     "Bis CHF 1 500 pro Kalenderjahr inklusive MWST, der volle Betrag schon im ersten Jahr. Er deckt den Kauf und auch Anpassen, Färben, Frisieren, Reinigen und Reparaturen, nicht aber Zubehör wie Shampoo oder Kämme."),
    ("Zahlt die AHV eine Perücke im Rentenalter?",
     "Ja, bis CHF 1 000 pro Kalenderjahr, wenn das Aussehen beeinträchtigt ist; altersbedingt dünner werdendes Haar ist ausgeschlossen. Die Anmeldung läuft über das Formular 009.001 an die kantonale IV-Stelle."),
    ("Bekommen Männer eine Perücke von der IV?",
     "Ja, aber unter zusätzlichen Voraussetzungen, zum Beispiel bei einer vorübergehenden Glatze wegen Chemotherapie oder bei psychischen Problemen. Bei Frauen genügt eine erhebliche Beeinträchtigung des Aussehens."),
    ("Zahlt die IV eine Perücke bei Alopezie?",
     "Alopezie wird nicht ausdrücklich genannt. Die Regel gilt für Haarausfall wegen eines Gesundheitsschadens oder seiner Behandlung, der den sozialen Kontakt oder das Auftreten in der Öffentlichkeit beeinträchtigt; normaler Haarausfall ist ausgeschlossen. Fragen Sie die IV-Stelle, ob Ihr Fall dazu zählt."),
    ("Darf ich die Perücke im Ausland oder online kaufen?",
     "Die IV erlaubt den Kauf eines Hilfsmittels im In- oder Ausland und zahlt bis zu ihrem Höchstbetrag. Bei Perücken muss aber der Einkaufspreis belegt und die Rechnung von Ihnen unterschrieben sein. Eine Marktplatz-Bestellung liefert das unter Umständen nicht; fragen Sie die IV-Stelle vor der Bestellung."),
]

AT_BODY = """
<div class="callout"><b>Kurz gesagt.</b> Bei Haarausfall durch Chemo- oder Strahlentherapie kann jede Ärztin und jeder Arzt eine Standardperücke verordnen, und ein Vertragspartner der ÖGK rechnet ohne Vorbewilligung direkt ab. Sie zahlen einen Selbstbehalt von 10 %, mindestens 46,20 € (Wert 2026), und bekommen höchstens eine Perücke pro Jahr. Bei anderem krankhaftem Haarausfall und für Echthaar brauchen Sie eine fachärztliche Verordnung und die vorherige Bewilligung der ÖGK.</div>

<h2>Wer zahlt wie viel</h2>
<p>Die Österreichische Gesundheitskasse (ÖGK) zählt Perücken zu den Hilfsmitteln. Die Verordnung muss innerhalb von 30 Tagen eingelöst werden. Die Seite der ÖGK unterscheidet nicht zwischen Frauen und Männern.</p>
<div class="table-wrap"><table>
<thead><tr><th>Leistung</th><th>Betrag</th><th>Bedingungen</th></tr></thead>
<tbody>
<tr><td>ÖGK: Standardperücke bei Chemo- oder Strahlentherapie</td><td>Kosten abzüglich Selbstbehalt von 10 %, mindestens 46,20 € (2026)</td><td>Indikation „Haarausfall infolge von Strahlen- oder Chemotherapie“; Verordnung durch jede Ärztin oder jeden Arzt; Vertragspartner rechnet direkt ab, ohne Vorbewilligung; keine Echthaar- oder Maßperücke</td></tr>
<tr><td>ÖGK: Perücke bei anderem krankhaftem Haarausfall</td><td>Kosten abzüglich Selbstbehalt von 10 %, mindestens 46,20 € (2026)</td><td>Vorherige Bewilligung nötig. Für die erste Perücke ist eine fachärztliche Verordnung erforderlich; bei anderen Indikationen muss ein hautfachärztlicher Befund die Indikation festhalten</td></tr>
<tr><td>ÖGK: Echthaar- oder Maßperücke</td><td>bis zum gesetzlichen Höchstbetrag von 1.848,00 € (2026), abzüglich Selbstbehalt</td><td>Unabhängig von der Indikation vorherige Bewilligung und hautfachärztliche Begründung; unter 18 Jahren ist für Echthaar kein besonderer medizinischer Grund nötig. Der Lieferant schickt einen Kostenvoranschlag</td></tr>
<tr><td>Selbstbehalt</td><td>10 % der Kosten, mindestens 46,20 € (2026)</td><td>Kein Selbstbehalt für Kinder bis 15 Jahre, für Personen mit Anspruch auf erhöhte Familienbeihilfe und für Personen, die von der Rezeptgebühr befreit sind</td></tr>
<tr><td>Häufigkeit</td><td>eine Perücke pro Jahr</td><td>„Die Mindestgebrauchsdauer für Perücken ... beträgt ein Jahr.“</td></tr>
<tr><td>Anbieter ohne ÖGK-Vertrag, im In- oder Ausland</td><td>(teilweise) Erstattung; Höhe nicht angegeben</td><td>Nur wenn der Anbieter dieselbe Ausbildung und Qualifikation hat wie die Vertragspartner, „insbesondere die aufrechte Gewerbeberechtigung als Friseur und Perückenmacher“</td></tr>
<tr><td>Steuer (außergewöhnliche Belastung)</td><td>selbst getragene Kosten, abzüglich Ersatz der Kasse</td><td>Krankheitskosten umfassen „Aufwendungen für Heilbehelfe“; sie zählen meist erst über einem einkommensabhängigen Selbstbehalt, bei einer Behinderung von mindestens 25 % ohne diesen Selbstbehalt. Perücken werden auf den Seiten des BMF nicht genannt</td></tr>
</tbody></table></div>
<p class="small muted">Vertragspartner der ÖGK sind Mitgliedsbetriebe der Landesinnungen der Friseure und Perückenmacher mit einem Einzelvertrag. Wir haben nur die Regeln der ÖGK geprüft.</p>

<h3>Ein Steuerfall aus 2010</h3>
<p>Der Unabhängige Finanzsenat Wien hat am 31. August 2010 (RV/2532-W/10, Steuerjahr 2008) eine Echthaarperücke für 2.077,00 € nach einer Chemotherapie als außergewöhnliche Belastung anerkannt. Der Fall war „derart offenkundig“, dass weder eine Verordnung noch ein psychiatrisches Gutachten nötig war. Die Erstattung der Krankenkasse von 327,02 € wurde abgezogen. Das ist eine einzelne, ältere Entscheidung, keine allgemeine Regel.</p>

<h2>So beantragen Sie die Perücke</h2>
<ol>
<li>Lassen Sie sich die Perücke verordnen. Bei Chemo- oder Strahlentherapie kann das jede Ärztin und jeder Arzt für eine Standardperücke. Bei anderem krankhaftem Haarausfall brauchen Sie für die erste Perücke eine fachärztliche Verordnung, bei anderen Indikationen einen hautfachärztlichen Befund.</li>
<li>Lösen Sie die Verordnung innerhalb von 30 Tagen bei einem Vertragspartner der ÖGK ein, also bei einem Friseur- und Perückenmacherbetrieb mit ÖGK-Vertrag.</li>
<li>Bei einer Standardperücke wegen Chemo- oder Strahlentherapie rechnet der Vertragspartner direkt mit der ÖGK ab, ohne Vorbewilligung. Sie zahlen den Selbstbehalt.</li>
<li>Bei anderem krankhaftem Haarausfall, bei Echthaar oder einer Maßperücke braucht es die vorherige Bewilligung der ÖGK; bei Echthaar schickt der Lieferant einen Kostenvoranschlag. Warten Sie die Bewilligung ab.</li>
<li>Eine neue Perücke gibt es frühestens nach einem Jahr.</li>
</ol>

<h2>Online oder im Ausland kaufen</h2>
<p>Die ÖGK erlaubt eine (teilweise) Erstattung für Anbieter ohne Vertrag „im In- oder Ausland“, aber nur, wenn sie dieselben Voraussetzungen erfüllen wie die Vertragspartner, insbesondere eine aufrechte Gewerbeberechtigung als Friseur und Perückenmacher. Wie hoch die Erstattung dann ist, sagt die ÖGK nicht. Zu Perücken, die online gekauft werden, äußert sie sich nicht. Ein Händler auf einem Marktplatz wie AliExpress, der eine solche Qualifikation nicht nachweisen kann, erfüllt die Bedingung nach dem Wortlaut nicht. Fragen Sie die ÖGK deshalb vor der Bestellung. Als Ersatzperücke oder als Perücke, die Sie selbst bezahlen, kann ein Online-Kauf trotzdem sinnvoll sein.</p>

<h2>Hilfsorganisationen und weitere Hilfe</h2>
<p>Eine Organisation, die in Österreich nachweislich Perücken bezahlt, haben wir nicht gefunden. Die Österreichische Krebshilfe nennt in ihren Broschüren eine finanzielle Soforthilfe in Härtefällen; ob diese auch für eine Perücke gilt, konnten wir nicht bestätigen. Fragen Sie dort direkt nach.</p>

<h2>Was wir nicht bestätigen konnten</h2>
<ul>
<li>Wie viel die ÖGK bei einem Anbieter ohne Vertrag erstattet. Es könnte in der Satzung oder Krankenordnung der ÖGK stehen, die wir nicht gelesen haben. Fragen Sie die ÖGK.</li>
<li>Ob die ÖGK eine online gekaufte Perücke erstattet: Die ÖGK sagt dazu nichts.</li>
<li>Ob die Österreichische Krebshilfe bei den Kosten einer Perücke hilft.</li>
<li>Die Regeln anderer Krankenversicherungsträger als der ÖGK: Fragen Sie Ihren Versicherungsträger.</li>
<li>Steuer: Die Seiten des BMF nennen Perücken nicht; der Fall von 2010 ist eine einzelne Entscheidung. Fragen Sie Ihr Finanzamt oder eine Steuerberatung.</li>
</ul>
"""

AT_FAQ = [
    ("Zahlt die ÖGK eine Perücke bei Chemotherapie?",
     "Ja. Bei Haarausfall durch Chemo- oder Strahlentherapie kann jede Ärztin und jeder Arzt eine Standardperücke verordnen, und ein Vertragspartner rechnet ohne Vorbewilligung direkt mit der ÖGK ab. Sie zahlen 10 % Selbstbehalt, mindestens 46,20 € im Jahr 2026."),
    ("Wie hoch ist der Selbstbehalt für eine Perücke 2026?",
     "10 Prozent der Kosten, mindestens 46,20 €. Kinder bis 15 Jahre, Personen mit Anspruch auf erhöhte Familienbeihilfe und von der Rezeptgebühr befreite Personen zahlen keinen Selbstbehalt."),
    ("Zahlt die ÖGK eine Echthaarperücke?",
     "Mit vorheriger Bewilligung und hautfachärztlicher Begründung, unabhängig von der Ursache des Haarausfalls, bis zum Höchstbetrag von 1.848,00 € im Jahr 2026, abzüglich Selbstbehalt. Unter 18 Jahren ist für Echthaar kein besonderer medizinischer Grund nötig."),
    ("Bekomme ich eine Perücke bei Alopezie?",
     "Die ÖGK verwendet das Wort Alopezie nicht, sondern spricht von krankhaftem Haarausfall. Dafür brauchen Sie die vorherige Bewilligung der ÖGK und für die erste Perücke eine fachärztliche Verordnung."),
    ("Kann ich eine Perücke von der Steuer absetzen?",
     "Möglicherweise als außergewöhnliche Belastung, abzüglich des Ersatzes der Kasse. Das BMF nennt Perücken nicht ausdrücklich; der Unabhängige Finanzsenat hat 2010 in einem Einzelfall eine Echthaarperücke nach Chemotherapie anerkannt. Meist gilt ein einkommensabhängiger Selbstbehalt, bei einer Behinderung ab 25 % nicht."),
    ("Erstattet die ÖGK eine online gekaufte Perücke?",
     "Die ÖGK äußert sich dazu nicht. Für Anbieter ohne Vertrag im In- oder Ausland gibt es eine teilweise Erstattung nur, wenn der Anbieter gleich qualifiziert ist wie die Vertragspartner, insbesondere mit Gewerbeberechtigung als Friseur und Perückenmacher. Fragen Sie die ÖGK vor der Bestellung."),
]

ARTICLES += [
    dict(
        key="coverage", region="de-DE",
        slug=SLUG_DE,
        title="Perücke von der Krankenkasse: Was die GKV in Deutschland 2026 zahlt",
        h1="Perücke auf Rezept: Was die Krankenkasse in Deutschland zahlt",
        desc="Perücke als Hilfsmittel in Deutschland: Verordnung, Vertragspartner, Zuzahlung 5 bis 10 €, Höchstpreise der Ersatzkassen ab Februar 2026, Regeln für Männer und Echthaar, Kauf online und im Ausland. Geprüft an amtlichen Quellen.",
        lede="Eine Perücke bei Haarausfall durch Chemotherapie oder Alopezie kostet schnell mehrere hundert Euro. Wer sie bezahlt, regeln das Sozialgesetzbuch, die Verträge der Krankenkassen und Urteile der Sozialgerichte. Hier steht, was diese Quellen tatsächlich sagen, geprüft an den amtlichen Texten am 5. Dezember 2026.",
        body=DE_BODY, faq=DE_FAQ,
        sources=src("sgb5_33", "sgb5_61", "sgb5_13", "vdek34", "tk_kv", "bsg2015", "lsg_by", "lsg_nds", "dak", "barmer", "hkk", "dkh_rg", "estdv64"),
        shop=[("Kurze Pixie-Perücken", "pixie cut wig human hair"), ("Bob-Perücken", "bob wig human hair"), ("Perücken mit Pony", "wig with bangs human hair"),
              ("Haarteile und Topper", "hair topper human hair"), ("Perücken-Haltebänder", "wig grip band"), ("Unterziehhauben", "wig cap liner")],
    ),
    dict(
        key="coverage", region="de-CH",
        slug=SLUG_CH,
        title="Perücke von IV oder AHV: Was in der Schweiz bezahlt wird",
        h1="Perücke bei Haarausfall: Was IV und AHV in der Schweiz bezahlen",
        desc="Perücke in der Schweiz: IV bis CHF 1 500 pro Jahr, AHV bis CHF 1 000, warum die Grundversicherung nichts zahlt, Formulare 001.002 und 009.001, Kauf im Ausland und Steuerabzug. Geprüft an amtlichen Quellen.",
        lede="Wer in der Schweiz wegen einer Krebsbehandlung oder einer Krankheit die Haare verliert, bekommt eine Perücke nicht von der Krankenkasse, sondern von der IV oder der AHV. Hier steht, was die Kreisschreiben und Merkblätter des Bundes tatsächlich sagen, geprüft am 5. Dezember 2026.",
        body=CH_BODY, faq=CH_FAQ,
        sources=src("khmi", "mb403", "mb302", "ksha", "migel", "estv11a"),
        shop=[("Kurze Pixie-Perücken", "pixie cut wig human hair"), ("Bob-Perücken", "bob wig human hair"), ("Perücken mit Pony", "wig with bangs human hair"),
              ("Hüte mit angesetzten Haaren", "hat with hair attached"), ("Perücken-Haltebänder", "wig grip band"), ("Unterziehhauben", "wig cap liner")],
    ),
    dict(
        key="coverage", region="de-AT",
        slug=SLUG_AT,
        title="Perücke von der ÖGK: Selbstbehalt, Bewilligung und Höchstbetrag in Österreich 2026",
        h1="Perücke auf Rezept: Was die ÖGK in Österreich übernimmt",
        desc="Perücke in Österreich: Verordnung bei Chemo- oder Strahlentherapie ohne Vorbewilligung, Selbstbehalt mindestens 46,20 €, Echthaar bis 1.848,00 €, eine Perücke pro Jahr, Anbieter ohne Vertrag und Steuer. Geprüft an amtlichen Quellen.",
        lede="Die Österreichische Gesundheitskasse (ÖGK) zahlt Perücken als Hilfsmittel, aber die Regeln hängen von der Ursache des Haarausfalls und vom Material ab. Hier steht, was die ÖGK und das Finanzministerium tatsächlich sagen, geprüft am 5. Dezember 2026.",
        body=AT_BODY, faq=AT_FAQ,
        sources=src("oegk_per", "oegk_hb", "bmf_ab", "bmf_beh", "ufs2010"),
        shop=[("Kurze Pixie-Perücken", "pixie cut wig human hair"), ("Bob-Perücken", "bob wig human hair"), ("Perücken ohne Kleber", "glueless wig human hair"),
              ("Haarteile und Topper", "hair topper human hair"), ("Perücken-Haltebänder", "wig grip band"), ("Unterziehhauben", "wig cap liner")],
    ),
]
