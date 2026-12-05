# -*- coding: utf-8 -*-
"""Spanish hair loss guides (2026-12-05): chemo + alopecia translated from hl_en.py, plus coverage for Spain (es-ES) and Mexico (es-MX) from coverage_es_mx_br.md."""

S = {  # fuentes, todas consultadas el 5 de diciembre de 2026
    "acs_wig": ("American Cancer Society: Pelucas para la caída del cabello (revisado el 5 de septiembre de 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society: Caída del cabello (revisado el 20 de diciembre de 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society: Cómo elegir el sombrero adecuado (revisado el 5 de septiembre de 2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute: Caída del cabello y tratamiento del cáncer (revisado el 15 de enero de 2020)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK: Caída y adelgazamiento del cabello (revisado el 5 de agosto de 2026)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK: Pelucas y otras formas de cubrirse la cabeza (revisado el 28 de abril de 2026)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan: Pelucas durante el tratamiento del cáncer (en revisión desde el 1 de diciembre de 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan: Caída del cabello (en revisión desde el 1 de diciembre de 2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan: Enfriamiento del cuero cabelludo (en revisión desde el 1 de diciembre de 2026)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org: Pelucas (actualizado el 25 de julio de 2024)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better: Pelucas", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS: Caída del cabello (revisado el 24 de enero de 2024)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology: Alopecia areata (actualizado el 30 de agosto de 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology: Alopecia areata, cuidados personales (actualizado el 30 de agosto de 2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation: Alopecia areata", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF: Pelucas y toppers, lo básico", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF: Pelucas y toppers, cómo comprarlos, cuidarlos y llevarlos", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF: Cuidado del cuero cabelludo y técnicas de camuflaje", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF: Cejas, herramientas y técnicas", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF: Pestañas, herramientas y técnicas", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF: Recursos sobre pelucas", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF: Grupos de apoyo", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists: Folleto sobre alopecia areata (abril de 2024)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK: Pelucas (actualizado el 28 de enero de 2026) y su Guía de pelucas", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK: Buscar un grupo de apoyo", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
    # España
    "es_sns": ("Ministerio de Sanidad: Prestación ortoprotésica del SNS (sin fecha en la página; consultado el 5 de diciembre de 2026)", "https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/CarteraDeServicios/ContenidoCS/6PrestacionOrtoprotesica/home.htm"),
    "es_aecc_faq": ("AECC: Preguntas frecuentes sobre cáncer de mama (revisado en septiembre de 2023)", "https://www.contraelcancer.es/es/todo-sobre-cancer/tipos-cancer/cancer-mama/mas-informacion/preguntas-frecuentes"),
    "es_aecc_prest": ("AECC: Préstamo de pelucas en AECC Guadalajara (2 de julio de 2013)", "https://www.contraelcancer.es/es/actualidad/noticias/prestamo-pelucas"),
    "es_boe": ("BOE-A-2026-9282: Resolución de 21 de abril de 2026 de MUFACE, ayudas 2026 (BOE núm. 103, 28 de abril de 2026)", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-9282"),
    "es_onda": ("Ayuntamiento de Onda: ayudas para peluca o prótesis capilar (4 de diciembre de 2023)", "https://www.onda.es/ond/news/new.php?id=2128"),
    "es_mechones": ("Mechones Solidarios: Pide tu peluca (sin fecha)", "https://www.mechonessolidarios.com/pidetupeluca"),
    "es_an": ("Fundación Ángela Navarro, en la web de la empresa Ángela Navarro (sin fecha)", "https://angelanavarro.com/fundacion-an/"),
    "es_aeat_can": ("Agencia Tributaria: Manual práctico IRPF 2025, deducción autonómica de Canarias por gastos de enfermedad", "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/gasto-enfermedad.html"),
    # México
    "mx_sat": ("SAT: Deducciones personales, gastos médicos (sin fecha; ejercicio 2025)", "https://sat.gob.mx/minisitio/DeduccionesPersonales/gastos_medicos.html"),
    "mx_imss": ("IMSS en gob.mx: #DonaTuMelenaChallenge (8 de octubre de 2018)", "https://www.gob.mx/imss/articulos/donatumelenachallenge"),
    "mx_bt_prog": ("Banco de Tapitas A.C.: Programas, Movimiento Rapunzel (consultado el 5 de diciembre de 2026)", "https://www.bancodetapitas.org/programas"),
    "mx_bt_faq": ("Banco de Tapitas A.C.: Preguntas frecuentes (consultado el 5 de diciembre de 2026)", "https://www.bancodetapitas.org/preguntas"),
}


def src(*keys):
    return [S[k] for k in keys]


ES_PATH = "/es/caida-cabello/ayudas-peluca-oncologica-espana"
MX_PATH = "/es/caida-cabello/ayudas-peluca-oncologica-mexico"

CHEMO_BODY = """
<h2>¿Tu tratamiento hará que se te caiga el pelo?</h2>
<p>No todas las quimioterapias lo hacen. Cancer Research UK lo explica sin rodeos: solo algunos fármacos de quimioterapia provocan caída del cabello o un ligero adelgazamiento. Unos causan una caída completa, otros solo hacen que el pelo se vuelva más fino y otros no afectan al pelo. Las pautas de dosis más bajas, en pastillas o semanales tienen menos probabilidad de provocar caída que las dosis altas, y los fármacos dirigidos y la hormonoterapia suelen causar adelgazamiento más que una caída completa. Tu equipo de oncología sabe qué suele ocurrir con tu tratamiento concreto, así que pregúntale antes de comprar nada.</p>
<p>Cuando el pelo se cae, suele empezar unas 2 o 3 semanas después del inicio del tratamiento, y normalmente de forma gradual. Muchas personas se cortan el pelo muy corto o se rapan antes de que se caiga: puede hacer la caída menos incómoda, da una sensación de control y facilita que la peluca ajuste bien.</p>

<h2>Cuándo elegir la peluca</h2>
<p>La American Cancer Society, Cancer Research UK, Macmillan y Breastcancer.org coinciden en que, si puedes, conviene elegir la peluca antes de que se caiga el pelo. Es más fácil igualar tu color y tu corte mientras todavía los tienes, y te da tiempo para acostumbrarte a llevarla. Algunas personas la usan durante un tiempo sobre su propio pelo o alternándola con él, para que ya les resulte familiar.</p>
<p>Pero no hay prisa. También puedes elegirla cuando el pelo ya se ha caído: lleva unas cuantas fotos de cómo era tu pelo antes del tratamiento.</p>

<h2>Cómo acertar con el color</h2>
<ul>
<li>Guarda un mechón pequeño de la parte delantera superior de la cabeza, donde el pelo suele ser más claro (American Cancer Society).</li>
<li>Hazte fotos de tu corte actual de frente, de lado y por detrás.</li>
<li>Compara los colores con luz natural, al aire libre o junto a una ventana, no bajo la luz de una tienda.</li>
<li>A menudo se recomienda un tono igual al tuyo o un poco más claro, porque el tratamiento puede hacer que la cara se vea más pálida. La American Cancer Society señala que las personas con pelo negro quizá prefieran un castaño oscuro.</li>
</ul>
<p>En internet, el color que ves en la pantalla nunca es exacto. Antes de comprar, pide al vendedor una foto del color real con luz de día y comprueba qué pasa si no coincide.</p>

<h2>Tu cabeza puede quedar más pequeña: elige un ajuste regulable</h2>
<p>Tras la caída del pelo, la cabeza puede quedar “hasta una talla más pequeña”, en palabras de la American Cancer Society, y Macmillan dice lo mismo: a medida que se cae el pelo necesitarás una talla menor. Una peluca comprada para una cabeza con todo el pelo puede resbalar después. Por eso conviene buscar un gorro regulable (tiras o pestañas de velcro en la nuca) y contar con una malla interior o una banda antideslizante para compensar la diferencia.</p>
<p>Cómo medir, según la American Cancer Society:</p>
<ul>
<li>Primero moja el pelo o alísalo bien pegado a la cabeza.</li>
<li>Mide el contorno completo de la cabeza, desde el nacimiento del pelo en la frente hasta la nuca (de delante hacia atrás) y de oreja a oreja pasando por encima.</li>
<li>Su guía de tallas, que varía según la marca: pequeña (Petite) unas 21 pulgadas (53 cm) de contorno, media (Average) unas 21,5 pulgadas (55 cm) y grande (Large) unas 23 pulgadas (58 cm). Muchas pelucas se ajustan hasta 5 pulgadas (13 cm) con pestañas de velcro.</li>
<li>Si estás entre dos tallas, guíate por la talla más cercana a tu medida más grande.</li>
</ul>
<p>Al probártela: la parte delantera debe quedar aproximadamente una pulgada (2,5 cm) por delante de tu línea natural del pelo, la peluca no debe tapar las orejas y las patillas deben quedar delante de las orejas, sobre las sienes. Si se sube, es demasiado pequeña. Lleva una peluca nueva en casa unas horas antes de decidir (Look Good Feel Better).</p>

<h2>Qué gorro es más suave</h2>
<ul>
<li><b>Frontal de encaje (lace front)</b>: un borde fino de encaje en la parte delantera que da una línea del pelo de aspecto natural.</li>
<li><b>Parte superior de monofilamento</b>: una malla transpirable en la coronilla donde cada pelo está insertado a mano, de modo que puedes hacerte la raya en más de un sitio.</li>
<li><b>Gorro tejido a mano (hand-tied)</b>: la American Cancer Society lo describe como ligero y transpirable, y adecuado para un cuero cabelludo sensible durante la quimioterapia. Suele costar más.</li>
</ul>
<p>Breastcancer.org aconseja buscar un frontal de encaje y una parte superior de monofilamento. La mayoría de las pelucas de marketplace están hechas a máquina con frontal de encaje; un gorro totalmente tejido a mano es menos frecuente a precios bajos, así que lee con atención la descripción del gorro.</p>

<h2>Pelo sintético o natural</h2>
<p>Ninguno es “mejor”. Las pelucas sintéticas cuestan menos, vienen ya peinadas y necesitan menos cuidados. Las de pelo natural cuestan más y requieren más mantenimiento, pero se pueden cortar, peinar y teñir como tu propio pelo. El consejo de la American Cancer Society es elegir la que te haga sentir mejor.</p>
<p>Dos cosas que conviene saber:</p>
<ul>
<li><b>El calor.</b> La fibra sintética normal puede derretirse o encresparse. Mantenla lejos del secador, el rizador y la plancha, salvo que esté indicada como resistente al calor, y también de hornos abiertos, fogones y llamas (American Cancer Society).</li>
<li><b>Cuánto dura.</b> Las fuentes difieren mucho. Para las pelucas sintéticas dan entre 3 y 9 meses de uso; para las de pelo natural, entre unos 9 meses y 3 o 4 años. El pelo natural suele durar más, pero toma cualquier cifra aislada con cautela.</li>
</ul>
<p>Algunas personas tienen dos pelucas, para llevar siempre una mientras lavan la otra (Macmillan, Cancer Research UK).</p>

<h2>Una advertencia sincera sobre los anuncios baratos de “pelo natural”</h2>
<p>Alopecia UK y la National Alopecia Areata Foundation advierten sobre las pelucas de “pelo natural” que se venden en internet a precios extremadamente bajos: pueden ser totalmente sintéticas o llevar solo una pequeña parte de pelo humano, y las fotos de catálogo rara vez se parecen a la peluca que llega. Las pelucas de pelo natural de los centros especializados suelen costar cientos o miles (Breastcancer.org habla de unos 800 a 3000 dólares o más en Estados Unidos). Una peluca de marketplace es otro producto a otro precio. Puede ser una buena peluca para el día a día o de repuesto, pero lee opiniones de compradores reales con fotos, revisa las condiciones de devolución y no te fíes solo de la descripción del vendedor.</p>

<h2>Comodidad y cuidado del cuero cabelludo durante el tratamiento</h2>
<ul>
<li>A medida que se cae el pelo, el cuero cabelludo puede picar, doler o estar sensible, y notar más el frío, el viento y el sol.</li>
<li>Lleva una malla o gorro interior suave debajo de la peluca. Macmillan aconseja una malla fina de algodón que absorba el sudor; el algodón, el bambú y la seda están entre los tejidos más suaves.</li>
<li>Con la piel al descubierto al aire libre, usa un protector solar de amplio espectro con un FPS de al menos 30, o ponte un sombrero (American Cancer Society, National Cancer Institute).</li>
<li>Trata con cuidado el pelo que te queda: un champú suave, no más de dos veces por semana (American Cancer Society), un cepillo blando, y sécalo a toques.</li>
<li>Quítate la peluca cuando puedas, por la noche y en la ducha. Un gorro suave para dormir reduce el roce con la almohada.</li>
<li><b>Cinta y pegamento:</b> Macmillan dice que se puede usar cinta adhesiva de doble cara hipoalergénica, pero consulta antes a tu médico o a tu enfermera, porque la piel puede estar sensible durante el tratamiento. Una banda antideslizante acolchada es una alternativa que no necesita adhesivo.</li>
<li>Si la peluca da calor, ayuda un estilo más ligero y corto, o un “halo” (pelo solo alrededor de los lados, que se lleva debajo de un sombrero).</li>
</ul>

<h2>Enfriamiento del cuero cabelludo: pregunta a tu equipo</h2>
<p>El enfriamiento del cuero cabelludo (el “gorro frío”) enfría el cuero cabelludo durante la quimioterapia para que llegue menos fármaco a los folículos, y algunas personas conservan más pelo. Cancer Research UK y Macmillan explican que no funciona en todo el mundo, que solo sirve con ciertos fármacos y que normalmente no se ofrece en los cánceres de la sangre ni con quimioterapia en bomba o en pastillas. Si te conviene o no es una pregunta para tu equipo de oncología, no para una tienda.</p>

<h2>No tienes por qué llevar peluca</h2>
<p>Los pañuelos, turbantes, gorros suaves de algodón, gorros de punto y sombreros son igual de válidos, en lugar de una peluca o los días en que la peluca se hace demasiado pesada. Hay sombreros y pañuelos con flequillo (fleco) o con pelo cosido, y toppers (postizos parciales) para cuando el pelo clarea en la parte de arriba. Algunas personas prefieren ir sin cubrirse. Las cejas y las pestañas también pueden caerse, así que Macmillan aconseja comprar con antelación productos para cejas y pestañas y aprender a usarlos mientras te encuentras bien.</p>

<h2>Después del tratamiento</h2>
<p>El pelo suele volver a crecer. El National Cancer Institute dice que a menudo vuelve entre 2 y 3 meses después de terminar el tratamiento; Cancer Research UK habla de 3 a 6 meses. El primer pelo que sale suele ser distinto: más fino, más rizado o más liso, o de otro color, y estos cambios casi siempre son temporales. En un pequeño número de personas la caída puede ser permanente, algo que Cancer Research UK relaciona sobre todo con el fármaco docetaxel. Pregunta a tu equipo qué puedes esperar de tu tratamiento.</p>

<h2>Ayuda con el gasto</h2>
<p>Según dónde vivas, un servicio de salud, un seguro o una organización benéfica puede pagar parte o toda la peluca, muchas veces solo con una prescripción médica o si lo solicitas en el momento de la compra. Las reglas cambian mucho de un país a otro, así que las comprobamos una por una en fuentes oficiales. En España, la AECC afirma que la sanidad pública no financia las pelucas; hay una ayuda de MUFACE para sus mutualistas, préstamos y ayudas de la AECC y fundaciones. En México no encontramos ninguna prestación oficial del IMSS ni del ISSSTE, pero sí programas de donación como el de Banco de Tapitas. Los detalles están en las guías de <a href="__ES__">España</a> y <a href="__MX__">México</a>.</p>

<h2>Apoyo</h2>
<p>Look Good Feel Better organiza talleres gratuitos, en línea y presenciales, para personas en tratamiento contra el cáncer sobre los efectos secundarios en la imagen. En el Reino Unido, Macmillan tiene una línea de apoyo y una comunidad en línea. El servicio de apoyo oncológico o de pelucas de tu hospital también puede ayudarte con el ajuste.</p>
""".replace("__ES__", ES_PATH).replace("__MX__", MX_PATH)

CHEMO_FAQ = [
    ("¿Toda la quimioterapia hace que se caiga el pelo?",
     "No. Solo algunos fármacos de quimioterapia provocan caída del cabello; otros causan un ligero adelgazamiento o ninguno (Cancer Research UK, American Cancer Society). Pregunta a tu equipo de oncología qué suele ocurrir con tu tratamiento."),
    ("¿Cuándo comprar la peluca para la quimioterapia?",
     "Si puedes, antes de que se caiga el pelo: es más fácil igualar tu color y tu corte, y tienes tiempo para acostumbrarte. La caída suele empezar unas 2 o 3 semanas después del inicio del tratamiento. No hay prisa; también puedes elegirla después."),
    ("¿Qué talla de peluca necesito si se me está cayendo el pelo?",
     "Cuando el pelo se ha caído, la cabeza puede quedar hasta una talla más pequeña (American Cancer Society), así que elige un gorro regulable y mide con el pelo mojado o alisado. Si estás entre dos tallas, guíate por tu medida más grande."),
    ("¿Puedo usar cinta o pegamento para pelucas durante la quimioterapia?",
     "Consulta antes a tu médico o a tu enfermera, porque la piel puede estar sensible (Macmillan). Una banda antideslizante acolchada sujeta la peluca sin adhesivo."),
    ("¿Cuánto dura una peluca?",
     "Las fuentes no coinciden: de unos 3 a 9 meses las sintéticas y de unos 9 meses a 3 o 4 años las de pelo natural, según el uso y el cuidado. El pelo natural suele durar más."),
    ("¿El pelo vuelve a crecer igual después de la quimioterapia?",
     "Al principio, muchas veces no. Puede salir más fino, más rizado o más liso, o de otro color, y estos cambios casi siempre son temporales. En un pequeño número de personas la caída puede ser permanente."),
]

ALOPECIA_BODY = """
<h2>Los tipos, en pocas palabras</h2>
<p>La alopecia areata es una enfermedad autoinmune: el sistema inmunitario ataca los folículos pilosos y suele causar placas redondas sin pelo en el cuero cabelludo. También puede afectar a la barba, las cejas, las pestañas y el vello corporal. No deja cicatriz, así que los folículos todavía pueden volver a producir pelo. La <b>alopecia total</b> es la pérdida de todo el pelo del cuero cabelludo; la <b>alopecia universal</b> es la pérdida del pelo de la cabeza, la cara y el cuerpo, y es poco frecuente (American Academy of Dermatology).</p>
<p>Nadie puede predecir cómo evolucionará. La National Alopecia Areata Foundation (NAAF) dice que no hay forma de predecir la caída y el crecimiento del pelo, y la British Association of Dermatologists señala que la mayoría de las personas tiene nuevos episodios. Sus cifras: cuando la pérdida es limitada, unas 4 de cada 5 personas recuperan todo el pelo en un año sin tratamiento; cuando al principio se pierde más de la mitad del pelo, o todo en cualquier momento, la probabilidad de recuperarse por completo es de alrededor de 1 de cada 10. El pelo que vuelve a crecer a menudo sale blanco al principio.</p>
<p>Una peluca no trata la alopecia y nada de lo que aquí se dice es un consejo de tratamiento. Lo que sí dicen los dermatólogos es que algunas personas prefieren llevar peluca mientras esperan a recuperarse, y que para algunos pacientes la peluca es una parte vital de sentirse ellos mismos.</p>

<h2>Peluca completa, topper o camuflaje</h2>
<ul>
<li><b>Placas o pérdida leve:</b> las fibras capilares (necesitan algo de pelo al que adherirse), los polvos para el cuero cabelludo y los sprays para retocar raíces pueden disimular las placas. No tratan la caída del pelo (NAAF).</li>
<li><b>Pérdida en la coronilla o parcial:</b> un topper, un postizo parcial que se sujeta a tu propio pelo con peinetas, se mezcla con el pelo que conservas.</li>
<li><b>Pérdida extensa o total:</b> una peluca completa.</li>
<li><b>Las extensiones</b> pueden ocultar placas en el pelo largo, pero la British Association of Dermatologists advierte contra la tensión excesiva, que puede provocar alopecia por tracción.</li>
</ul>

<h2>Cómo mantener la peluca en un cuero cabelludo sin pelo</h2>
<p>Sin pelo al que sujetarse, la peluca tiene que mantenerse de otra manera. Por orden de lo que conviene probar primero:</p>
<ol>
<li><b>El ajuste.</b> Mide con cuidado (más abajo). Una peluca que resbala suele ser antes un problema de talla que de sujeción.</li>
<li><b>Una banda antideslizante.</b> La NAAF explica las ventajas e inconvenientes: las de silicona sujetan bien sobre la piel desnuda, pero a algunas personas les resultan pegajosas o calurosas; las de terciopelo son más suaves con un cuero cabelludo sensible; las de malla son más frescas, pero pueden no sujetar bien sin pelo; una banda de terciopelo y silicona combina comodidad y sujeción.</li>
<li><b>Un gorro que sujete.</b> Los gorros de tipo médico llevan forros suaves o un agarre de silicona; los gorros tejidos a mano son los más cómodos con una pérdida total o un cuero cabelludo sensible, y los más caros.</li>
<li><b>Cinta o pegamento</b>, si aún necesitas más sujeción (ver el apartado siguiente).</li>
</ol>
<p>Si todavía tienes algo de pelo, unos pequeños clips cosidos a la peluca pueden sujetarla. Alopecia UK dice que una peluca bien ajustada debería sentirse firme para hacer deporte y en días de viento.</p>

<h2>Cinta y pegamento, con seguridad</h2>
<ul>
<li>“Prueba siempre los productos nuevos en un trozo de piel”, aconseja la NAAF: aplica una pequeña cantidad primero y vigila si aparece irritación por adhesivos, clips o níquel.</li>
<li>Antes de aplicarlo, limpia y seca el cuero cabelludo. Pon una capa fina de pegamento en la línea del pelo, deja que se vuelva pegajoso y presiona el encaje desde el centro hacia fuera (NAAF).</li>
<li>Para quitarla, usa un disolvente de pegamento para pelucas (o alcohol al 91 %, que según la NAAF puede irritar un cuero cabelludo sensible), espera uno o dos minutos y limpia con suavidad. Quita la cinta después de cada uso.</li>
<li>Para nadar, el pegamento resistente al agua o la cinta de doble cara sujetan mejor.</li>
</ul>

<h2>Qué son las pelucas de vacío y por qué no están en AliExpress</h2>
<p>Una peluca de vacío (de succión) se fabrica a medida a partir de un molde o un escáner de tu cabeza y se sujeta por succión, sin cinta ni pegamento. La NAAF dice que suelen costar miles de dólares, y Alopecia UK habla de unas 3000 libras esterlinas. Necesitan un cuero cabelludo sin nada de pelo y un mantenimiento periódico, y no se debe dormir con ellas. Son prótesis hechas a medida por fabricantes especializados. Una peluca de marketplace con una tira de silicona o un gorro forrado de silicona no es una peluca de vacío, diga lo que diga el anuncio.</p>

<h2>Calor y sudor</h2>
<p>Las sugerencias de la NAAF para el calor y el ejercicio: una peluca más corta y de menor densidad; un gorro básico de tiras (wefted) o una raya de monofilamento, que dejan pasar más aire; y una banda de malla. Las pelucas de halo o “hat fall”, con pelo solo alrededor de los lados y que se llevan debajo de un sombrero, son la opción más fresca. Los bordes finos que imitan la piel y los gorros de silicona tienen un aspecto natural, pero pueden dar calor, porque el material no transpira.</p>

<h2>Cómo medir</h2>
<p>Según la guía de la NAAF, lo más importante es el contorno. Empieza en la línea del pelo, unos cuatro dedos por encima de las cejas, pasa justo por encima de las orejas hasta la nuca y vuelve, ajustado pero dejando el espacio de un dedo. Mide también de la frente a la nuca, de oreja a oreja por encima de la cabeza y de sien a sien por detrás. Si estás entre dos tallas, elige la mayor: es más fácil ajustar una peluca a una talla menor que a una mayor. Alopecia UK añade que una peluca que “parece una peluca” muchas veces simplemente es demasiado grande, y que las tiras regulables tienen un límite. Las tallas pequeñas y grandes son más difíciles de encontrar.</p>

<h2>Sintética, sintética resistente al calor o de pelo natural</h2>
<ul>
<li><b>Sintética tradicional</b> (NAAF): viene ya peinada, es más barata, aguanta la humedad, normalmente no admite calor, dura unos 4 a 6 meses de uso diario y puede verse brillante.</li>
<li><b>Sintética resistente al calor:</b> admite un peinado con calor limitado, pero se encrespa por el roce con cuellos, pañuelos y reposacabezas del coche.</li>
<li><b>Pelo natural:</b> el aspecto más natural; se puede cortar, teñir y peinar; es la que más cuidados necesita, la que más reacciona a la humedad, tarda en secarse y puede durar años si se cuida.</li>
</ul>
<p>¿Cuál es más fresca o más ligera? Las organizaciones se contradicen, así que no vamos a fingir que lo sabemos. En la práctica, la comodidad depende más del gorro y de la densidad que de la fibra.</p>

<h2>Cuidado de la peluca</h2>
<p>La NAAF aconseja lavarla cada 10 a 14 usos. Sintética: agua fría y productos para pelucas sintéticas, secado al aire, y calor solo si está indicada como resistente al calor. Pelo natural: champú sin sulfatos, un protector térmico antes de peinarla, guárdala en un soporte y no duermas ni te duches con ella.</p>

<h2>Cuidado del cuero cabelludo</h2>
<ul>
<li>Lávalo varias veces por semana con un limpiador suave sin sulfatos; usa una crema hidratante sin perfume si la piel está seca o te pica (NAAF).</li>
<li>Una malla suave debajo de la peluca reduce el roce.</li>
<li>Al aire libre, la American Academy of Dermatology aconseja un protector solar de amplio espectro, resistente al agua y con FPS 30 o más sobre la piel descubierta, que se vuelva a aplicar cada 2 horas y después de sudar o nadar, o bien un sombrero o una peluca.</li>
<li>Normalmente el pelo te avisa antes de que te golpees la cabeza: sin él, ten cuidado con puertas bajas, armarios y ramas (British Association of Dermatologists).</li>
</ul>

<h2>Cejas y pestañas</h2>
<ul>
<li><b>Cejas:</b> lápices, polvos y plantillas (prueba antes el tono en una zona pequeña), cejas temporales tipo calcomanía, o pelucas de cejas, pequeños postizos que se pegan sobre el arco de la ceja.</li>
<li><b>Cejas semipermanentes:</b> la NAAF dice que el microblading dura unos 18 a 24 meses, puede dejar cicatriz y no es ideal para todos los tipos de piel; elige a una profesional con mucha experiencia.</li>
<li><b>Pestañas:</b> pestañas postizas en tira o en grupos (las más ligeras son más cómodas), o pestañas magnéticas con delineador magnético, que no necesitan pegamento. Si usas pegamento de pestañas, la NAAF aconseja uno sin látex pensado para ojos sensibles, y un desmaquillante en lugar de tirar.</li>
<li>Sin cejas ni pestañas los ojos están menos protegidos: ayudan las gafas (lentes), un sombrero o una cinta para el sudor (American Academy of Dermatology).</li>
</ul>

<h2>Comprar en internet sin arrepentirte</h2>
<p>Para la primera peluca, Alopecia UK recomienda un centro especializado en pelucas para que te asesoren sobre la talla y el ajuste, y la NAAF sugiere una tienda médica o independiente donde puedas probártelas. Aun así, mucha gente compra en internet, sobre todo una segunda peluca o la de diario. La lista de la NAAF para comprar en línea:</p>
<ul>
<li>Un vendedor con una política de devoluciones clara y atención al cliente. Pregunta antes por los gastos de reposición; las pelucas personalizadas a menudo no se pueden devolver.</li>
<li>Opiniones de fuera de la propia página del vendedor, y fotos y vídeos reales de clientes. Las pelucas rara vez se parecen a sus fotos de catálogo.</li>
<li>Desconfía del “pelo natural” a un precio sospechosamente bajo. Alopecia UK advierte que puede ser totalmente sintético o llevar poco pelo humano.</li>
</ul>

<h2>Ayuda con el gasto</h2>
<p>Algunos seguros y servicios de salud pagan parte de una peluca por alopecia, pero la NAAF dice que no hay ninguna garantía, y en Inglaterra una peluca del NHS suele requerir la prescripción de un especialista y una aportación económica. La NAAF recopila organizaciones benéficas que dan pelucas gratis a niños y jóvenes. Las reglas cambian según el país, así que las comprobamos una por una. En España y en México, casi todas las ayudas que encontramos están pensadas para la caída del pelo por el tratamiento del cáncer, no para la alopecia; los detalles están en las guías de <a href="__ES__">España</a> y <a href="__MX__">México</a>.</p>

<h2>Apoyo</h2>
<p>No tienes que resolver esto sola ni solo. La NAAF tiene grupos de apoyo en todo Estados Unidos; Alopecia UK organiza grupos locales y en línea; y la British Association of Dermatologists señala que tu médico puede orientarte hacia un psicólogo o un grupo de apoyo entre iguales.</p>
""".replace("__ES__", ES_PATH).replace("__MX__", MX_PATH)

ALOPECIA_FAQ = [
    ("¿Qué peluca es mejor para la alopecia total o universal?",
     "Una que ajuste bien y se sujete sin pelo al que engancharse: un gorro regulable, una malla suave y una banda antideslizante, con cinta o pegamento solo si hace falta. Los gorros tejidos a mano son los más cómodos sobre un cuero cabelludo sin pelo, pero los más caros (NAAF)."),
    ("¿Cómo evito que se me resbale la peluca si no tengo pelo?",
     "Revisa primero el ajuste, después añade una banda antideslizante (la de silicona sujeta mejor, la de terciopelo es más suave), elige un gorro que sujete y usa cinta o pegamento solo después de probarlo en un trozo de piel (NAAF)."),
    ("¿Puedo comprar una peluca de vacío en AliExpress?",
     "No. Las pelucas de vacío son prótesis hechas a medida a partir de un molde por fabricantes especializados y cuestan miles (NAAF; Alopecia UK habla de unas 3000 libras esterlinas). Un anuncio con una tira de silicona no es una peluca de vacío."),
    ("¿Vuelve a crecer el pelo con la alopecia areata?",
     "No se puede predecir. La British Association of Dermatologists dice que unas 4 de cada 5 personas con una pérdida limitada recuperan todo el pelo en un año, pero con una pérdida extensa o total la probabilidad de recuperarse por completo es de alrededor de 1 de cada 10. Consulta a un dermatólogo sobre tu caso."),
    ("¿Una peluca o un topper tratan la alopecia?",
     "No. Una peluca, un topper, las fibras o los polvos cubren la caída del pelo; no la tratan."),
    ("¿Una peluca barata de pelo natural es de verdad pelo natural?",
     "No siempre. Alopecia UK y la NAAF advierten que las pelucas de “pelo natural” muy baratas pueden ser sintéticas o llevar poco pelo humano. Revisa fotos de compradores reales, opiniones y la política de devoluciones."),
]

# ---------------------------------------------------------------- España (es-ES)

SPAIN_BODY = """
<h2>Respuesta corta</h2>
<div class="callout"><p>La sanidad pública española no incluye las pelucas en su prestación ortoprotésica, y la AECC afirma que “la Sanidad Pública no financia su gasto”. Si eres mutualista de MUFACE, en 2026 hay una ayuda de hasta 200 euros, una sola vez en la convocatoria y para un solo artículo, con una enfermedad oncológica acreditada, un informe médico previo a la factura y una factura completa, solicitándola antes del 31 de diciembre de 2026. Para el resto, la ayuda viene sobre todo de la AECC (préstamo de pelucas y ayudas económicas para los casos de mayor necesidad) y de fundaciones.</p></div>

<h2>Quién paga y cuánto</h2>
<div class="table-wrap"><table>
<thead><tr><th>Ayuda</th><th>Importe</th><th>Condiciones</th></tr></thead>
<tbody>
<tr><td>Sistema Nacional de Salud (prestación ortoprotésica común)</td><td>No incluida</td><td>La página del Ministerio de Sanidad sobre la prestación ortoprotésica no menciona pelucas ni prótesis capilares, y excluye los productos “con finalidad estética” no relacionados con un accidente, una enfermedad o una malformación congénita. La AECC (página revisada en septiembre de 2023) dice que la sanidad pública no financia las pelucas.</td></tr>
<tr><td>MUFACE, ayuda 2026 (solo para mutualistas)</td><td>Hasta 200,00 euros, una vez por convocatoria y para un solo artículo</td><td>Cubre “prótesis capilar, gorro, pañuelo, turbante oncológico o gorro hipotérmico para quimioterapia”. Enfermedad oncológica “debidamente acreditada, sin límite de edad”, informe médico (modelo DPS 34702) y facturas con los requisitos de la convocatoria. Efectos desde el 1 de enero de 2026; plazo hasta el 31 de diciembre de 2026 (Resolución de 21 de abril de 2026, BOE de 28 de abril de 2026).</td></tr>
<tr><td>AECC: préstamo de pelucas y ayudas económicas</td><td>Importe no publicado</td><td>La AECC ofrece un servicio de préstamo de pelucas y ayudas económicas para pelucas en “los casos de mayor necesidad económica”. Hay que acudir a la sede de la AECC más cercana para que valoren tu caso. La disponibilidad varía según la sede.</td></tr>
<tr><td>Mechones Solidarios</td><td>Peluca gratuita; descuento del 20 al 40 % por encima del umbral de ingresos</td><td>Para mujeres y niñas en quimioterapia o a punto de empezarla que no tengan recursos, “siempre que tengamos fondos”. La solicitud se hace por correo electrónico.</td></tr>
<tr><td>Fundación Ángela Navarro</td><td>Peluca gratuita (banco de pelucas); fondo de ayudas sin importe publicado</td><td>Banco de pelucas “totalmente gratuito” para personas con cáncer sin recursos, y un fondo de ayudas para niños, adolescentes y adultos jóvenes con cáncer para pelucas y productos de cuidado de la piel. La fundación está vinculada a la empresa de pelucas Ángela Navarro S.A.</td></tr>
<tr><td>Ayuntamiento de Onda (Castellón), ejemplo de ayuda municipal</td><td>Importe no publicado</td><td>Bases aprobadas el 4 de diciembre de 2023 para subvencionar una “peluca o prótesis capilar” a personas en tratamiento oncológico, redactadas con la ACCC y la AECC. El diagnóstico oncológico es el requisito principal. Son ayudas finalistas y no se pueden combinar con otras ayudas públicas para lo mismo.</td></tr>
</tbody>
</table></div>
<p>Como antecedente: en una resolución de 2010, el Defensor del Menor de Andalucía recogió la respuesta del Ministerio de Sanidad de que la cartera común “no contempla las prótesis capilares en ningún supuesto”, y recomendó que el Consejo Interterritorial estudiara incluirlas. No hemos encontrado ningún cambio posterior.</p>

<h2>Cómo solicitarla, paso a paso</h2>
<p><b>Ayuda de MUFACE (solo mutualistas):</b></p>
<ol>
<li>Pide a tu médico el informe en el modelo DPS 34702 que acredite la enfermedad oncológica. La prescripción médica tiene que tener una fecha anterior a la de la factura.</li>
<li>Al comprar, consigue una factura con número, fecha de emisión, nombre y NIF de quien la emite, domicilios del emisor y del destinatario, y los artículos con sus precios, además del justificante de pago. Si la factura es de 1000 euros o más, el pago tiene que justificarse por un medio distinto del efectivo.</li>
<li>Presenta la solicitud a MUFACE con esos documentos antes del 31 de diciembre de 2026. Solo se paga una vez por convocatoria y por un único artículo.</li>
</ol>
<p><b>Préstamo o ayuda de la AECC:</b></p>
<ol>
<li>Acude a la sede de la AECC más cercana y explica tu situación.</li>
<li>Allí valoran si puedes recibir una peluca en préstamo o una ayuda económica, que se reserva para los casos de mayor necesidad.</li>
</ol>
<p><b>Mechones Solidarios:</b> escribe a trabajosocial@mechonessolidarios.com.</p>

<h2>Comprar en internet o en el extranjero</h2>
<p>La sanidad pública no paga la peluca, compres donde compres. La resolución de MUFACE no dice nada sobre dónde se compra, ni sobre facturas extranjeras o compras en línea: lo que exige es una factura con el NIF del emisor, los domicilios y los artículos con sus precios, y un informe médico con fecha anterior. Ninguna fuente aclara si el comprobante de un marketplace extranjero como AliExpress cumple esos requisitos, así que, si quieres pedir la ayuda de MUFACE, comprueba antes de pagar si el vendedor puede darte una factura así y pregunta a MUFACE si la aceptaría. Una peluca comprada en internet puede seguir teniendo sentido como peluca de repuesto o como una que pagas tú.</p>

<h2>Organizaciones y otras ayudas</h2>
<ul>
<li><b>AECC</b>: préstamo de pelucas y ayudas económicas para los casos de mayor necesidad, a través de sus sedes. Algunas sedes, como la de Guadalajara, prestan pelucas donadas por particulares.</li>
<li><b>Mechones Solidarios</b>: pelucas gratuitas para mujeres y niñas en quimioterapia sin recursos, mientras tengan fondos, y descuentos del 20 al 40 % para quien supere el umbral de ingresos. No menciona la alopecia por otras causas.</li>
<li><b>Fundación Ángela Navarro</b>: banco de pelucas gratuito para personas con cáncer sin recursos y fondo de ayudas para niños, adolescentes y adultos jóvenes. Ten en cuenta que está vinculada a la empresa que vende pelucas Ángela Navarro S.A.</li>
<li><b>Tu ayuntamiento</b>: Onda (Castellón) aprobó en 2023 ayudas municipales para pelucas en tratamiento oncológico. Pregunta en tu ayuntamiento si tiene alguna ayuda parecida.</li>
</ul>

<h2>Lo que no hemos podido confirmar</h2>
<ul>
<li><b>Comunitat Valenciana, menores de 18 años:</b> según la resolución de 2010 del Defensor del Menor de Andalucía, la normativa ortoprotésica valenciana de 30 de abril de 2010 incluía “las prótesis capilares para pacientes menores de 18 años” con alopecia por tratamiento oncológico, prescritas por los servicios de oncología hospitalarios. No hemos podido confirmar si sigue en vigor ni su importe. Si tu hijo o tu hija se trata en la Comunitat Valenciana, pregunta al servicio de oncología del hospital. En ese sistema, el reembolso no supera el precio del catálogo vigente y lo que no está en el catálogo en la fecha de la prescripción no se paga (lo vimos solo en un extracto).</li>
<li><b>Otras comunidades autónomas:</b> no encontramos ninguna página oficial con una ayuda o una entrada de catálogo para pelucas oncológicas de adultos en Madrid, Cataluña, Galicia, Canarias, Murcia u otras, pero no revisamos todos los catálogos uno por uno. Que no lo encontráramos no prueba que no exista: pregunta en el servicio de salud de tu comunidad.</li>
<li><b>Andalucía:</b> en 2010 el SAS no tenía ayudas para pelucas ni preveía tenerlas. No hemos confirmado la situación actual.</li>
<li><b>IRPF:</b> no encontramos ningún texto oficial de la Agencia Tributaria que diga que la peluca desgrava en el tramo estatal, ni buscamos consultas vinculantes sobre pelucas. Canarias tiene una deducción autonómica por gastos de enfermedad (12 % de los “aparatos y complementos” que solo puedan destinarse a suplir deficiencias físicas, con factura y NIF del proveedor; límites de 500 euros en individual y 700 euros en conjunta por debajo de los umbrales de renta, y 150 euros por encima, según el manual del IRPF 2025), pero no nombra las pelucas. Pregunta a la Agencia Tributaria si tu peluca entraría.</li>
<li><b>Alopecia que no se debe al cáncer:</b> MUFACE, la AECC, Mechones Solidarios y la norma valenciana están pensadas para la caída del pelo por el tratamiento del cáncer. No encontramos ayudas para otras alopecias; pregunta igualmente a tu centro de salud o a tu ayuntamiento.</li>
</ul>
"""

SPAIN_FAQ = [
    ("¿La Seguridad Social paga la peluca oncológica?",
     "No. La prestación ortoprotésica del Sistema Nacional de Salud no incluye pelucas ni prótesis capilares, y la AECC afirma que la sanidad pública no financia su gasto. Solo encontramos una posible excepción sin confirmar para menores de 18 años en la Comunitat Valenciana."),
    ("¿Cuánto paga MUFACE por una peluca en 2026?",
     "Hasta 200 euros, una vez en la convocatoria y por un solo artículo (peluca, gorro, pañuelo, turbante oncológico o gorro hipotérmico). Necesitas una enfermedad oncológica acreditada, sin límite de edad, un informe médico en el modelo DPS 34702 con fecha anterior a la factura y una factura completa. El plazo termina el 31 de diciembre de 2026."),
    ("¿Dónde conseguir una peluca gratis por cáncer en España?",
     "La AECC presta pelucas y da ayudas económicas en los casos de mayor necesidad (pregunta en tu sede más cercana). Mechones Solidarios da pelucas gratuitas a mujeres y niñas en quimioterapia sin recursos mientras tenga fondos, y la Fundación Ángela Navarro, vinculada a una empresa de pelucas, tiene un banco de pelucas gratuito para personas con cáncer sin recursos."),
    ("¿Se puede desgravar la peluca en la declaración de la renta?",
     "No encontramos ningún texto oficial de la Agencia Tributaria que lo permita en el IRPF estatal. Canarias tiene una deducción por gastos de enfermedad para aparatos que suplan deficiencias físicas, pero no nombra las pelucas. Consúltalo con la Agencia Tributaria."),
    ("¿Sirve una peluca comprada en AliExpress para la ayuda de MUFACE?",
     "La resolución no habla de compras en línea ni en el extranjero, pero exige una factura con el NIF del emisor, los domicilios y los artículos con sus precios, y un informe médico con fecha anterior. Comprueba antes de pagar si el vendedor puede darte esa factura y pregunta a MUFACE."),
    ("¿Hay ayudas para pelucas por alopecia areata en España?",
     "Las ayudas que encontramos (MUFACE, AECC, Mechones Solidarios, la norma valenciana) están pensadas para la caída del pelo por el tratamiento del cáncer. No encontramos ninguna para otras alopecias, lo que no prueba que no exista: pregunta en tu centro de salud o tu ayuntamiento."),
]

# ---------------------------------------------------------------- México (es-MX)

MEXICO_BODY = """
<h2>Respuesta corta</h2>
<div class="callout"><p>No encontramos ninguna fuente oficial que muestre que el IMSS o el ISSSTE paguen pelucas. La ayuda real viene de programas de donación, como el Movimiento Rapunzel de Banco de Tapitas, que dona pelucas oncológicas sin costo y permite hacer el trámite en línea. El SAT no nombra las pelucas entre los gastos médicos deducibles; cualquier deducción exigiría, como mínimo, un CFDI con uso D01 y el pago desde una cuenta a tu nombre.</p></div>

<h2>Quién paga y cuánto</h2>
<div class="table-wrap"><table>
<thead><tr><th>Programa</th><th>Monto</th><th>Condiciones</th></tr></thead>
<tbody>
<tr><td>IMSS</td><td>No encontramos ninguna prestación oficial</td><td>Ninguna página oficial del IMSS ni de gob.mx incluye las pelucas como prestación. Solo encontramos una campaña de 2018, #DonaTuMelenaChallenge del IMSS y la Fundación IMSS A.C. (del 8 de octubre al 14 de noviembre de 2018): el cabello donado se enviaba a un fabricante y las pelucas se regalarían a pacientes con cáncer del IMSS. No encontramos un programa nacional permanente.</td></tr>
<tr><td>ISSSTE</td><td>No encontramos ninguna prestación oficial</td><td>No encontramos ninguna página oficial del ISSSTE sobre pelucas.</td></tr>
<tr><td>Banco de Tapitas A.C. (CDMX), Movimiento Rapunzel</td><td>Peluca oncológica sin costo</td><td>“Programa mediante el cual se otorgan pelucas oncológicas a mujeres y hombres de cualquier edad”. Según la asociación, el trámite se puede hacer en línea y es gratuito. Su meta para 2026 es donar más de 250 pelucas oncológicas.</td></tr>
<tr><td>SAT, deducciones personales por gastos médicos</td><td>Sin monto específico para pelucas. Límite global: el menor entre cinco veces el valor anual de la UMA o el 15 % de tus ingresos anuales (página del SAT, ejercicio 2025)</td><td>Las pelucas no aparecen nombradas. Sí aparecen “Análisis clínicos, estudios de laboratorio o prótesis” y la “Compra o alquiler de aparatos para el restablecimiento o rehabilitación” (LISR art. 151 fr. I y RLISR art. 264). Hace falta un CFDI con uso D01 (D02 en caso de discapacidad) y pagar con transferencia, tarjeta de crédito, débito o de servicios, o cheque nominativo de una cuenta a tu nombre.</td></tr>
</tbody>
</table></div>

<h2>Cómo solicitarla, paso a paso</h2>
<p><b>Peluca donada (Banco de Tapitas, Movimiento Rapunzel):</b></p>
<ol>
<li>Entra a la sección de programas de la página de Banco de Tapitas y revisa el Movimiento Rapunzel.</li>
<li>Haz la solicitud en línea; según la asociación, el trámite es gratuito. El correo de contacto que publica es asistencia@bancodetapitas.org.</li>
<li>Pregunta qué documentos te piden, porque la asociación no publica la lista en su página.</li>
</ol>
<p><b>Si quieres intentar la deducción en tu declaración anual:</b></p>
<ol>
<li>Antes de pagar, pide al vendedor un CFDI con uso D01.</li>
<li>Paga con transferencia, tarjeta de crédito, débito o de servicios, o con cheque nominativo, desde una cuenta a tu nombre, y comprueba que el CFDI muestre la forma de pago.</li>
<li>Ten en cuenta que el SAT no nombra las pelucas: consulta al SAT o a un contador si la tuya podría contar como “prótesis”.</li>
</ol>

<h2>Comprar en internet o en el extranjero</h2>
<p>Como el IMSS y el ISSSTE no pagan pelucas, no hay un reembolso que perder por comprar en línea. Para la deducción del SAT, en cambio, hace falta un CFDI con uso D01 y, según el texto del artículo 151 de la LISR que leímos en un sitio jurídico no oficial, que el pago se haga a personas residentes en México. La página del SAT no dice nada sobre compras en tiendas extranjeras, así que no cuentes con deducir una peluca comprada en un marketplace extranjero como AliExpress. Una peluca comprada en línea puede seguir teniendo sentido como peluca de repuesto o como una que pagas tú.</p>

<h2>Organizaciones y otras ayudas</h2>
<ul>
<li><b>Banco de Tapitas A.C., Movimiento Rapunzel</b> (Ciudad de México): pelucas oncológicas sin costo para mujeres y hombres de cualquier edad, con trámite en línea.</li>
<li><b>IMSS y Fundación IMSS A.C.</b>: organizaron en 2018 la campaña #DonaTuMelenaChallenge para regalar pelucas a pacientes con cáncer del IMSS. Pregunta en tu hospital si hay alguna campaña de donación activa; no es una prestación que puedas reclamar.</li>
</ul>

<h2>Lo que no hemos podido confirmar</h2>
<ul>
<li><b>Residencia del vendedor para la deducción:</b> la condición de pagar a “instituciones o personas residentes en el país” la leímos en una copia no oficial de la LISR, porque el texto oficial de la Cámara de Diputados no estaba disponible. Confírmalo con el SAT o con un contador.</li>
<li><b>Si una peluca cuenta como “prótesis” para el SAT:</b> no encontramos ningún criterio del SAT que lo diga, ni revisamos los reglamentos del IMSS y el ISSSTE en busca de una redacción sobre prótesis que pudiera aplicarse. Pregunta al SAT y a tu institución de salud.</li>
<li><b>Documentos de Banco de Tapitas:</b> una nota de prensa de 2025 menciona una carta de solicitud, una identificación y una foto reciente, pero la asociación no lo publica en su página. Pregúntales directamente.</li>
<li><b>Estado de México:</b> el voluntariado del ISEM tiene un taller de “Pelucas Artesanales Oncológicas” que, según un extracto de su página, pide resumen clínico o carnet, una solicitud por escrito y copia de la INE; no pudimos abrir la página completa. Además, la prensa informó que el DIFEM entregó 85 pelucas oncológicas gratuitas el 17 de noviembre de 2026 en el Trenzatón 2026 y abrió un registro, pero no encontramos una página oficial del DIFEM sobre ello. Si vives en el Estado de México, pregunta en esas instituciones.</li>
<li><b>Fundación Cim*ab:</b> no encontramos ningún programa de pelucas; su dominio muestra actualmente un sitio sin relación con la fundación.</li>
<li><b>Alopecia que no se debe al cáncer:</b> los programas que encontramos están pensados para pacientes con cáncer. No encontramos ayudas para otras alopecias.</li>
</ul>
"""

MEXICO_FAQ = [
    ("¿El IMSS da pelucas a pacientes con cáncer?",
     "No encontramos ninguna página oficial del IMSS que incluya las pelucas como prestación. Hubo una campaña de donación en 2018, #DonaTuMelenaChallenge, con la Fundación IMSS, para regalar pelucas a pacientes con cáncer del IMSS, pero no encontramos un programa permanente."),
    ("¿El ISSSTE cubre pelucas oncológicas?",
     "No encontramos ninguna página oficial del ISSSTE sobre pelucas. Pregunta en tu clínica si hay alguna campaña de donación activa."),
    ("¿Dónde conseguir una peluca oncológica gratis en México?",
     "Banco de Tapitas A.C., en la Ciudad de México, dona pelucas oncológicas a mujeres y hombres de cualquier edad con su Movimiento Rapunzel; según la asociación, el trámite es en línea y gratuito, y su meta para 2026 es donar más de 250 pelucas."),
    ("¿Puedo deducir una peluca en mi declaración anual del SAT?",
     "El SAT no nombra las pelucas. Entre los gastos médicos deducibles aparecen las prótesis y los aparatos para rehabilitación, con CFDI de uso D01 y pago desde una cuenta a tu nombre. No encontramos ningún criterio del SAT que diga si una peluca cuenta como prótesis; consúltalo con el SAT o con un contador."),
    ("¿Puedo deducir una peluca comprada en AliExpress?",
     "No cuentes con ello. La deducción exige un CFDI con uso D01 y, según el texto de la LISR que leímos en una copia no oficial, que el pago sea a personas residentes en México. El SAT no dice nada sobre compras en tiendas extranjeras."),
]

COVER_SHOP = [("Pelucas pixie cortas", "pixie cut wig human hair"), ("Pelucas bob", "bob wig human hair"),
              ("Pelucas con flequillo", "wig with bangs human hair"), ("Sombreros con pelo", "hat with hair attached"),
              ("Gorros suaves de algodón", "chemo cap cotton"), ("Mallas para peluca", "wig cap liner"),
              ("Bandas antideslizantes", "wig grip band")]

ARTICLES = [
    dict(
        key="chemo",
        slug="peluca-quimioterapia",
        title="Cómo elegir una peluca durante la quimioterapia: cuándo, qué talla, qué color y cómo cuidarla",
        h1="Cómo elegir una peluca durante la quimioterapia",
        desc="Cuándo elegir la peluca, cómo acertar con el color, por qué cambia la talla de la cabeza, qué gorro es más suave y cómo comprar en internet sin arrepentirte. Basado en las recomendaciones de organizaciones contra el cáncer.",
        lede="Perder el pelo por un tratamiento es duro, y elegir una peluca mientras afrontas todo lo demás puede parecer una tarea de más. Esta guía reúne lo que de verdad aconsejan la American Cancer Society, el National Cancer Institute, Cancer Research UK, Macmillan, Breastcancer.org y Look Good Feel Better, para que elijas una sola vez y elijas bien.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy"),
        shop=[("Pelucas pixie cortas", "pixie cut wig human hair"), ("Pelucas bob", "bob wig human hair"), ("Pelucas con flequillo", "wig with bangs human hair"),
              ("Sombreros con pelo", "hat with hair attached"), ("Gorros suaves de algodón", "chemo cap cotton"), ("Mallas para peluca", "wig cap liner"),
              ("Bandas antideslizantes", "wig grip band"), ("Gorros de satén para dormir", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="peluca-alopecia",
        title="Pelucas para la alopecia: ajuste, sujeción, pegamento y cuidado del cuero cabelludo",
        h1="Pelucas para la alopecia: qué sujeta, qué es cómodo y qué evitar",
        desc="Cómo mantener una peluca en un cuero cabelludo sin pelo, bandas antideslizantes frente a cinta o pegamento, toppers para la pérdida parcial, cejas y pestañas, y cómo comprar en internet con seguridad. Basado en la NAAF, Alopecia UK y dermatólogos.",
        lede="Con la alopecia, una peluca no es un capricho de moda ni tampoco un tratamiento: es una forma de sentirte tú mientras vives con una enfermedad impredecible. Esta guía reúne los consejos prácticos de la National Alopecia Areata Foundation, Alopecia UK, la American Academy of Dermatology y la British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl"),
        shop=[("Pelucas sin pegamento", "glueless wig human hair"), ("Toppers de pelo natural", "hair topper human hair"), ("Pelucas bob cortas", "bob wig human hair"),
              ("Bandas antideslizantes", "wig grip band"), ("Mallas para peluca", "wig cap liner"), ("Pestañas magnéticas", "magnetic eyelashes"),
              ("Prótesis capilares para hombre", "toupee hair system")],
    ),
    dict(
        key="coverage",
        region="es-ES",
        slug="ayudas-peluca-oncologica-espana",
        title="¿Cubre la Seguridad Social una peluca? Ayudas para pelucas en España en 2026",
        h1="Peluca por cáncer o alopecia en España: quién paga y cuánto",
        desc="La sanidad pública española no financia las pelucas. Qué paga MUFACE en 2026 (hasta 200 euros), los préstamos y ayudas de la AECC, las fundaciones y qué pasa con el IRPF, comprobado en fuentes oficiales.",
        lede="Si vas a perder el pelo por un tratamiento contra el cáncer, o lo has perdido por alopecia, es normal preguntarse si la Seguridad Social, MUFACE o alguna asociación ayuda a pagar la peluca. Hemos revisado las fuentes oficiales y las de las propias organizaciones, y te contamos lo que dicen y lo que no hemos podido confirmar.",
        body=SPAIN_BODY,
        faq=SPAIN_FAQ,
        sources=src("es_sns", "es_aecc_faq", "es_boe", "es_aecc_prest", "es_mechones", "es_an", "es_onda", "es_aeat_can"),
        shop=COVER_SHOP,
    ),
    dict(
        key="coverage",
        region="es-MX",
        slug="ayudas-peluca-oncologica-mexico",
        title="¿El IMSS da pelucas? Pelucas oncológicas gratis y deducción del SAT en México (2026)",
        h1="Peluca por cáncer o alopecia en México: IMSS, ISSSTE, SAT y asociaciones",
        desc="No encontramos ninguna prestación oficial del IMSS ni del ISSSTE para pelucas. Qué programas de donación existen, como el Movimiento Rapunzel de Banco de Tapitas, y qué dice el SAT sobre deducirla.",
        lede="Si vas a perder el pelo por un tratamiento contra el cáncer, o lo has perdido por alopecia, es normal preguntarse si el IMSS, el ISSSTE o alguna asociación te puede dar una peluca, o si puedes deducirla ante el SAT. Revisamos las fuentes oficiales y las de las propias organizaciones, y te contamos lo que dicen y lo que no pudimos confirmar.",
        body=MEXICO_BODY,
        faq=MEXICO_FAQ,
        sources=src("mx_imss", "mx_bt_prog", "mx_bt_faq", "mx_sat"),
        shop=COVER_SHOP,
    ),
]
