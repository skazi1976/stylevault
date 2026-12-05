# -*- coding: utf-8 -*-
"""Guides chute de cheveux en français (2026-12-05) : chimiothérapie, alopécie, et remboursement en France, Belgique et Suisse."""
# Faits : ae-hair-search/outreach_kit/research_hairloss_2026-12/guidance_chemo_alopecia.md,
# coverage_fr_be_nl.md (France, Belgique) et coverage_de_ch_at.md (Suisse), lus le 5 décembre 2026.
# Règles : aucune allégation de traitement, fourchettes avec leur source, les deux chiffres de la BAD ensemble,
# aucun numéro de téléphone, une perruque de place de marché n'est jamais « médicale », « prothèse capillaire » ni « remboursable ».

S = {  # sources, toutes consultées le 5 décembre 2026
    "acs_wig": ("American Cancer Society : les perruques en cas de chute de cheveux (révisé le 5 sept. 2024, en anglais)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society : la chute de cheveux (révisé le 20 déc. 2024, en anglais)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society : bien choisir un chapeau (révisé le 5 sept. 2024, en anglais)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute : chute de cheveux et traitement du cancer (revu le 15 janv. 2020, en anglais)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK : chute et affinement des cheveux (revu le 5 août 2026, en anglais)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK : perruques et autres façons de couvrir la tête (revu le 28 avr. 2026, en anglais)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan : les perruques pendant un traitement du cancer (en cours de révision depuis le 1er déc. 2026, en anglais)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan : la chute de cheveux (en cours de révision depuis le 1er déc. 2026, en anglais)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan : le refroidissement du cuir chevelu (en cours de révision depuis le 1er déc. 2026, en anglais)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org : les perruques (mis à jour le 25 juil. 2024, en anglais)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better : les perruques (en anglais)", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS : la chute de cheveux (revu le 24 janv. 2024, en anglais)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology : la pelade (mis à jour le 30 août 2023, en anglais)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology : pelade, prendre soin de soi (mis à jour le 30 août 2023, en anglais)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation : la pelade (en anglais)", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF : perruques et compléments capillaires, les bases (en anglais)", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF : perruques et compléments capillaires, achat, entretien et port (en anglais)", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF : soins du cuir chevelu et techniques de camouflage (en anglais)", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF : sourcils, outils et techniques (en anglais)", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF : cils, outils et techniques (en anglais)", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF : ressources sur les perruques (en anglais)", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF : groupes de soutien (en anglais)", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists : fiche sur la pelade (avril 2024, en anglais)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK : les perruques (mis à jour le 28 janv. 2026) et son guide des perruques (en anglais)", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK : trouver un groupe de soutien (en anglais)", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
}


def src(*keys):
    return [S[k] for k in keys]


BASE = "/fr/chute-cheveux/"
COVER_LINKS = f"""<ul>
<li><a href="{BASE}perruque-remboursement-france">France : Assurance maladie et complémentaire santé</a></li>
<li><a href="{BASE}perruque-remboursement-belgique">Belgique : INAMI et mutualités</a></li>
<li><a href="{BASE}perruque-remboursement-suisse">Suisse : AI, AVS et assurance maladie</a></li>
</ul>"""

CHEMO_BODY = """
<h2>Votre traitement va-t-il faire tomber vos cheveux ?</h2>
<p>Pas toutes les chimiothérapies. Cancer Research UK le dit simplement : seuls certains médicaments de chimiothérapie provoquent une chute ou un léger affinement des cheveux. Certains entraînent une chute complète, d'autres seulement un affinement, d'autres rien du tout. Les traitements à faible dose, en comprimés ou hebdomadaires font moins souvent tomber les cheveux que les fortes doses, et les thérapies ciblées et l'hormonothérapie provoquent généralement un affinement plutôt qu'une chute complète. Votre équipe d'oncologie sait ce que votre traitement provoque habituellement : posez-lui la question avant d'acheter quoi que ce soit.</p>
<p>Quand la chute survient, elle commence en général 2 à 3 semaines environ après le début du traitement, et elle est le plus souvent progressive. Beaucoup de personnes coupent leurs cheveux très court ou se rasent la tête avant qu'ils ne tombent : la chute est moins pénible, on garde une forme de maîtrise, et la perruque s'ajuste plus facilement.</p>

<h2>Quand choisir la perruque</h2>
<p>L'American Cancer Society, Cancer Research UK, Macmillan et Breastcancer.org conseillent tous de choisir la perruque, si possible, avant que les cheveux ne tombent. Il est plus facile de retrouver votre couleur et votre coupe tant que vous les avez encore, et vous avez le temps de vous habituer à la porter. Certaines personnes la portent déjà par moments, en plus de leurs propres cheveux, pour qu'elle leur soit familière.</p>
<p>Rien ne presse pour autant. Vous pouvez tout aussi bien choisir une perruque une fois les cheveux tombés : apportez alors quelques photos de vos cheveux d'avant le traitement.</p>

<h2>Retrouver votre couleur</h2>
<ul>
<li>Gardez une petite mèche prélevée sur le dessus du crâne, à l'avant, là où les cheveux sont en général les plus clairs (American Cancer Society).</li>
<li>Photographiez votre coupe actuelle de face, de profil et de dos.</li>
<li>Comparez les couleurs à la lumière naturelle, dehors ou près d'une fenêtre, et non sous l'éclairage d'un magasin.</li>
<li>On conseille souvent une teinte identique à la vôtre ou légèrement plus claire, car le traitement peut pâlir le teint. L'American Cancer Society note que les personnes aux cheveux noirs préfèrent parfois un brun foncé.</li>
</ul>
<p>En ligne, la couleur affichée à l'écran n'est jamais exacte. Demandez au vendeur une photo de la vraie couleur à la lumière du jour avant de commander, et vérifiez ce qui se passe si elle ne correspond pas.</p>

<h2>Votre tête peut rétrécir : choisissez un bonnet réglable</h2>
<p>Après la chute des cheveux, la tête peut perdre « jusqu'à une taille », selon les mots de l'American Cancer Society, et Macmillan dit la même chose : à mesure que les cheveux tombent, il faut une taille plus petite. Une perruque achetée pour une chevelure complète peut donc glisser plus tard. Cherchez un bonnet réglable (sangles ou attaches auto-agrippantes à l'arrière) et prévoyez un sous-bonnet ou un bandeau antiglisse pour compenser la différence.</p>
<p>Comment mesurer, selon l'American Cancer Society :</p>
<ul>
<li>Mouillez d'abord vos cheveux ou plaquez-les bien à plat.</li>
<li>Mesurez le tour de tête, la distance entre la lisière du front et la nuque (avant-arrière), et celle d'une oreille à l'autre en passant par le sommet.</li>
<li>Son guide des tailles, qui varie selon les marques : Petite, environ 21 pouces de tour (53 cm) ; Moyenne, environ 21,5 pouces (55 cm) ; Grande, environ 23 pouces (58 cm). Beaucoup de perruques se règlent jusqu'à 5 pouces (13 cm) grâce à des attaches auto-agrippantes.</li>
<li>Si vous êtes entre deux tailles, prenez celle qui se rapproche le plus de votre mesure la plus grande.</li>
</ul>
<p>À l'essayage : l'avant doit se placer environ un pouce (2,5 cm) au-delà de votre lisière naturelle, la perruque ne doit pas reposer sur les oreilles, et les pattes doivent se trouver devant les oreilles, sur les tempes. Si elle remonte, elle est trop petite. Portez une nouvelle perruque quelques heures chez vous avant de vous décider (Look Good Feel Better).</p>

<h2>Quel bonnet est le plus doux</h2>
<ul>
<li><b>Front lace</b> : une fine bordure de tulle à l'avant, qui donne une lisière d'aspect naturel.</li>
<li><b>Dessus monofilament</b> : un tulle respirant au sommet du crâne, où chaque cheveu est implanté à la main, ce qui permet de faire la raie à plusieurs endroits.</li>
<li><b>Bonnet entièrement noué main</b> : léger et respirant selon l'American Cancer Society, adapté à un cuir chevelu sensible pendant la chimiothérapie. Il coûte en général plus cher.</li>
</ul>
<p>Breastcancer.org conseille de chercher un front lace et un dessus monofilament. La plupart des perruques vendues sur les places de marché sont fabriquées à la machine avec un front lace ; un bonnet entièrement noué main est plus rare à petit prix, alors lisez attentivement la description du bonnet.</p>

<h2>Synthétique ou cheveux naturels</h2>
<p>Aucun des deux n'est « meilleur ». Les perruques synthétiques coûtent moins cher, sont déjà coiffées et demandent moins d'entretien. Les perruques en cheveux naturels coûtent plus cher et demandent plus de soin, mais se coupent, se coiffent et se colorent comme vos propres cheveux. Le conseil de l'American Cancer Society : choisissez ce qui vous fait vous sentir le mieux.</p>
<p>Deux points à connaître :</p>
<ul>
<li><b>La chaleur.</b> Une fibre synthétique ordinaire peut fondre ou frisotter. Tenez-la éloignée du sèche-cheveux, du fer à boucler et du lisseur, sauf si elle est indiquée comme résistante à la chaleur, ainsi que d'un four ouvert, des plaques de cuisson et des flammes (American Cancer Society).</li>
<li><b>La durée de vie.</b> Les sources divergent beaucoup. Pour le synthétique, elles annoncent de 3 à 9 mois de port ; pour les cheveux naturels, d'environ 9 mois à 3 ou 4 ans. Les cheveux naturels durent en général plus longtemps, mais méfiez-vous de tout chiffre isolé.</li>
</ul>
<p>Certaines personnes ont deux perruques, pour toujours en avoir une à porter pendant que l'autre est lavée (Macmillan, Cancer Research UK).</p>

<h2>Un mot franc sur les annonces « cheveux naturels » bon marché</h2>
<p>Alopecia UK et la National Alopecia Areata Foundation mettent toutes deux en garde contre les perruques « en cheveux naturels » vendues en ligne à des prix extrêmement bas : elles peuvent être entièrement synthétiques ou ne contenir qu'une petite part de cheveux naturels, et les photos d'illustration ressemblent rarement à la perruque reçue. Les perruques en cheveux naturels de salons spécialisés coûtent en général des centaines ou des milliers (Breastcancer.org cite environ 800 à 3 000 dollars ou plus). Une perruque de place de marché est un autre produit, à un autre prix. Elle peut faire une bonne perruque de tous les jours ou de rechange, mais lisez les avis d'acheteurs réels avec photos, vérifiez les conditions de retour et ne vous fiez pas à la seule description du vendeur.</p>

<h2>Confort et soin du cuir chevelu pendant le traitement</h2>
<ul>
<li>Quand les cheveux tombent, le cuir chevelu peut démanger, être douloureux ou sensible, et réagir davantage au froid, au vent et au soleil.</li>
<li>Portez un sous-bonnet ou un bonnet doux sous la perruque. Macmillan suggère un sous-bonnet fin en coton qui absorbe la transpiration ; le coton, le bambou et la soie sont parmi les matières les plus douces.</li>
<li>Sur la peau nue en extérieur, utilisez un écran solaire à large spectre d'au moins SPF 30, ou portez un chapeau (American Cancer Society, National Cancer Institute).</li>
<li>Ménagez les cheveux qui restent : un shampooing doux, pas plus de deux fois par semaine (American Cancer Society), une brosse souple, et séchez en tamponnant.</li>
<li>Retirez la perruque quand vous le pouvez, la nuit et sous la douche. Un bonnet de nuit doux limite le frottement sur l'oreiller.</li>
<li><b>Adhésif et colle :</b> Macmillan indique qu'un adhésif double face hypoallergénique peut être utilisé, mais demandez d'abord l'avis de votre médecin ou de votre infirmière, car la peau peut être sensible pendant le traitement. Un bandeau antiglisse rembourré est une alternative sans adhésif.</li>
<li>Si une perruque tient chaud, un modèle plus léger et plus court aide, ou un « halo » (des cheveux seulement sur le pourtour, porté sous un chapeau).</li>
</ul>

<h2>Le casque réfrigérant : parlez-en à votre équipe</h2>
<p>Le casque réfrigérant refroidit le cuir chevelu pendant la chimiothérapie, de sorte qu'une moindre quantité du médicament atteint les follicules pileux, et certaines personnes conservent davantage de cheveux. Cancer Research UK et Macmillan précisent qu'il ne fonctionne pas pour tout le monde, seulement avec certains médicaments, et qu'il n'est généralement pas proposé pour les cancers du sang ni avec une chimiothérapie en pompe ou en comprimés. C'est à votre équipe d'oncologie, et non à une boutique, de dire s'il vous convient.</p>

<h2>Rien ne vous oblige à porter une perruque</h2>
<p>Foulards, turbans, bonnets doux en coton, bonnets tricotés et chapeaux sont tout aussi valables, à la place d'une perruque ou les jours où elle vous pèse. Il existe des chapeaux et des foulards avec une frange ou des cheveux attachés, et des compléments capillaires pour un dessus de crâne clairsemé. Certaines personnes restent tête nue. Les sourcils et les cils peuvent aussi tomber : Macmillan suggère d'acheter à l'avance des produits pour les sourcils et les cils et d'apprendre à les utiliser tant que vous vous sentez bien.</p>

<h2>Après le traitement</h2>
<p>Les cheveux repoussent en général. Le National Cancer Institute indique qu'ils reviennent souvent 2 à 3 mois après la fin du traitement ; Cancer Research UK parle de 3 à 6 mois. La première repousse est souvent différente : plus fine, plus frisée ou plus raide, ou d'une autre couleur, et ces changements sont presque toujours temporaires. Chez un petit nombre de personnes, la chute peut être définitive, ce que Cancer Research UK associe surtout au docétaxel. Demandez à votre équipe à quoi vous attendre avec votre propre traitement.</p>

<h2>L'aide pour le coût</h2>
<p>En France, en Belgique et en Suisse, l'Assurance maladie, l'INAMI par l'intermédiaire de votre mutualité, ou l'AI et l'AVS peuvent participer au prix d'une perruque, mais à des conditions précises : prescription ou demande médicale, montant maximal, parfois type de vendeur et essayage sur place. Nous avons vérifié les règles pays par pays sur les sources officielles :</p>
""" + COVER_LINKS + """

<h2>Soutien</h2>
<p>Look Good Feel Better propose des ateliers gratuits, en ligne et en présentiel, sur les effets du traitement sur l'apparence. Au Royaume-Uni, Macmillan a une ligne d'écoute et une communauté en ligne. Le service de soins de support ou le service perruques de votre hôpital peut aussi vous aider pour l'ajustement.</p>
"""

CHEMO_FAQ = [
    ("Toutes les chimiothérapies font-elles tomber les cheveux ?",
     "Non. Seuls certains médicaments de chimiothérapie provoquent une chute des cheveux ; d'autres entraînent un léger affinement ou rien du tout (Cancer Research UK, American Cancer Society). Demandez à votre équipe d'oncologie ce que provoque habituellement votre traitement."),
    ("Quand acheter une perruque pour une chimiothérapie ?",
     "Si possible avant que les cheveux ne tombent : il est plus facile de retrouver votre couleur et votre coupe, et vous avez le temps de vous y habituer. La chute commence en général 2 à 3 semaines environ après le début du traitement. Rien ne presse : vous pouvez aussi choisir une perruque après."),
    ("Quelle taille de perruque choisir quand on perd ses cheveux ?",
     "La tête peut perdre jusqu'à une taille une fois les cheveux tombés (American Cancer Society) : choisissez un bonnet réglable et mesurez-vous avec les cheveux mouillés ou plaqués. Si vous êtes entre deux tailles, fiez-vous à votre mesure la plus grande."),
    ("Peut-on utiliser un adhésif ou de la colle à perruque pendant une chimiothérapie ?",
     "Demandez d'abord l'avis de votre médecin ou de votre infirmière, car la peau peut être sensible (Macmillan). Un bandeau antiglisse rembourré maintient une perruque sans adhésif."),
    ("Combien de temps dure une perruque ?",
     "Les sources divergent : d'environ 3 à 9 mois pour une perruque synthétique et d'environ 9 mois à 3 ou 4 ans pour des cheveux naturels, selon le port et l'entretien. Les cheveux naturels durent en général plus longtemps."),
    ("Les cheveux repoussent-ils pareil après une chimiothérapie ?",
     "Souvent pas au début. La repousse peut être plus fine, plus frisée ou plus raide, ou d'une autre couleur, et ces changements sont presque toujours temporaires. Chez un petit nombre de personnes, la chute peut être définitive."),
]

ALOPECIA_BODY = """
<h2>Les différentes formes, en bref</h2>
<p>La pelade (alopecia areata) est une maladie auto-immune : le système immunitaire s'attaque aux follicules pileux, ce qui provoque le plus souvent des plaques rondes sans cheveux sur le cuir chevelu. Elle peut aussi toucher la barbe, les sourcils, les cils et le corps. Elle ne laisse pas de cicatrice, si bien que les follicules peuvent encore produire des cheveux. La <b>pelade décalvante totale</b> (alopecia totalis) est la perte de tous les cheveux ; la <b>pelade universelle</b> (alopecia universalis) est la perte des poils et cheveux du cuir chevelu, du visage et du corps, et elle est rare (American Academy of Dermatology).</p>
<p>Personne ne peut prévoir l'évolution. La National Alopecia Areata Foundation (NAAF) indique qu'il n'existe aucun moyen de prévoir la chute et la repousse, et la British Association of Dermatologists souligne que la plupart des personnes connaissent de nouveaux épisodes. Ses chiffres : quand la chute est limitée, environ 4 personnes sur 5 retrouvent tous leurs cheveux en moins d'un an sans traitement ; quand plus de la moitié des cheveux est perdue au départ, ou la totalité à un moment quelconque, la probabilité d'une guérison complète est d'environ 1 sur 10. Les cheveux qui repoussent sont souvent blancs au début.</p>
<p>Une perruque ne traite pas la pelade, et rien ici n'est un conseil de traitement. Les dermatologues disent en revanche que certaines personnes préfèrent porter une perruque en attendant la repousse, et que pour certains patients, la perruque compte beaucoup pour se sentir soi-même.</p>

<h2>Perruque complète, complément capillaire ou camouflage</h2>
<ul>
<li><b>Plaques, chute légère :</b> les fibres capillaires densifiantes (il leur faut quelques cheveux auxquels s'accrocher), les poudres pour cuir chevelu et les sprays de retouche racines peuvent masquer les plaques. Ils ne traitent pas la chute (NAAF).</li>
<li><b>Chute au sommet ou partielle :</b> un complément capillaire (topper), une pièce partielle qui se clipse dans vos cheveux grâce à des peignes, se fond avec ce qui reste.</li>
<li><b>Chute étendue ou totale :</b> une perruque complète.</li>
<li><b>Les extensions</b> peuvent cacher des plaques dans des cheveux longs, mais la British Association of Dermatologists met en garde contre une tension excessive, qui peut provoquer une alopécie de traction.</li>
</ul>

<h2>Faire tenir une perruque sur un crâne sans cheveux</h2>
<p>Sans cheveux où la clipser, une perruque doit tenir autrement. Dans l'ordre de ce qu'il faut essayer d'abord :</p>
<ol>
<li><b>L'ajustement.</b> Mesurez soigneusement (voir plus bas). Une perruque qui glisse est en général d'abord une perruque de la mauvaise taille, avant d'être un problème de maintien.</li>
<li><b>Un bandeau antiglisse.</b> La NAAF décrit les compromis : le silicone tient bien sur la peau nue mais certains le trouvent collant ou chaud ; le velours est plus doux pour un cuir chevelu sensible ; la maille est plus fraîche mais tient parfois mal sans cheveux ; un bandeau velours et silicone combine confort et maintien.</li>
<li><b>Un bonnet qui tient.</b> Les bonnets de type médical ajoutent des doublures douces ou un maintien en silicone ; les bonnets noués main sont les plus confortables en cas de chute totale ou de cuir chevelu sensible, et les plus chers.</li>
<li><b>Un adhésif ou une colle</b>, s'il vous faut encore plus de maintien (voir la section suivante).</li>
</ol>
<p>S'il vous reste des cheveux, de petits clips cousus dans la perruque peuvent la tenir. Selon Alopecia UK, une perruque bien ajustée doit tenir pendant le sport et les jours de vent.</p>

<h2>Adhésif et colle, sans risque inutile</h2>
<ul>
<li>« Testez toujours un nouveau produit sur une petite zone », conseille la NAAF : appliquez-en un peu sur la peau d'abord et surveillez toute irritation due aux adhésifs, aux clips ou au nickel.</li>
<li>Avant d'appliquer, nettoyez et séchez le cuir chevelu. Étalez une fine couche de colle à la lisière, laissez-la devenir collante, puis appuyez le tulle du centre vers l'extérieur (NAAF).</li>
<li>Pour retirer, utilisez un dissolvant pour colle à perruque (ou de l'alcool à 91 %, qui selon la NAAF peut irriter un cuir chevelu sensible), attendez une à deux minutes et essuyez doucement. Retirez l'adhésif après chaque port.</li>
<li>Pour nager, une colle ou un adhésif double face résistant à l'eau tient mieux.</li>
</ul>

<h2>Ce que sont les perruques à ventouse, et pourquoi elles ne sont pas sur AliExpress</h2>
<p>Une perruque à ventouse (perruque « vacuum ») est fabriquée sur mesure à partir d'un moulage ou d'un scan de votre tête, et tient par effet de succion, sans adhésif ni colle. La NAAF indique qu'elles coûtent en général des milliers de dollars, et Alopecia UK cite environ 3 000 £. Elles exigent un crâne totalement dépourvu de cheveux et un entretien régulier, et il ne faut pas dormir avec. Ce sont des prothèses sur mesure de fabricants spécialisés. Une perruque de place de marché avec une bande de silicone ou un bonnet doublé de silicone n'est pas une perruque à ventouse, quoi qu'en dise l'annonce.</p>

<h2>Chaleur et transpiration</h2>
<p>Les suggestions de la NAAF pour la chaleur et le sport : une perruque plus courte et moins dense ; un bonnet simple à tresses cousues (wefts) ou une raie en monofilament, qui laissent mieux passer l'air ; et un bandeau en maille. Les perruques halo ou « hat fall », des cheveux seulement sur le pourtour portés sous un chapeau, sont l'option la plus fraîche. Les bordures fines effet peau et les bonnets en silicone ont l'air naturels mais peuvent tenir chaud, car la matière ne respire pas.</p>

<h2>Prendre ses mesures</h2>
<p>D'après le guide de la NAAF, c'est le tour de tête qui compte le plus. Partez de la lisière, à environ quatre doigts au-dessus des sourcils, passez juste au-dessus des oreilles jusqu'à la nuque et revenez au point de départ, ajusté mais en laissant passer un doigt. Mesurez aussi du front à la nuque, d'une oreille à l'autre par le sommet, et d'une tempe à l'autre par l'arrière. Si vous êtes entre deux tailles, prenez la plus grande : une perruque se resserre plus facilement qu'elle ne s'agrandit. Alopecia UK ajoute qu'une perruque qui « fait perruque » est souvent tout simplement trop grande, et que les sangles réglables ont leurs limites. Les tailles petites et grandes sont plus difficiles à trouver.</p>

<h2>Synthétique, synthétique résistant à la chaleur ou cheveux naturels</h2>
<ul>
<li><b>Synthétique classique</b> (NAAF) : déjà coiffée, moins chère, supporte l'humidité, en général pas de coiffage à chaud, environ 4 à 6 mois de port quotidien, peut avoir un aspect brillant.</li>
<li><b>Synthétique résistant à la chaleur :</b> accepte un coiffage à chaud limité mais frisotte au frottement contre les cols, les écharpes et les appuie-tête de voiture.</li>
<li><b>Cheveux naturels :</b> l'aspect le plus naturel ; se coupent, se colorent et se coiffent ; demandent le plus d'entretien, réagissent le plus à l'humidité, sèchent lentement, et peuvent durer des années avec du soin.</li>
</ul>
<p>Laquelle est la plus fraîche ou la plus légère ? Les organisations se contredisent, nous ne prétendrons donc pas le savoir. En pratique, le confort dépend davantage du bonnet et de la densité que de la fibre.</p>

<h2>Entretenir la perruque</h2>
<p>La NAAF suggère un lavage tous les 10 à 14 ports. Synthétique : eau fraîche et produits pour perruques synthétiques, séchage à l'air, et chaleur seulement si elle est indiquée comme résistante à la chaleur. Cheveux naturels : shampooing sans sulfates, protecteur thermique avant le coiffage, rangement sur une tête ou un support, et ne pas dormir ni se doucher avec.</p>

<h2>Prendre soin du cuir chevelu</h2>
<ul>
<li>Lavez-le quelques fois par semaine avec un nettoyant doux sans sulfates ; utilisez une crème hydratante sans parfum si la peau est sèche ou démange (NAAF).</li>
<li>Un sous-bonnet doux sous la perruque réduit les frottements.</li>
<li>En extérieur, l'American Academy of Dermatology conseille sur la peau nue un écran solaire à large spectre, résistant à l'eau, d'indice SPF 30 ou plus, à renouveler toutes les 2 heures et après avoir transpiré ou nagé, ou bien un chapeau ou une perruque.</li>
<li>Les cheveux préviennent normalement avant qu'on se cogne la tête : sans eux, attention aux portes basses, aux placards et aux branches (British Association of Dermatologists).</li>
</ul>

<h2>Sourcils et cils</h2>
<ul>
<li><b>Sourcils :</b> crayons, poudres et pochoirs (testez la teinte sur une petite zone d'abord), sourcils temporaires à transférer, ou postiches de sourcils, de petites pièces de cheveux collées sur l'arcade.</li>
<li><b>Sourcils semi-permanents :</b> selon la NAAF, le microblading dure environ 18 à 24 mois, peut laisser des cicatrices et ne convient pas à tous les types de peau ; choisissez une praticienne ou un praticien très expérimenté.</li>
<li><b>Cils :</b> faux cils en bande ou en bouquets (les plus légers sont plus confortables), ou faux cils magnétiques avec eye-liner magnétique, sans colle. Si vous utilisez de la colle à cils, la NAAF conseille une colle sans latex conçue pour les yeux sensibles, et un dissolvant plutôt que de tirer.</li>
<li>Sans sourcils ni cils, les yeux sont moins protégés : des lunettes, un chapeau ou un bandeau éponge aident (American Academy of Dermatology).</li>
</ul>

<h2>Acheter en ligne sans regret</h2>
<p>Pour une première perruque, Alopecia UK recommande un salon spécialisé pour les conseils de taille et d'ajustement, et la NAAF suggère une boutique spécialisée, médicale ou indépendante, où l'on peut essayer. Beaucoup de personnes achètent tout de même en ligne, surtout une deuxième perruque ou une perruque de tous les jours. La liste de contrôle de la NAAF pour l'achat en ligne :</p>
<ul>
<li>Un vendeur avec une politique de retour claire et un service client. Renseignez-vous d'abord sur d'éventuels frais de retour ; les perruques personnalisées ne sont souvent pas reprises.</li>
<li>Des avis publiés ailleurs que sur la page du vendeur, et de vraies photos et vidéos de clientes et clients. Les perruques ressemblent rarement à leurs photos d'illustration.</li>
<li>Méfiez-vous des « cheveux naturels » à un prix étonnamment bas. Alopecia UK prévient qu'il peut s'agir de perruques entièrement synthétiques ou contenant peu de cheveux naturels.</li>
</ul>

<h2>L'aide pour le coût</h2>
<p>Certains régimes participent au prix d'une perruque en cas d'alopécie, mais jamais sans conditions, et la NAAF rappelle qu'il n'y a aucune garantie. En Belgique, l'INAMI intervient par exemple pour une pelade touchant plus de 30 % de la surface du cuir chevelu, sur demande du dermatologue ; en Suisse, l'AI ne cite pas l'alopécie mais couvre la chute de cheveux due à une atteinte à la santé, à l'exclusion de la chute « normale ». Les règles diffèrent selon le pays, nous les avons donc vérifiées une à une :</p>
""" + COVER_LINKS + """

<h2>Soutien</h2>
<p>Vous n'avez pas à affronter cela seul ou seule. La NAAF anime des groupes de soutien aux États-Unis, Alopecia UK des groupes locaux et en ligne, et la British Association of Dermatologists rappelle que votre médecin peut vous orienter vers un psychologue ou un soutien entre pairs.</p>
"""

ALOPECIA_FAQ = [
    ("Quelle perruque choisir en cas de pelade décalvante totale ou universelle ?",
     "Une perruque bien ajustée qui tient sans cheveux où se clipser : un bonnet réglable, un sous-bonnet doux et un bandeau antiglisse, avec un adhésif ou une colle seulement si nécessaire. Les bonnets noués main sont les plus confortables sur un crâne nu, mais aussi les plus chers (NAAF)."),
    ("Comment empêcher une perruque de glisser quand on n'a plus de cheveux ?",
     "Vérifiez d'abord la taille, puis ajoutez un bandeau antiglisse (le silicone tient le mieux, le velours est le plus doux), choisissez un bonnet qui tient bien, et n'utilisez un adhésif ou une colle qu'après un test sur une petite zone de peau (NAAF)."),
    ("Peut-on acheter une perruque à ventouse sur AliExpress ?",
     "Non. Les perruques à ventouse sont des prothèses moulées sur mesure par des fabricants spécialisés, qui coûtent des milliers (NAAF ; Alopecia UK cite environ 3 000 £). Une annonce avec une bande de silicone n'est pas une perruque à ventouse."),
    ("Les cheveux repoussent-ils en cas de pelade ?",
     "C'est imprévisible. La British Association of Dermatologists indique qu'environ 4 personnes sur 5 avec une chute limitée retrouvent tous leurs cheveux en moins d'un an, mais qu'en cas de chute étendue ou totale la probabilité de guérison complète est d'environ 1 sur 10. Parlez de votre cas à un dermatologue."),
    ("Une perruque ou un complément capillaire soigne-t-il la pelade ?",
     "Non. Une perruque, un complément capillaire, des fibres ou des poudres masquent la chute des cheveux ; ils ne la traitent pas."),
    ("Une perruque en cheveux naturels bon marché est-elle vraiment en cheveux naturels ?",
     "Pas toujours. Alopecia UK et la NAAF préviennent que les perruques « en cheveux naturels » très bon marché peuvent être synthétiques ou contenir peu de cheveux naturels. Regardez les vraies photos d'acheteurs, les avis et la politique de retour."),
]

ARTICLES = [
    dict(
        key="chemo",
        slug="perruque-chimiotherapie",
        title="Perruque et chimiothérapie : quand la choisir, quelle taille, quelle couleur, quels soins",
        h1="Choisir une perruque pendant une chimiothérapie",
        desc="Quand choisir sa perruque, comment retrouver sa couleur, pourquoi le tour de tête change, quel bonnet est le plus doux et comment acheter en ligne sans regret. Vérifié auprès d'organismes de lutte contre le cancer.",
        lede="Perdre ses cheveux à cause d'un traitement est difficile, et choisir une perruque au milieu de tout le reste peut sembler être la tâche de trop. Ce guide rassemble ce que conseillent réellement l'American Cancer Society, le National Cancer Institute, Cancer Research UK, Macmillan, Breastcancer.org et Look Good Feel Better, pour choisir une fois, et bien.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy"),
        shop=[("Perruques courtes pixie", "pixie cut wig human hair"), ("Perruques carré", "bob wig human hair"), ("Perruques avec frange", "wig with bangs human hair"),
              ("Chapeaux avec cheveux", "hat with hair attached"), ("Bonnets doux en coton", "chemo cap cotton"), ("Sous-bonnets", "wig cap liner"),
              ("Bandeaux antiglisse", "wig grip band"), ("Bonnets de nuit en satin", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="perruque-alopecie",
        title="Perruque pour alopécie et pelade : maintien, colle, confort et soin du cuir chevelu",
        h1="Perruque et alopécie : ce qui tient, ce qui est confortable, ce qu'il faut éviter",
        desc="Faire tenir une perruque sur un crâne nu, bandeau antiglisse, adhésif ou colle, compléments capillaires pour une chute partielle, sourcils et cils, et acheter en ligne prudemment. D'après la NAAF, Alopecia UK et des dermatologues.",
        lede="Avec une alopécie, la perruque n'est ni un accessoire de mode ni un traitement : c'est une façon de se sentir soi-même en vivant avec une maladie imprévisible. Ce guide réunit les conseils pratiques de la National Alopecia Areata Foundation, d'Alopecia UK, de l'American Academy of Dermatology et de la British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl"),
        shop=[("Perruques sans colle", "glueless wig human hair"), ("Compléments capillaires", "hair topper human hair"), ("Perruques carré court", "bob wig human hair"),
              ("Bandeaux antiglisse", "wig grip band"), ("Sous-bonnets", "wig cap liner"), ("Faux cils magnétiques", "magnetic eyelashes"),
              ("Complément capillaire homme", "toupee hair system")],
    ),
]


# ---- Remboursement par pays (recherche : coverage_fr_be_nl.md et coverage_de_ch_at.md, lus le 5 décembre 2026) ----
S.update({
    # France
    "fr_arrete": ("Légifrance : arrêté du 16 octobre 2025 sur les prothèses capillaires (JORF du 17 octobre 2025)", "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052399013"),
    "fr_tarif": ("Légifrance : avis relatif à la tarification des prothèses capillaires (JORF du 17 octobre 2025, valeurs au 1er janvier 2026)", "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052399285"),
    "fr_decret": ("Légifrance : décret n° 2025-1131 du 26 novembre 2025 (contrats responsables, JORF du 27 novembre 2025)", "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052858559"),
    "fr_forum1": ("Forum des assurés ameli : réponse d'un expert ameli sur la base de 350 € (27 avril 2026)", "https://forum-assures.ameli.fr/questions/3701205-2026-perruques-integralement-remboursees-ordonnance-medicale-prix"),
    "fr_forum2": ("Forum des assurés ameli : réponse d'un expert ameli sur la classe I (22 juillet 2026)", "https://forum-assures.ameli.fr/questions/3748057-remboursement-protheses-capillaires"),
    "fr_inca": ("Institut national du cancer : prothèses et appareillages (mis à jour le 24 décembre 2025 ; certains montants sont antérieurs à 2026)", "https://cancer.fr/personnes-malades/droits-et-demarches/demarches-administratives-et-sociales/prise-en-charge-financiere/protheses-et-appareillages"),
    "fr_inca19": ("Institut national du cancer : fiche pour la pratique, prescription des prothèses externes (avril 2019)", "https://www.cancer.fr/Media/files/fiche-pour-la-pratique-prescription-des-protheses-externes-2019-mel-240222"),
    # Belgique
    "be_inami": ("INAMI : conditions de remboursement des prothèses capillaires et accessoires destinés à couvrir la tête (en vigueur depuis le 1er mars 2025, PDF français et néerlandais)", "https://www.inami.fgov.be/SiteCollectionDocuments/conditions_voorwaarden_DM_MH_protheses_capillaires_haarprothesen_FRNL.pdf"),
    "be_riziv": ("INAMI : matériel médical délivré en pharmacie (page en néerlandais)", "https://www.riziv.fgov.be/nl/themas/kost-terugbetaling/door-ziekenfonds/medisch-hulpmiddel-materiaal/medisch-materiaal-apotheek/Paginas/default.aspx"),
    "be_partenamut": ("Partenamut : perruque médicale (page sans date, consultée le 5 décembre 2026)", "https://www.partenamut.be/fr/remboursements-avantages/materiel-medical/perruque-medicale"),
    "be_fcc": ("Fondation contre le Cancer : critères et conditions pour l'octroi de l'aide financière (juin 2026)", "https://cancer.be/wp-content/uploads/2026/06/Criteres-et-conditions-pour-loctroi-de-laide-financiere.pdf"),
    # Suisse
    "ch_khmi": ("OFAS : circulaire sur la remise des moyens auxiliaires par l'assurance-invalidité, n° 1004, 1024, 2035 et 2036 (état au 1er janvier 2027 ; passages sur les perruques inchangés depuis 2022 ; version allemande)", "https://sozialversicherungen.admin.ch/de/d/6380/download"),
    "ch_403": ("AVS/AI : mémento 4.03 sur les moyens auxiliaires de l'AI (état au 1er janvier 2024, version allemande)", "https://www.ahv-iv.ch/p/4.03.d"),
    "ch_302": ("AVS/AI : mémento 3.02 sur les moyens auxiliaires de l'AVS (état au 1er janvier 2024, version allemande)", "https://www.ahv-iv.ch/p/3.02.d"),
    "ch_ksha": ("OFAS : circulaire sur la remise des moyens auxiliaires par l'assurance-vieillesse, n° 5.56 (valable dès le 1er janvier 2023, version allemande)", "https://sozialversicherungen.admin.ch/de/d/6412/download"),
    "ch_lima": ("OFSP : Liste des moyens et appareils (LiMA), édition du 1er janvier 2026 (PDF en allemand)", "https://www.bag.admin.ch/dam/de/sd-web/DKV3bmJOvdSj/Mittel-und%20Gegenst%C3%A4ndeliste%20per%2001.01.2026.pdf"),
    "ch_ligue": ("Ligue suisse contre le cancer : perruques et foulards (page en allemand, sans date)", "https://www.krebsliga.ch/ueber-krebs/nebenwirkungen/veraendertes-aussehen/peruecken-und-kopftuecher/"),
    "ch_ligue_be": ("Ligue bernoise contre le cancer : liste de coiffeurs pour perruques (mise à jour 2024, en allemand)", "https://bern.krebsliga.ch/angebote/koerperbild/-dl-/fileadmin/user_upload/content/Liste_Coiffures_f%C3%BCr_Per%C3%BCcken_aktualisiert_2024.pdf"),
    "ch_afc": ("AFC : circulaire n° 11a sur la déduction des frais de maladie et des frais liés au handicap (26 mai 2026, version allemande)", "https://www.estv.admin.ch/dam/de/sd-web/zmpC2043uHr7/1-011a-D-2026-de.pdf"),
})

FR_BODY = """
<div class="callout"><b>En bref.</b> Depuis le 1er janvier 2026, la base de remboursement de l'Assurance maladie est de 350 € pour toutes les perruques (prothèses capillaires totales), quelle que soit leur classe, avec un prix limite de vente de 350 € en classe I, 700 € en classe II, 1 000 € en classe III et aucun plafond en classe IV. Un contrat de complémentaire santé responsable doit couvrir la classe II jusqu'à 700 €. Condition essentielle : une ordonnance et, pour une première perruque, un essayage sur place chez un distributeur qui remplit les conditions de 2026.</div>

<h2>Qui paie, et combien</h2>
<p>La réforme de la nomenclature des prothèses capillaires s'applique depuis le 1er janvier 2026 : elle crée quatre classes de prothèses totales. Le prix limite de vente est le prix maximal fixé pour chaque classe.</p>
<div class="table-wrap"><table>
<thead><tr><th>Régime</th><th>Montant (2026)</th><th>Conditions</th></tr></thead>
<tbody>
<tr><td>Assurance maladie, classe I (code LPP 1278571)</td><td>Base de remboursement 350 €, prix limite de vente 350 €</td><td>Ordonnance ; distributeur qui remplit les conditions de 2026. Définition 2026 de la classe I non lue ; en 2019, l'Institut national du cancer la décrivait comme synthétique, avec au moins 15 cm² implantés à la main.</td></tr>
<tr><td>Assurance maladie, classe II (code LPP 1281372)</td><td>Base de remboursement 350 €, prix limite de vente 700 €</td><td>Cheveux naturels sur au moins 30 % de la surface, ou synthétique avec une zone implantée à la main de plus de 100 cm². « Prise en charge renforcée ».</td></tr>
<tr><td>Assurance maladie, classe III (code LPP 1237253)</td><td>Base de remboursement 350 €, prix limite de vente 1 000 €</td><td>Au moins 50 % de cheveux naturels et une zone implantée à la main de plus de 50 cm².</td></tr>
<tr><td>Assurance maladie, classe IV (code LPP 1283684)</td><td>Base de remboursement 350 €, pas de prix limite de vente</td><td>Implantation intégrale de cheveux naturels.</td></tr>
<tr><td>Complémentaire santé, contrat responsable</td><td>Classe II prise en charge au-delà de la base, dans la limite du prix limite de vente de 700 €</td><td>Décret du 26 novembre 2025, en vigueur depuis fin novembre 2025. Ne vise que la classe II ; pour les classes III et IV, tout supplément dépend de votre contrat.</td></tr>
<tr><td>C2S ou AME</td><td>Tiers payant : pas d'avance de la part de l'Assurance maladie</td><td>Selon l'Institut national du cancer.</td></tr>
</tbody></table></div>
<p>Un expert ameli l'a confirmé sur le forum des assurés le 27 avril 2026 : la base de remboursement est fixée à 350 € pour les classes I, II, III et IV. Le taux appliqué par l'Assurance maladie à cette base, en particulier pour la classe I, n'a pas pu être vérifié sur une page officielle lisible ; un autre expert ameli indique que l'Assurance maladie et la complémentaire interviennent toutes deux pour la classe I.</p>
<p><b>Prothèses partielles et accessoires.</b> Jusqu'à trois accessoires (turban, foulard, bonnet ou autre accessoire textile, par exemple) peuvent être pris en charge à la place d'une prothèse totale : les deux ne se cumulent pas. Pour les montants, nous n'avons trouvé que ceux d'avril 2019 (fiche de l'Institut national du cancer) : prothèse partielle, base et prix limite de 125 € ; trois accessoires, base de 20 € et prix limite de 40 €. Nous n'avons pas pu confirmer qu'ils s'appliquent encore en 2026.</p>
<p><b>Qui est concerné.</b> La fiche de l'Institut national du cancer de 2019 vise les adultes et les enfants atteints d'une alopécie temporaire ou définitive, partielle ou totale, consécutive à une maladie ou à son traitement, donc pas seulement après une chimiothérapie. Nous n'avons pas trouvé de liste d'indications dans les textes de 2025.</p>

<h2>Comment obtenir le remboursement, étape par étape</h2>
<ol>
<li>Demandez une ordonnance de prothèse capillaire. Les règles de 2026 sur qui peut la rédiger n'ont pas pu être vérifiées ; en 2019, l'Institut national du cancer indiquait que le médecin généraliste pouvait la rédiger (ordonnance bizone).</li>
<li>Choisissez un distributeur qui remplit les conditions de 2026 : personnel titulaire d'un diplôme de coiffeur, de perruquier-posticheur ou de professionnel de santé, avec une formation complémentaire ; un espace d'essayage isolé ; au moins 15 modèles proposés. L'Institut national du cancer renvoie à l'annuaire santé d'ameli, profession « Fournisseur de matériel médical et paramédical ».</li>
<li>Essayez sur place. Une première perruque n'est prise en charge qu'après un essayage sur site, et le distributeur doit vous dire que l'essayage n'engage pas l'achat.</li>
<li>Avant de payer, vérifiez la classe de la perruque et son prix, et demandez à votre complémentaire santé ce qu'elle prend en charge pour cette classe.</li>
<li>Si vous bénéficiez de la C2S ou de l'AME, vous n'avancez pas la part de l'Assurance maladie (tiers payant).</li>
<li>Pour la suite : selon la fiche de 2019, un renouvellement est possible au bout de 12 mois après la prise en charge précédente, et un renouvellement plus tôt, justifié, peut être demandé au service médical de la CPAM. L'Institut national du cancer indique que l'ordonnance se renouvelle tous les ans.</li>
</ol>

<h2>Acheter en ligne ou à l'étranger</h2>
<p>L'arrêté de 2025 réserve la vente à distance sans essayage aux seuls renouvellements, et une première perruque n'est prise en charge qu'après un essayage sur site chez un distributeur qui remplit les conditions de 2026. L'Institut national du cancer écrit que les prothèses capillaires achetées sur internet ne peuvent pas être remboursées par l'Assurance maladie. Une perruque commandée sur une place de marché étrangère comme AliExpress ne remplit pas ces conditions : elle ne sera pas remboursée. Nous n'avons trouvé aucun texte officiel sur les achats hors de l'Union européenne. Une perruque achetée en ligne peut tout de même avoir du sens comme perruque de rechange, ou comme perruque que vous payez vous-même.</p>

<h2>Associations et autres aides</h2>
<ul>
<li><b>C2S et AME :</b> tiers payant, sans avance de la part de l'Assurance maladie (Institut national du cancer).</li>
<li><b>Complémentaire santé :</b> au-delà de l'obligation sur la classe II, le niveau de prise en charge dépend de votre contrat.</li>
<li>Nous n'avons pas vérifié d'aide associative pour les perruques en France sur une source primaire ; nous n'en citons donc aucune. Le service social de votre hôpital peut vous renseigner.</li>
</ul>

<h2>Ce que nous n'avons pas pu confirmer</h2>
<ul>
<li>Le taux de remboursement appliqué par l'Assurance maladie à la base de 350 €, notamment pour la classe I : demandez-le à votre CPAM.</li>
<li>Si un contrat responsable signé avant 2026 doit déjà couvrir la classe II jusqu'à 700 € : les sites non officiels se contredisent sur la période de transition. Demandez-le à votre complémentaire.</li>
<li>Le communiqué du ministère de la Santé annonce que la classe II est intégralement remboursée par l'Assurance maladie et la complémentaire, sans reste à charge ; nous n'avons pu en lire qu'un extrait.</li>
<li>Les montants 2026 pour les prothèses partielles et les accessoires, et les règles 2026 sur le prescripteur et le renouvellement : la page ameli sur les perruques n'a pas pu être consultée. Vérifiez-la ou demandez à votre CPAM.</li>
<li>Le remboursement d'une perruque achetée auprès d'un vendeur situé hors de l'Union européenne : aucun texte trouvé.</li>
</ul>
"""

FR_FAQ = [
    ("Combien la Sécurité sociale rembourse-t-elle une perruque en 2026 ?",
     "Depuis le 1er janvier 2026, la base de remboursement de l'Assurance maladie est de 350 € pour toutes les classes de perruques. Les prix limites de vente sont de 350 € (classe I), 700 € (classe II), 1 000 € (classe III), sans plafond pour la classe IV. Le taux appliqué à la base n'a pas pu être confirmé : demandez-le à votre CPAM."),
    ("Une perruque est-elle remboursée à 100 % ?",
     "Un contrat de complémentaire santé responsable doit couvrir la classe II jusqu'à son prix limite de 700 €, et le ministère de la Santé annonce une classe II sans reste à charge (nous n'avons pu en lire qu'un extrait). Pour les classes III et IV, tout ce qui dépasse dépend de votre contrat."),
    ("Une perruque achetée sur internet est-elle remboursée ?",
     "Pas une première perruque : elle n'est prise en charge qu'après un essayage sur site chez un distributeur qui remplit les conditions de 2026. La vente à distance sans essayage est réservée aux renouvellements. L'Institut national du cancer indique que les perruques achetées sur internet ne sont pas remboursées."),
    ("Quelle est la différence entre les classes de perruques ?",
     "Classe II : cheveux naturels sur au moins 30 % de la surface, ou synthétique avec plus de 100 cm² implantés à la main. Classe III : au moins 50 % de cheveux naturels et plus de 50 cm² implantés à la main. Classe IV : implantation intégrale de cheveux naturels. La définition 2026 de la classe I n'a pas pu être lue."),
    ("Faut-il une ordonnance pour une perruque remboursée ?",
     "Oui, l'arrêté de 2025 fait référence à l'ordonnance du prescripteur. Les règles de 2026 sur qui peut la rédiger n'ont pas pu être vérifiées ; en 2019, le médecin généraliste pouvait la rédiger."),
    ("Tous les combien peut-on avoir une nouvelle perruque remboursée ?",
     "Selon la fiche de l'Institut national du cancer de 2019, au bout de 12 mois, avec la possibilité de demander un renouvellement plus tôt, justifié, au service médical de la CPAM. La règle de 2026 n'a pas pu être confirmée."),
]

BE_BODY = """
<div class="callout"><b>En bref.</b> L'assurance obligatoire soins de santé (INAMI) intervient, par l'intermédiaire de votre mutualité, à hauteur de 180 € pour une perruque, ou de 270 € en cas d'alopécie cicatricielle due à une radiothérapie, sans jamais dépasser le montant réellement payé. À la place, elle peut intervenir jusqu'à 120 € pour trois couvre-chefs au maximum ; les deux ne se cumulent pas. Condition principale : une calvitie totale après une chimiothérapie ou une radiothérapie, ou une pelade ou une alopécie cicatricielle touchant plus de 30 % de la surface, avec une demande remplie par votre médecin ou dermatologue traitant.</div>

<h2>Qui paie, et combien</h2>
<p>Les conditions de l'INAMI sont en vigueur depuis le 1er mars 2025. Seules quatre situations ouvrent le droit à une intervention :</p>
<ol>
<li>une calvitie totale à la suite d'une radiothérapie et/ou d'une chimiothérapie antimitotique ;</li>
<li>une pelade (alopecia areata) touchant plus de 30 % de la surface ;</li>
<li>une alopécie cicatricielle d'origine physico-chimique, traumatique ou inflammatoire touchant plus de 30 % de la surface ;</li>
<li>une alopécie cicatricielle d'origine radiothérapeutique.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>Régime</th><th>Montant</th><th>Conditions</th></tr></thead>
<tbody>
<tr><td>INAMI, perruque (situations 1 à 3)</td><td>180 € (règles en vigueur depuis le 1er mars 2025)</td><td>Jamais plus que le montant réellement payé. Non cumulable avec l'intervention pour les couvre-chefs.</td></tr>
<tr><td>INAMI, perruque (situation 4)</td><td>270 €</td><td>Jamais plus que le montant réellement payé. Non cumulable avec l'intervention pour les couvre-chefs.</td></tr>
<tr><td>INAMI, couvre-chefs</td><td>Jusqu'à 120 €, pour trois accessoires au maximum</td><td>Situations 1 à 4, à la place de l'intervention pour une perruque.</td></tr>
<tr><td>Partenamut (avantage de la mutualité, exemple)</td><td>Une autre intervention du même montant que l'assurance obligatoire (par exemple 270 € + 270 €)</td><td>Seulement si l'assurance obligatoire intervient d'abord ; Partenamut intervient « uniquement en Belgique ». Page sans date.</td></tr>
<tr><td>Partenamut, assurance hospitalisation Hospitalia avec « Garantie Maladies graves »</td><td>Remboursement intégral</td><td>Si l'assurance obligatoire paie déjà une partie. Page sans date.</td></tr>
<tr><td>Fondation contre le Cancer</td><td>Aide financière de 1 000 € par an et par patient au maximum, pendant deux années consécutives au plus</td><td>Sous conditions de revenus, après l'assurance obligatoire et complémentaire ; les frais admis incluent les perruques ou autres couvre-chefs ; demande par un assistant social uniquement.</td></tr>
</tbody></table></div>
<p>Les avantages des autres mutualités (Mutualité chrétienne, Solidaris, Helan et d'autres) varient selon la mutualité et le produit ; nous n'avons pas pu les vérifier sur leurs pages.</p>

<h2>Comment obtenir l'intervention, étape par étape</h2>
<ol>
<li>Vérifiez que votre situation fait partie des quatre indications ci-dessus.</li>
<li>Faites remplir la demande : par votre médecin traitant pour une calvitie totale après chimiothérapie ou radiothérapie (situation 1), par votre dermatologue traitant pour les situations 2, 3 et 4.</li>
<li>Achetez la perruque ou les couvre-chefs et gardez une preuve de paiement probante : l'INAMI exige « toute preuve probante de paiement ».</li>
<li>Remettez la demande et la preuve de paiement à votre mutualité, et demandez-lui en même temps si elle accorde un avantage complémentaire.</li>
<li>Pour une nouvelle intervention : après une chimiothérapie ou une radiothérapie, seulement en cas de nouvelle calvitie totale due à un nouveau traitement, et au plus tôt deux ans après la date de la première facture de la fourniture précédente. Pour les situations 2 à 4, après deux ans à compter de la première facture.</li>
</ol>

<h2>Acheter en ligne ou à l'étranger</h2>
<p>Les conditions de l'INAMI ne fixent aucune exigence sur le type de vendeur ; elles demandent une preuve probante de paiement, et ne parlent ni d'achats en ligne ni d'achats à l'étranger. Aucun texte lu ne dit si une facture d'une place de marché étrangère comme AliExpress serait acceptée par une mutualité comme preuve de paiement : posez la question à votre mutualité avant d'acheter. Partenamut précise que son avantage complémentaire s'applique « uniquement en Belgique », ce qui exclut a priori un achat auprès d'un vendeur étranger. Une perruque achetée en ligne peut tout de même avoir du sens comme perruque de rechange, ou comme perruque que vous payez vous-même.</p>

<h2>Associations et autres aides</h2>
<ul>
<li><b>Fondation contre le Cancer :</b> une aide financière sous conditions de revenus, pour des frais qui incluent les prothèses (par exemple perruques ou autres couvre-chefs), uniquement après l'intervention de l'assurance obligatoire et complémentaire. Au maximum 1 000 € par an et par patient, pendant deux années consécutives au plus (le compteur repart en cas de rechute ou de nouveau cancer). La demande se fait uniquement par un assistant social (service social de la mutualité, de l'hôpital ou du CPAS), via financialhelp.cancer.be.</li>
<li><b>Votre mutualité :</b> certaines accordent un avantage complémentaire, comme Partenamut ; les montants diffèrent d'une mutualité à l'autre.</li>
</ul>

<h2>Ce que nous n'avons pas pu confirmer</h2>
<ul>
<li>Si une facture d'un vendeur en ligne étranger compte comme preuve probante de paiement : demandez-le à votre mutualité avant d'acheter.</li>
<li>Les montants des autres mutualités (Mutualité chrétienne, Solidaris, Helan et d'autres) : leurs pages n'ont pas pu être lues.</li>
<li>La page de Partenamut ne porte pas de date : vérifiez que l'avantage est toujours en vigueur.</li>
</ul>
"""

BE_FAQ = [
    ("Combien la mutuelle rembourse-t-elle pour une perruque en Belgique ?",
     "L'assurance obligatoire (INAMI) intervient à hauteur de 180 €, ou de 270 € pour une alopécie cicatricielle due à une radiothérapie, sans dépasser le montant payé. Certaines mutualités ajoutent un avantage : Partenamut, par exemple, verse une autre intervention du même montant, uniquement en Belgique."),
    ("La pelade donne-t-elle droit à un remboursement de perruque ?",
     "Oui, si la pelade touche plus de 30 % de la surface. La demande doit être remplie par votre dermatologue traitant, et l'intervention est de 180 €."),
    ("Peut-on cumuler une perruque et des turbans ou foulards remboursés ?",
     "Non. L'INAMI intervient soit pour une perruque (180 € ou 270 €), soit pour trois couvre-chefs au maximum (jusqu'à 120 €), mais les deux montants ne se cumulent pas."),
    ("Quand peut-on obtenir une nouvelle perruque remboursée ?",
     "Au plus tôt deux ans après la date de la première facture de la fourniture précédente. Après une chimiothérapie ou une radiothérapie, il faut en plus une nouvelle calvitie totale due à un nouveau traitement."),
    ("Une perruque achetée en ligne est-elle remboursée en Belgique ?",
     "Les règles de l'INAMI ne parlent pas des achats en ligne ou à l'étranger ; elles demandent une preuve probante de paiement. Demandez à votre mutualité avant d'acheter si elle acceptera la facture. L'avantage de Partenamut ne s'applique qu'en Belgique."),
    ("La Fondation contre le Cancer peut-elle aider à payer une perruque ?",
     "Oui, sous conditions de revenus et après l'intervention des assurances : son aide financière peut couvrir des perruques ou d'autres couvre-chefs, jusqu'à 1 000 € par an et par patient. La demande passe uniquement par un assistant social."),
]

CH_BODY = """
<div class="callout"><b>En bref.</b> En Suisse, une perruque n'est pas payée par l'assurance obligatoire des soins (LAMal) mais par l'assurance-invalidité (AI) : jusqu'à 1 500 CHF par année civile, TVA comprise, jusqu'à l'âge de référence AVS. Ensuite, l'AVS verse au maximum 1 000 CHF par an. Condition principale : une chute de cheveux due à une atteinte à la santé ou à son traitement, par exemple une radiothérapie ou une chimiothérapie, qui pèse sur votre apparence, avec un prix d'achat justifié et une facture que vous signez.</div>

<h2>Qui paie, et combien</h2>
<div class="table-wrap"><table>
<thead><tr><th>Régime</th><th>Montant</th><th>Conditions</th></tr></thead>
<tbody>
<tr><td>Assurance-invalidité (AI)</td><td>Jusqu'à 1 500 CHF par année civile, TVA comprise (montant inchangé depuis 2022)</td><td>Chute de cheveux due à une atteinte à la santé ou à son traitement, par exemple une radiothérapie ou une chimiothérapie, qui gêne les contacts sociaux ou le fait de se montrer en public. Pour les femmes, un effet considérable sur l'apparence suffit ; pour les hommes, des conditions supplémentaires s'appliquent, par exemple une calvitie temporaire due à une chimiothérapie ou des troubles psychiques. La chute de cheveux « normale » est exclue. Jusqu'à l'âge de référence AVS.</td></tr>
<tr><td>Assurance-vieillesse (AVS)</td><td>Jusqu'à 1 000 CHF par an</td><td>Personnes domiciliées en Suisse ayant atteint l'âge de référence, touchant leur rente de vieillesse entière par anticipation ou recevant des prestations complémentaires. Apparence affectée ; les cheveux qui s'éclaircissent avec l'âge sont exclus.</td></tr>
<tr><td>Assurance obligatoire des soins (LAMal)</td><td>Rien : la LiMA au 1er janvier 2026 ne contient aucune perruque</td><td>L'AI et l'AVS passent avant l'assurance maladie.</td></tr>
<tr><td>Assurance complémentaire</td><td>Selon la Ligue bernoise contre le cancer, la complémentaire de certaines caisses prend en charge une partie des frais</td><td>Dépend de votre contrat ; non vérifié auprès d'un assureur.</td></tr>
</tbody></table></div>
<p><b>Ce que couvrent les 1 500 CHF de l'AI :</b> l'achat, y compris l'ajustement, la coloration, la coiffure, le nettoyage et les réparations. Le montant entier est disponible dès la première année, sans réduction au prorata. Les accessoires comme le shampooing ou les peignes ne sont pas couverts.</p>
<p><b>Fin du droit AI :</b> au plus tard à la fin du mois où vous atteignez l'âge de référence AVS, ou plus tôt si vous percevez votre rente de vieillesse entière par anticipation. Les personnes qui avaient déjà des moyens auxiliaires de l'AI les conservent (droits acquis).</p>

<h2>Comment faire la demande, étape par étape</h2>
<ol>
<li>Inscrivez-vous auprès de l'office AI de votre canton avec le formulaire 001.002 (demande de moyens auxiliaires de l'AI pour adultes). À l'âge de référence AVS ou après, utilisez le formulaire 009.001 (moyens auxiliaires de l'AVS), lui aussi envoyé à l'office AI cantonal.</li>
<li>Demandez à l'office AI, avant de commander, quels justificatifs il accepte, surtout si vous pensez acheter en ligne ou à l'étranger.</li>
<li>Achetez la perruque. Le fournisseur doit justifier le prix d'achat, et vous devez signer la facture.</li>
<li>Envoyez la facture signée à l'office AI. Pour l'AVS, la règle générale est que vous achetez le moyen auxiliaire vous-même.</li>
</ol>

<h2>Acheter en ligne ou à l'étranger</h2>
<p>La circulaire de l'OFAS sur les moyens auxiliaires de l'AI prévoit que si vous achetez vous-même, en Suisse ou à l'étranger, un moyen auxiliaire auquel vous avez droit, l'AI peut payer le prix effectif, dans la limite de son plafond. Pour les perruques, le prix d'achat doit toutefois être justifié par le fournisseur et la facture signée par la personne assurée. Aucune source ne dit si une facture de place de marché en ligne comme AliExpress remplit ces conditions : demandez à l'office AI avant de commander. La Ligue suisse contre le cancer indique que les patientes choisissent leur perruque dans un magasin spécialisé. Une perruque achetée en ligne peut tout de même avoir du sens comme perruque de rechange, ou comme perruque que vous payez vous-même.</p>

<h2>Associations et autres aides</h2>
<ul>
<li><b>Ligue suisse contre le cancer :</b> elle explique que les coûts sont pris en charge par l'AI ou l'AVS et donne les montants de 1 500 CHF et 1 000 CHF par an. Elle mentionne aussi les foulards, mais les règles officielles de l'AI et de l'AVS sur les perruques ne parlent pas de foulards : fiez-vous aux règles officielles.</li>
<li><b>Ligue bernoise contre le cancer :</b> elle publie une liste de coiffeurs pour perruques (mise à jour en 2024) et signale que certaines assurances complémentaires prennent en charge une partie des frais.</li>
</ul>

<h2>Ce que nous n'avons pas pu confirmer</h2>
<ul>
<li>Si une facture d'une place de marché en ligne respecte l'exigence d'un prix d'achat justifié par le fournisseur : demandez à l'office AI avant de commander.</li>
<li>Si votre forme d'alopécie est acceptée : les règles de l'AI ne citent pas l'alopécie, mais couvrent la chute de cheveux due à une atteinte à la santé. Posez la question à l'office AI.</li>
<li>Ce que paie votre assurance complémentaire : cela dépend du contrat.</li>
<li>Le texte de l'ordonnance fédérale elle-même n'a pas été lu ; les montants viennent des circulaires de l'OFAS et des mémentos AVS/AI.</li>
<li>La déduction fiscale d'une perruque payée de votre poche : pour l'impôt fédéral direct, les frais de maladie à votre charge sont déductibles au-delà de 5 % du revenu net, et les frais liés au handicap sans seuil, les bénéficiaires de prestations de l'AI comptant comme personnes handicapées (circulaire n° 11a de l'AFC, applicable dès la période fiscale 2027). Aucun texte officiel ne cite les perruques : demandez à votre administration fiscale.</li>
</ul>
"""

CH_FAQ = [
    ("L'assurance maladie rembourse-t-elle une perruque en Suisse ?",
     "Pas l'assurance obligatoire des soins (LAMal) : la LiMA au 1er janvier 2026 ne contient aucune perruque. La perruque est payée par l'AI, puis par l'AVS à l'âge de référence. Certaines assurances complémentaires prennent en charge une partie des frais, selon le contrat."),
    ("Combien l'AI paie-t-elle pour une perruque ?",
     "Jusqu'à 1 500 CHF par année civile, TVA comprise. Ce montant couvre l'achat, l'ajustement, la coloration, la coiffure, le nettoyage et les réparations, mais pas les accessoires comme le shampooing ou les peignes."),
    ("Qui paie la perruque après l'âge de la retraite ?",
     "L'AVS, jusqu'à 1 000 CHF par an, pour les personnes domiciliées en Suisse qui ont atteint l'âge de référence, touchent leur rente entière par anticipation ou reçoivent des prestations complémentaires. La demande se fait avec le formulaire 009.001."),
    ("Les hommes ont-ils droit à une perruque de l'AI ?",
     "Oui, mais à des conditions supplémentaires, par exemple une calvitie temporaire due à une chimiothérapie ou des troubles psychiques. Pour les femmes, un effet considérable sur l'apparence suffit."),
    ("Puis-je acheter ma perruque à l'étranger ou en ligne et me faire rembourser par l'AI ?",
     "L'AI peut payer un moyen auxiliaire acheté vous-même en Suisse ou à l'étranger, jusqu'à son plafond. Pour les perruques, le prix doit être justifié par le fournisseur et la facture signée par vous. Aucune source ne dit si une facture de place de marché en ligne suffit : demandez à l'office AI avant de commander."),
    ("L'alopécie est-elle couverte par l'AI ?",
     "Les règles de l'AI ne citent pas l'alopécie, mais elles couvrent la chute de cheveux due à une atteinte à la santé ou à son traitement ; la chute de cheveux normale est exclue. Demandez à l'office AI si votre situation est acceptée."),
]

ARTICLES += [
    dict(
        key="coverage", region="fr-FR",
        slug="perruque-remboursement-france",
        title="Perruque remboursée en France en 2026 : classes, base de 350 €, conditions",
        h1="Perruque remboursée en France : ce que paient l'Assurance maladie et la complémentaire",
        desc="Les quatre classes de perruques depuis le 1er janvier 2026, la base de 350 €, les prix limites de 350 à 1 000 €, la classe II et le contrat responsable, l'essayage obligatoire et l'achat sur internet. Vérifié sur Légifrance.",
        lede="Depuis le 1er janvier 2026, la prise en charge des perruques a changé en France. Voici ce que disent les textes officiels, vérifiés sur Légifrance, cancer.fr et le forum des assurés ameli le 5 décembre 2026, et ce que nous n'avons pas pu confirmer.",
        body=FR_BODY, faq=FR_FAQ,
        sources=src("fr_arrete", "fr_tarif", "fr_decret", "fr_forum1", "fr_forum2", "fr_inca", "fr_inca19"),
        shop=[("Perruques courtes pixie", "pixie cut wig human hair"), ("Perruques carré", "bob wig human hair"), ("Perruques avec frange", "wig with bangs human hair"),
              ("Chapeaux avec cheveux", "hat with hair attached"), ("Bandeaux antiglisse", "wig grip band"), ("Sous-bonnets", "wig cap liner")],
    ),
    dict(
        key="coverage", region="fr-BE",
        slug="perruque-remboursement-belgique",
        title="Perruque remboursée en Belgique : INAMI 180 € ou 270 €, mutualité, conditions",
        h1="Remboursement d'une perruque en Belgique : INAMI et mutualités",
        desc="L'intervention de l'INAMI pour une perruque (180 € ou 270 €) ou des couvre-chefs (120 €), les indications, la demande du médecin, le renouvellement après deux ans, les avantages de mutualité et l'aide de la Fondation contre le Cancer.",
        lede="En Belgique, l'assurance obligatoire intervient dans le prix d'une perruque après une chimiothérapie, une radiothérapie ou en cas de pelade étendue. Voici les conditions de l'INAMI, vérifiées sur ses documents officiels le 5 décembre 2026, et ce que nous n'avons pas pu confirmer.",
        body=BE_BODY, faq=BE_FAQ,
        sources=src("be_inami", "be_riziv", "be_partenamut", "be_fcc"),
        shop=[("Perruques courtes pixie", "pixie cut wig human hair"), ("Perruques carré", "bob wig human hair"), ("Chapeaux avec cheveux", "hat with hair attached"),
              ("Bonnets doux en coton", "chemo cap cotton"), ("Bandeaux antiglisse", "wig grip band"), ("Sous-bonnets", "wig cap liner")],
    ),
    dict(
        key="coverage", region="fr-CH",
        slug="perruque-remboursement-suisse",
        title="Perruque remboursée en Suisse : AI jusqu'à 1 500 CHF, AVS 1 000 CHF, LAMal",
        h1="Qui paie une perruque en Suisse : AI, AVS et assurance maladie",
        desc="L'AI paie jusqu'à 1 500 CHF par an pour une perruque, l'AVS jusqu'à 1 000 CHF ; l'assurance de base LAMal ne paie rien. Conditions, formulaires 001.002 et 009.001, achat en ligne ou à l'étranger.",
        lede="En Suisse, ce n'est pas l'assurance maladie de base qui paie la perruque, mais l'assurance-invalidité, puis l'AVS. Voici les règles, vérifiées dans les circulaires de l'OFAS, les mémentos AVS/AI et la LiMA le 5 décembre 2026, et ce que nous n'avons pas pu confirmer.",
        body=CH_BODY, faq=CH_FAQ,
        sources=src("ch_khmi", "ch_403", "ch_302", "ch_ksha", "ch_lima", "ch_ligue", "ch_ligue_be", "ch_afc"),
        shop=[("Perruques courtes pixie", "pixie cut wig human hair"), ("Perruques carré", "bob wig human hair"), ("Perruques sans colle", "glueless wig human hair"),
              ("Compléments capillaires", "hair topper human hair"), ("Bandeaux antiglisse", "wig grip band"), ("Sous-bonnets", "wig cap liner")],
    ),
]
