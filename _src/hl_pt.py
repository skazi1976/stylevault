# -*- coding: utf-8 -*-
"""Guias de queda de cabelo em português do Brasil (2026-12-05): quimioterapia, alopecia e o que vale no Brasil (SUS, planos, IRPF, doações)."""
# Facts: ae-hair-search/outreach_kit/research_hairloss_2026-12/guidance_chemo_alopecia.md (chemo, alopecia)
#        and coverage_es_mx_br.md section 3 BRAZIL (coverage). Same rules as hl_en.py: no treatment claims,
#        ranges with their source, both BAD figures together, no phone numbers, marketplace wigs never called
#        medical, vacuum or reimbursable wigs. State laws, PL 5547/2026 and any ANS position are presented as unconfirmed.

S = {  # fontes, todas lidas em 5 de dezembro de 2026
    "acs_wig": ("American Cancer Society: perucas para a queda de cabelo (revisado em 05/09/2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/choosing-and-wearing-wig.html"),
    "acs_hl": ("American Cancer Society: queda de cabelo (revisado em 20/12/2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/coping-with-hair-loss.html"),
    "acs_hat": ("American Cancer Society: como escolher o chapéu certo (revisado em 05/09/2024)", "https://www.cancer.org/cancer/managing-cancer/side-effects/hair-skin-nails/hair-loss/how-to-wear-a-hat.html"),
    "nci": ("National Cancer Institute: queda de cabelo e tratamento do câncer (revisado em 15/01/2020)", "https://www.cancer.gov/about-cancer/treatment/side-effects/hair-loss"),
    "cruk_drug": ("Cancer Research UK: queda e afinamento do cabelo (revisado em 05/08/2026)", "https://www.cancerresearchuk.org/about-cancer/treatment/cancer-drugs/side-effects/hair-loss-and-thinning"),
    "cruk_wig": ("Cancer Research UK: perucas e outras formas de cobrir a cabeça (revisado em 28/04/2026)", "https://www.cancerresearchuk.org/about-cancer/coping/physically/changes-appearance/hair-loss/wigs-other-ways"),
    "mac_wig": ("Macmillan: perucas no tratamento do câncer (em revisão desde 01/12/2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/wigs-for-cancer-treatment"),
    "mac_hl": ("Macmillan: queda de cabelo (em revisão desde 01/12/2026)", "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss"),
    "mac_cool": ("Macmillan: resfriamento do couro cabeludo (em revisão desde 01/12/2026)", "https://macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/hair-loss/scalp-cooling"),
    "bco": ("Breastcancer.org: perucas (atualizado em 25/07/2024)", "https://www.breastcancer.org/treatment-side-effects/hair-loss/wigs"),
    "lgfb": ("Look Good Feel Better: perucas", "https://lookgoodfeelbetter.org/beauty-guides/hair/wigs/"),
    "nhs_hl": ("NHS: queda de cabelo (revisado em 24/01/2024)", "https://www.nhs.uk/conditions/hair-loss/"),
    "aad_aa": ("American Academy of Dermatology: alopecia areata (atualizado em 30/08/2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia"),
    "aad_sc": ("American Academy of Dermatology: alopecia areata, cuidados pessoais (atualizado em 30/08/2023)", "https://www.aad.org/public/diseases/hair-loss/types/alopecia/self-care"),
    "naaf_aa": ("National Alopecia Areata Foundation: alopecia areata", "https://www.naaf.org/alopecia-areata"),
    "naaf_basics": ("NAAF: perucas e toppers, o básico", "https://www.naaf.org/confidence-guide/wigs-and-toppers-understanding-the-basics/"),
    "naaf_buy": ("NAAF: perucas e toppers, como comprar, cuidar e usar", "https://www.naaf.org/confidence-guide/wigs-and-toppers-buying-caring-for-and-wearing-wigs-toppers/"),
    "naaf_scalp": ("NAAF: cuidados com o couro cabeludo e técnicas de camuflagem", "https://www.naaf.org/confidence-guide/scalp-care-and-camouflage-techniques/"),
    "naaf_brow": ("NAAF: sobrancelhas, ferramentas e técnicas", "https://www.naaf.org/confidence-guide/eyebrows-tools-and-techniques/"),
    "naaf_lash": ("NAAF: cílios, ferramentas e técnicas", "https://www.naaf.org/confidence-guide/eyelashes-tools-and-techniques/"),
    "naaf_wr": ("NAAF: recursos sobre perucas", "https://www.naaf.org/wig-resources/"),
    "naaf_sg": ("NAAF: grupos de apoio", "https://www.naaf.org/support-groups/"),
    "bad": ("British Association of Dermatologists: folheto sobre alopecia areata (abril de 2024)", "https://www.skinhealthinfo.org.uk/wp-content/uploads/2018/11/Alopecia-areata-April-2024.pdf"),
    "auk_wig": ("Alopecia UK: perucas (atualizado em 28/01/2026) e o seu guia de perucas", "https://www.alopecia.org.uk/wigs"),
    "auk_sg": ("Alopecia UK: encontre um grupo de apoio", "https://www.alopecia.org.uk/Pages/Category/find-a-support-group"),
    # Brasil (coverage_es_mx_br.md, seção 3; só fontes oficiais ou primárias VERIFIED)
    "br_l15127": ("Planalto: Lei nº 15.127, de 28 de abril de 2025 (DOU de 29/04/2025)", "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15127.htm"),
    "br_sp16122": ("Assembleia Legislativa do Estado de São Paulo: Lei nº 16.122, de 18 de janeiro de 2016", "https://www.al.sp.gov.br/repositorio/legislacao/lei/2016/lei-16122-18.01.2016.html"),
    "br_l9656": ("Planalto: Lei nº 9.656/1998, planos de saúde, texto consolidado (lido em 05/12/2026)", "https://www.planalto.gov.br/ccivil_03/leis/l9656.htm"),
    "br_irpf": ("Receita Federal: Perguntas e Respostas IRPF 2026, versão 1.00 (23/04/2026), perguntas 367, 368 e 374", "https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf"),
    "br_inca": ("INCA: Quimioterapia (publicado em 20/03/2023, atualizado em 23/03/2023)", "https://www.gov.br/inca/pt-br/assuntos/cancer/tratamento/quimioterapia"),
    "br_cabelegria": ("Cabelegria: Quero uma peruca (lido em 05/12/2026)", "https://www.cabelegria.org"),
}


def src(*keys):
    return [S[k] for k in keys]


CHEMO_BODY = """
<h2>O seu tratamento vai fazer o cabelo cair?</h2>
<p>Nem toda quimioterapia faz isso. A Cancer Research UK é direta: só alguns medicamentos de quimioterapia causam queda de cabelo ou um leve afinamento. Alguns provocam queda total, outros só afinamento, e outros nenhuma das duas coisas. Esquemas em dose mais baixa, em comprimidos e semanais têm menos chance de causar queda do que as doses altas, e as terapias-alvo e a hormonioterapia costumam afinar o cabelo em vez de provocar queda total. A sua equipe de oncologia sabe o que o seu tratamento costuma fazer, então pergunte antes de comprar qualquer coisa.</p>
<p>Quando a queda acontece, ela costuma começar cerca de 2 a 3 semanas depois do início do tratamento, e em geral é gradual. Muitas pessoas cortam o cabelo bem curto ou raspam a cabeça antes que ele caia: isso pode deixar a queda menos incômoda, dá uma sensação de controle e facilita o ajuste da peruca.</p>

<h2>Quando escolher a peruca</h2>
<p>A American Cancer Society, a Cancer Research UK, a Macmillan e o Breastcancer.org sugerem escolher a peruca antes de o cabelo cair, se for possível. É mais fácil acertar a cor e o corte enquanto você ainda os tem, e sobra tempo para se acostumar a usá-la. Algumas pessoas usam a peruca por um tempo junto com o próprio cabelo, para que ela já pareça familiar.</p>
<p>Mas não há pressão. Você também pode escolher a peruca depois que o cabelo caiu: leve algumas fotos do seu cabelo de antes do tratamento.</p>

<h2>Como acertar a cor</h2>
<ul>
<li>Guarde uma pequena mecha da parte de cima e da frente da cabeça, onde o cabelo costuma ser mais claro (American Cancer Society).</li>
<li>Tire fotos do seu corte atual de frente, de lado e de trás.</li>
<li>Compare as cores com luz natural, ao ar livre ou perto de uma janela, e não sob a iluminação da loja.</li>
<li>Muitas vezes se sugere um tom igual ao seu ou um pouco mais claro, porque o tratamento pode deixar o rosto mais pálido. A American Cancer Society observa que quem tem cabelo preto pode preferir um castanho-escuro.</li>
</ul>
<p>Na internet, a cor na tela nunca é exata. Antes de comprar, peça ao vendedor uma foto da cor real à luz do dia e confira o que acontece se ela não combinar.</p>

<h2>A sua cabeça pode diminuir: escolha um ajuste regulável</h2>
<p>Depois da queda, a sua cabeça pode ficar “até um tamanho menor”, nas palavras da American Cancer Society, e a Macmillan diz o mesmo: à medida que o cabelo cai, você vai precisar de um tamanho menor. Uma peruca comprada para a cabeça com todo o cabelo pode escorregar mais tarde. Por isso, procure uma touca regulável (tiras ou abas de velcro na nuca) e conte com uma touca interna ou uma faixa antideslizante para compensar a diferença.</p>
<p>Como medir, segundo a American Cancer Society:</p>
<ul>
<li>Antes, molhe o cabelo ou alise-o bem rente à cabeça.</li>
<li>Meça a volta inteira da cabeça (circunferência), da linha do cabelo na testa até a nuca (de frente para trás) e de uma orelha à outra passando por cima da cabeça.</li>
<li>A tabela de tamanhos dela, que varia conforme a marca: Petite (pequeno), cerca de 21 polegadas (53 cm) de circunferência; Average (médio), cerca de 21,5 polegadas (55 cm); Large (grande), cerca de 23 polegadas (58 cm). Muitas perucas se ajustam em até 5 polegadas (13 cm) com abas de velcro.</li>
<li>Se você ficar entre dois tamanhos, escolha o mais próximo da sua maior medida.</li>
</ul>
<p>Na hora de provar: a frente deve ficar cerca de 1 polegada (2,5 cm) além da sua linha natural do cabelo, a peruca não deve cobrir as orelhas, e as abas laterais devem ficar na frente das orelhas, sobre as têmporas. Se ela sobe, está pequena. Use uma peruca nova em casa por algumas horas antes de decidir (Look Good Feel Better).</p>

<h2>Qual touca é mais suave</h2>
<ul>
<li><b>Lace front</b>: uma renda fina na frente, que dá uma linha do cabelo de aparência natural.</li>
<li><b>Topo de monofilamento</b>: uma tela respirável no alto da cabeça em que cada fio é implantado à mão, o que permite repartir o cabelo em mais de um lugar.</li>
<li><b>Touca costurada à mão</b> (hand-tied): descrita pela American Cancer Society como leve e respirável, adequada a um couro cabeludo sensível durante a quimioterapia. Em geral custa mais.</li>
</ul>
<p>O Breastcancer.org sugere procurar uma peruca com lace front e topo de monofilamento. A maioria das perucas vendidas em marketplaces é feita à máquina, com lace front; uma touca toda costurada à mão é menos comum em preços baixos, então leia com atenção a descrição da touca.</p>

<h2>Sintética ou de cabelo humano</h2>
<p>Nenhuma das duas é “melhor”. As sintéticas custam menos, já vêm penteadas e pedem menos cuidado. As de cabelo humano custam mais e dão mais trabalho, mas podem ser cortadas, penteadas e tingidas como o seu próprio cabelo. O conselho da American Cancer Society é escolher a que faz você se sentir melhor.</p>
<p>Duas coisas para saber:</p>
<ul>
<li><b>Calor.</b> A fibra sintética comum pode derreter ou ficar arrepiada. Mantenha-a longe de secador, modelador de cachos e chapinha, a menos que ela seja indicada como resistente ao calor (heat-friendly), e também de forno aberto, bocas do fogão e chamas (American Cancer Society).</li>
<li><b>Quanto tempo dura.</b> As fontes divergem bastante. Para perucas sintéticas, falam de 3 a 9 meses de uso; para cabelo humano, de cerca de 9 meses a 3 ou 4 anos. O cabelo humano costuma durar mais, mas desconfie de qualquer número isolado.</li>
</ul>
<p>Algumas pessoas têm duas perucas, para sempre ter uma para usar enquanto a outra é lavada (Macmillan, Cancer Research UK).</p>

<h2>Uma palavra honesta sobre anúncios baratos de “cabelo humano”</h2>
<p>A Alopecia UK e a National Alopecia Areata Foundation alertam para perucas de “cabelo humano” vendidas na internet a preços extremamente baixos: elas podem ser totalmente sintéticas ou ter só uma pequena parte de cabelo humano, e as fotos de catálogo raramente se parecem com a peruca que chega. Perucas de cabelo humano de lojas especializadas costumam custar centenas ou milhares (o Breastcancer.org fala em cerca de US$ 800 a US$ 3.000 ou mais). Uma peruca de marketplace é outro produto, a outro preço. Ela pode ser uma boa peruca para o dia a dia ou de reserva, mas leia avaliações de compradores reais com fotos, confira as condições de devolução e não confie só na descrição do vendedor.</p>

<h2>Conforto e cuidados com o couro cabeludo durante o tratamento</h2>
<ul>
<li>À medida que o cabelo cai, o couro cabeludo pode coçar, doer ou ficar sensível, e também mais sensível ao frio, ao vento e ao sol.</li>
<li>Use uma touca interna macia por baixo da peruca. A Macmillan sugere uma touca fina de algodão, que absorva o suor; algodão, bambu e seda estão entre os tecidos mais suaves.</li>
<li>Com a pele da cabeça descoberta ao ar livre, use protetor solar de amplo espectro com FPS de pelo menos 30, ou um chapéu (American Cancer Society, National Cancer Institute).</li>
<li>Trate com delicadeza o cabelo que ainda resta: xampu suave, no máximo duas vezes por semana (American Cancer Society), escova macia, e seque com leves batidinhas da toalha.</li>
<li>Tire a peruca sempre que puder, à noite e no banho. Uma touca de dormir macia reduz o atrito com o travesseiro.</li>
<li><b>Fita e cola:</b> a Macmillan diz que é possível usar fita dupla-face hipoalergênica, mas consulte antes o seu médico ou a equipe de enfermagem, porque a pele pode estar sensível durante o tratamento. Uma faixa antideslizante acolchoada é uma alternativa que dispensa adesivo.</li>
<li>Se a peruca esquentar, ajuda um modelo mais leve e mais curto, ou um “halo” (cabelo só nas laterais, usado por baixo de um chapéu).</li>
</ul>

<h2>Resfriamento do couro cabeludo: pergunte à sua equipe</h2>
<p>O resfriamento do couro cabeludo (a “touca gelada”, em inglês cold cap) esfria o couro cabeludo durante a quimioterapia para que menos medicamento chegue aos folículos, e algumas pessoas conservam mais cabelo. A Cancer Research UK e a Macmillan dizem que ele não funciona para todo mundo, só funciona com certos medicamentos e em geral não é oferecido nos cânceres do sangue nem com quimioterapia por bomba de infusão ou em comprimidos. Saber se ele serve para você é uma pergunta para a sua equipe de oncologia, não para uma loja.</p>

<h2>Você não precisa usar peruca</h2>
<p>Lenços, turbantes, toucas macias de algodão, gorros e chapéus são opções igualmente válidas, seja no lugar da peruca, seja nos dias em que a peruca parece demais. Existem chapéus e lenços com franja ou cabelo acoplado, e toppers para quando o cabelo fica ralo no alto da cabeça. Algumas pessoas preferem deixar a cabeça descoberta. Sobrancelhas e cílios também podem cair, por isso a Macmillan sugere comprar com antecedência produtos para sobrancelhas e cílios e aprender a usá-los enquanto você se sente bem.</p>

<h2>Depois do tratamento</h2>
<p>O cabelo costuma voltar a crescer. O National Cancer Institute diz que ele muitas vezes volta 2 a 3 meses depois do fim do tratamento; a Cancer Research UK fala em 3 a 6 meses. Os primeiros fios costumam ser diferentes: mais finos, mais cacheados ou mais lisos, ou de outra cor, e essas mudanças quase sempre são temporárias. Em um pequeno número de pessoas a queda pode ser permanente, o que a Cancer Research UK associa principalmente ao medicamento docetaxel. Pergunte à sua equipe o que esperar do seu tratamento.</p>

<h2>Ajuda com o custo</h2>
<p>Quem paga a peruca depende do país. Para o Brasil, conferimos em fontes oficiais o que o SUS, os planos de saúde e o Imposto de Renda preveem, e quais serviços emprestam ou doam perucas, como o INCA (para os seus pacientes) e a ONG Cabelegria. Veja o guia <a href="/pt/queda-de-cabelo/peruca-sus-plano-de-saude-brasil">Peruca pelo SUS ou plano de saúde: o que vale no Brasil</a>.</p>

<h2>Apoio</h2>
<p>A Look Good Feel Better oferece oficinas gratuitas, on-line e presenciais, sobre os efeitos do tratamento na aparência, para pessoas em tratamento contra o câncer. No Reino Unido, a Macmillan tem uma linha de apoio e uma comunidade on-line. No Brasil, o INCA tem um serviço de voluntariado que empresta perucas aos seus pacientes durante o tratamento. O serviço de apoio oncológico ou de perucas do seu hospital também pode ajudar com o ajuste.</p>
"""

CHEMO_FAQ = [
    ("Toda quimioterapia faz o cabelo cair?",
     "Não. Só alguns medicamentos de quimioterapia causam queda de cabelo; outros causam um leve afinamento ou nada (Cancer Research UK, American Cancer Society). Pergunte à sua equipe de oncologia o que o seu tratamento costuma fazer."),
    ("Quando devo comprar uma peruca para a quimioterapia?",
     "Se for possível, antes de o cabelo cair: é mais fácil acertar a cor e o corte, e você tem tempo para se acostumar. A queda costuma começar cerca de 2 a 3 semanas depois do início do tratamento. Não há pressão; você também pode escolher a peruca depois."),
    ("Qual tamanho de peruca escolher se estou perdendo o cabelo?",
     "A sua cabeça pode ficar até um tamanho menor depois da queda (American Cancer Society), então escolha uma touca regulável e meça com o cabelo molhado ou alisado rente à cabeça. Se ficar entre dois tamanhos, vá pela sua maior medida."),
    ("Posso usar fita ou cola de peruca durante a quimioterapia?",
     "Consulte antes o seu médico ou a equipe de enfermagem, porque a pele pode estar sensível (Macmillan). Uma faixa antideslizante acolchoada segura a peruca sem adesivo."),
    ("Quanto tempo dura uma peruca?",
     "As fontes divergem: de cerca de 3 a 9 meses para perucas sintéticas e de cerca de 9 meses a 3 ou 4 anos para cabelo humano, conforme o uso e os cuidados. O cabelo humano costuma durar mais."),
    ("O cabelo volta igual depois da quimioterapia?",
     "Muitas vezes, não no começo. Os fios novos podem vir mais finos, mais cacheados ou mais lisos, ou de outra cor, e essas mudanças quase sempre são temporárias. Em um pequeno número de pessoas a queda pode ser permanente."),
]

ALOPECIA_BODY = """
<h2>Os tipos, em resumo</h2>
<p>A alopecia areata é uma doença autoimune: o sistema imunológico ataca os folículos capilares e costuma causar falhas redondas no couro cabeludo. Ela também pode afetar a barba, as sobrancelhas, os cílios e o corpo. Não deixa cicatriz, então os folículos ainda podem voltar a produzir cabelo. A <b>alopecia total</b> é a perda de todo o cabelo do couro cabeludo; a <b>alopecia universal</b> é a perda dos pelos do couro cabeludo, do rosto e do corpo, e é rara (American Academy of Dermatology).</p>
<p>Ninguém consegue prever a evolução. A National Alopecia Areata Foundation diz que não há como prever a queda e o crescimento do cabelo, e a British Association of Dermatologists observa que a maioria das pessoas tem novos episódios. Os números dela: quando a perda é limitada, cerca de 4 em cada 5 pessoas recuperam todo o cabelo em até um ano, sem tratamento; quando mais da metade do cabelo cai no início, ou todo ele em qualquer fase, a chance de recuperação completa é de cerca de 1 em 10. O cabelo que volta muitas vezes nasce branco no começo.</p>
<p>Uma peruca não trata a alopecia, e nada aqui é orientação de tratamento. O que os dermatologistas dizem é que algumas pessoas preferem usar peruca enquanto esperam a recuperação, e que, para alguns pacientes, a peruca é uma parte essencial de se sentir como si mesmo.</p>

<h2>Peruca inteira, topper ou camuflagem</h2>
<ul>
<li><b>Falhas, perda leve:</b> fibras capilares (precisam de algum cabelo para se prender), pós para o couro cabeludo e sprays de retoque de raiz podem disfarçar as falhas. Eles não tratam a queda (NAAF).</li>
<li><b>Perda no alto da cabeça ou parcial:</b> um topper, um aplique parcial que se prende ao seu cabelo com pentinhos, se mistura ao cabelo que você ainda tem.</li>
<li><b>Perda extensa ou total:</b> uma peruca inteira.</li>
<li><b>Extensões</b> podem esconder falhas em cabelos longos, mas a British Association of Dermatologists alerta contra tensão demais, que pode causar alopecia por tração.</li>
</ul>

<h2>Como manter a peruca firme em um couro cabeludo sem cabelo</h2>
<p>Sem cabelo para prender os clipes, a peruca precisa se firmar de outro jeito. Na ordem do que tentar primeiro:</p>
<ol>
<li><b>Ajuste.</b> Meça com cuidado (veja abaixo). Uma peruca que escorrega geralmente está no tamanho errado antes de estar com a fixação errada.</li>
<li><b>Uma faixa antideslizante.</b> A NAAF descreve as vantagens e desvantagens: as de silicone seguram bem na pele sem cabelo, mas algumas pessoas as acham grudentas ou quentes; as de veludo são mais suaves para um couro cabeludo sensível; as de tela são mais frescas, mas podem não segurar bem sem cabelo; uma faixa de veludo com silicone junta conforto e firmeza.</li>
<li><b>Uma touca mais segura.</b> Toucas de estilo médico têm forros macios ou uma área de silicone antideslizante; as toucas costuradas à mão são as mais confortáveis na perda total ou com couro cabeludo sensível, e são as mais caras.</li>
<li><b>Fita ou cola</b>, se ainda precisar de mais firmeza (veja a próxima seção).</li>
</ol>
<p>Se você ainda tem algum cabelo, pequenos clipes costurados na peruca podem segurá-la. A Alopecia UK diz que uma peruca bem ajustada deve parecer firme para praticar esporte e em dias de vento.</p>

<h2>Fita e cola, com segurança</h2>
<ul>
<li>“Sempre faça o teste de contato com produtos novos”, aconselha a NAAF: aplique uma pequena quantidade na pele antes e observe se há irritação por adesivos, clipes ou níquel.</li>
<li>Antes de aplicar, limpe e seque o couro cabeludo. Passe uma camada fina de cola na linha do cabelo, espere ficar pegajosa e então pressione a renda do centro para fora (NAAF).</li>
<li>Para tirar, use removedor de cola de peruca (ou álcool 91%, que, segundo a NAAF, pode irritar um couro cabeludo sensível), espere um ou dois minutos e limpe com delicadeza. Retire a fita depois de cada uso.</li>
<li>Para nadar, cola à prova d’água ou fita dupla-face seguram melhor.</li>
</ul>

<h2>O que são perucas a vácuo, e por que elas não estão no AliExpress</h2>
<p>Uma peruca a vácuo (de sucção) é feita sob medida a partir de um molde ou de um escaneamento da sua cabeça e se mantém por sucção, sem fita nem cola. A NAAF diz que elas costumam custar milhares de dólares, e a Alopecia UK fala em cerca de £3.000. Exigem um couro cabeludo totalmente sem cabelo e manutenção regular, e não se deve dormir com elas. São próteses feitas sob medida por fabricantes especializados. Uma peruca de marketplace com uma tira de silicone ou com touca forrada de silicone não é uma peruca a vácuo, diga o anúncio o que disser.</p>

<h2>Calor e suor</h2>
<p>As sugestões da NAAF para o tempo quente e para a atividade física: uma peruca mais curta e menos densa; uma touca simples de tela (wefted) ou com risca de monofilamento, que deixam passar mais ar; e uma faixa antideslizante de tela. As perucas halo ou “hat fall”, com cabelo só nas laterais e usadas por baixo de um chapéu, são a opção mais fresca. Bordas finas que imitam a pele e toucas de silicone parecem naturais, mas podem esquentar, porque o material não respira.</p>

<h2>Como medir</h2>
<p>Segundo o guia da NAAF, a circunferência é a medida mais importante. Comece na linha do cabelo, cerca de quatro dedos acima das sobrancelhas, passe logo acima das orelhas até a nuca e volte, com a fita justa, mas com folga para um dedo. Meça também da testa até a nuca, de uma orelha à outra por cima da cabeça e de uma têmpora à outra pela parte de trás. Se você ficar entre dois tamanhos, escolha o maior: é mais fácil apertar uma peruca do que alargá-la. A Alopecia UK acrescenta que uma peruca que “parece peruca” muitas vezes está simplesmente grande demais, e que as tiras de ajuste só resolvem até certo ponto. Tamanhos pequenos e grandes são mais difíceis de encontrar.</p>

<h2>Sintética, sintética resistente ao calor ou de cabelo humano</h2>
<ul>
<li><b>Sintética tradicional</b> (NAAF): já vem penteada, pesa menos no bolso, aguenta a umidade, em geral não aceita calor, dura cerca de 4 a 6 meses de uso diário e pode ter brilho artificial.</li>
<li><b>Sintética resistente ao calor:</b> aceita um pouco de modelagem com calor, mas arrepia com o atrito de golas, lenços e encostos de cabeça do carro.</li>
<li><b>Cabelo humano:</b> o visual mais natural; pode ser cortada, tingida e modelada; pede mais cuidado, é a que mais reage à umidade, seca devagar e pode durar anos se bem cuidada.</li>
</ul>
<p>Qual é mais fresca ou mais leve? As organizações se contradizem, então não vamos fingir que sabemos. Na prática, o conforto depende mais da touca e da densidade do que da fibra.</p>

<h2>Cuidados com a peruca</h2>
<p>A NAAF sugere lavar a cada 10 a 14 usos. Sintética: água fria e produtos para peruca sintética, secagem ao ar, e calor só se ela for indicada como resistente ao calor. Cabelo humano: xampu sem sulfato, protetor térmico antes de modelar, guarde em um suporte, e não durma nem tome banho com ela.</p>

<h2>Cuidados com o couro cabeludo</h2>
<ul>
<li>Lave algumas vezes por semana com um produto suave e sem sulfato; use um hidratante sem perfume se a pele estiver seca ou coçando (NAAF).</li>
<li>Uma touca interna macia por baixo da peruca reduz o atrito.</li>
<li>Ao ar livre, a American Academy of Dermatology recomenda, na pele descoberta, protetor solar de amplo espectro e resistente à água, com FPS 30 ou mais, reaplicado a cada 2 horas e depois de suar ou nadar, ou então um chapéu ou uma peruca.</li>
<li>O cabelo normalmente avisa antes de você bater a cabeça: sem ele, cuidado com portas baixas, armários e galhos (British Association of Dermatologists).</li>
</ul>

<h2>Sobrancelhas e cílios</h2>
<ul>
<li><b>Sobrancelhas:</b> lápis, pós e moldes (teste o tom antes em uma área pequena), adesivos temporários de sobrancelha, ou perucas de sobrancelha, pequenos apliques colados no osso da sobrancelha.</li>
<li><b>Sobrancelhas semipermanentes:</b> a NAAF diz que a micropigmentação fio a fio (microblading) dura cerca de 18 a 24 meses, pode deixar cicatriz e não é ideal para todos os tipos de pele; escolha um profissional com muita experiência.</li>
<li><b>Cílios:</b> cílios postiços em fita ou em tufos (os mais leves são mais confortáveis), ou cílios magnéticos com delineador magnético, que dispensam cola. Se usar cola de cílios, a NAAF recomenda uma sem látex, feita para olhos sensíveis, e um removedor em vez de puxar.</li>
<li>Sem sobrancelhas e cílios, os olhos ficam menos protegidos: óculos, um chapéu ou uma faixa de suor ajudam (American Academy of Dermatology).</li>
</ul>

<h2>Comprar on-line sem se arrepender</h2>
<p>Para a primeira peruca, a Alopecia UK recomenda um salão especializado em perucas para orientar sobre tamanho e ajuste, e a NAAF sugere uma loja de perucas médicas ou independente, onde dá para experimentar. Ainda assim, muita gente compra on-line, principalmente uma segunda peruca ou a do dia a dia. A lista da NAAF para comprar on-line:</p>
<ul>
<li>Um vendedor com política de devolução clara e atendimento ao cliente. Pergunte antes sobre taxas de reposição de estoque; perucas personalizadas muitas vezes não podem ser devolvidas.</li>
<li>Avaliações de fora da página do próprio vendedor, e fotos e vídeos de clientes reais. As perucas raramente se parecem com as fotos de catálogo.</li>
<li>Desconfie de “cabelo humano” a um preço suspeitamente baixo. A Alopecia UK alerta que essas perucas podem ser totalmente sintéticas ou ter pouco cabelo humano.</li>
</ul>

<h2>Ajuda com o custo</h2>
<p>Alguns seguros e serviços de saúde ajudam a pagar a peruca na alopecia, mas a NAAF lembra que não há garantia. Para o Brasil, conferimos em fontes oficiais o que o SUS, os planos de saúde e o Imposto de Renda preveem. Das organizações que encontramos, a ONG Cabelegria é a única que aceita expressamente pedidos de peruca gratuita por alopecia, com atestado médico informando o CID. Veja o guia <a href="/pt/queda-de-cabelo/peruca-sus-plano-de-saude-brasil">Peruca pelo SUS ou plano de saúde: o que vale no Brasil</a>.</p>

<h2>Apoio</h2>
<p>Você não precisa resolver tudo sozinho. A NAAF mantém grupos de apoio nos Estados Unidos; a Alopecia UK tem grupos locais e on-line; e a British Association of Dermatologists observa que o seu médico pode indicar um psicólogo ou apoio de outras pessoas que vivem a mesma situação.</p>
"""

ALOPECIA_FAQ = [
    ("Qual a melhor peruca para alopecia total ou universal?",
     "Uma que fique bem ajustada e se mantenha firme sem cabelo para prender: touca regulável, uma touca interna macia e uma faixa antideslizante, com fita ou cola só se for preciso. As toucas costuradas à mão são as mais confortáveis em um couro cabeludo sem cabelo, mas são as mais caras (NAAF)."),
    ("Como evitar que a peruca escorregue se eu não tenho cabelo?",
     "Primeiro confira o ajuste; depois acrescente uma faixa antideslizante (a de silicone segura mais, a de veludo é a mais suave), escolha uma touca mais segura e use fita ou cola só depois de um teste de contato (NAAF)."),
    ("Dá para comprar uma peruca a vácuo no AliExpress?",
     "Não. Perucas a vácuo são próteses moldadas sob medida por fabricantes especializados e custam milhares (NAAF; a Alopecia UK fala em cerca de £3.000). Um anúncio com uma tira de silicone não é uma peruca a vácuo."),
    ("O cabelo volta a crescer na alopecia areata?",
     "Não dá para prever. A British Association of Dermatologists diz que cerca de 4 em cada 5 pessoas com perda limitada recuperam todo o cabelo em até um ano, mas, na perda extensa ou total, a chance de recuperação completa é de cerca de 1 em 10. Pergunte a um dermatologista sobre o seu caso."),
    ("Peruca ou topper tratam a alopecia?",
     "Não. Peruca, topper, fibras ou pós disfarçam a queda; não a tratam."),
    ("Peruca barata de cabelo humano é mesmo de cabelo humano?",
     "Nem sempre. A Alopecia UK e a NAAF alertam que perucas de “cabelo humano” muito baratas podem ser sintéticas ou ter pouco cabelo humano. Confira fotos de compradores reais, avaliações e a política de devolução."),
]

BR_LEDE = ("Este guia reúne o que as leis e as páginas oficiais dizem sobre peruca no SUS, nos planos de saúde e no Imposto de Renda, "
           "e onde é possível conseguir uma peruca gratuita, para quem perde o cabelo na quimioterapia ou com alopecia. "
           "Conferimos tudo em 5 de dezembro de 2026; quando não conseguimos confirmar algo em fonte oficial, dizemos isso.")

BR_BODY = """
<h2>Resposta curta</h2>
<div class="callout"><p>No Brasil, não encontramos nenhuma lei federal que obrigue o SUS a fornecer peruca, e a lei dos planos de saúde (Lei 9.656/98) permite excluir próteses não ligadas a um ato cirúrgico. A peruca também não aparece entre as despesas médicas dedutíveis no Perguntas e Respostas do IRPF 2026. O caminho concreto é a doação: o INCA empresta perucas aos seus próprios pacientes durante o tratamento, e a ONG Cabelegria envia perucas gratuitas pelos Correios para todo o Brasil, mediante comprovação documental.</p></div>

<h2>Quem paga e quanto</h2>
<div class="table-wrap"><table>
<thead><tr><th>Esquema</th><th>Valor</th><th>Condições</th></tr></thead>
<tbody>
<tr><td>SUS, nível federal (Lei 15.127/2025)</td><td>Nenhum: a lei não prevê fornecimento de perucas</td><td>A lei de 28/04/2025 só cria a Campanha Nacional de Incentivo à Doação de Cabelo a Pessoas Carentes em Tratamento de Câncer e Vítimas de Escalpelamento, todos os anos na semana de 27 de novembro, para conscientização. Não menciona perucas, o SUS nem qualquer obrigação de fornecê-las.</td></tr>
<tr><td>Estado de São Paulo (Lei 16.122/2016)</td><td>Nenhum valor: banco de perucas doadas</td><td>A lei de 18/01/2016 apenas autoriza a criação de um banco de perucas, abastecido com doações recolhidas por instituições do SUS, para pessoas com alopecia provocada pela quimioterapia. É uma autorização, não uma obrigação, e não encontramos regulamentação nem implementação.</td></tr>
<tr><td>Planos de saúde (Lei 9.656/1998, art. 10)</td><td>Nenhum valor previsto em lei</td><td>O plano-referência pode excluir o “fornecimento de próteses, órteses e seus acessórios não ligados ao ato cirúrgico” (inciso VII) e as próteses para fins estéticos (inciso II). Não encontramos nenhum documento da ANS sobre perucas: aplicar o inciso VII à peruca é uma leitura da lei, não uma posição da ANS.</td></tr>
<tr><td>Imposto de Renda (IRPF 2026)</td><td>Peruca não listada como dedutível</td><td>A palavra “peruca” não aparece no Perguntas e Respostas IRPF 2026 (versão de 23/04/2026). A lista de aparelhos e próteses ortopédicas (pergunta 374) não inclui perucas. Não encontramos Solução de Consulta da Receita sobre perucas.</td></tr>
<tr><td>INCA (Instituto Nacional de Câncer)</td><td>Empréstimo gratuito</td><td>Serviço de voluntariado que empresta perucas durante o tratamento, para pacientes do INCA (página atualizada em 23/03/2023).</td></tr>
<tr><td>Cabelegria (ONG, São Paulo)</td><td>Peruca gratuita</td><td>Envio pelos Correios para qualquer lugar do Brasil, ou por bancos de perucas fixos e itinerantes, mediante comprovação documental: documento com CPF e RG, laudo médico (na alopecia, atestado médico informando o CID) e comprovante de quimioterapia (só para pacientes oncológicos). Lido em 05/12/2026.</td></tr>
</tbody>
</table></div>

<h2>Como pedir, passo a passo</h2>
<ol>
<li>Se você se trata no INCA, pergunte pelo serviço de voluntariado que empresta perucas durante o tratamento.</li>
<li>Para pedir à Cabelegria, separe os documentos: documento de identidade com CPF e RG; laudo médico (em caso de alopecia, atestado médico informando o CID); e, se você for paciente oncológico, comprovante de quimioterapia.</li>
<li>Preencha o formulário “Quero uma peruca” no site da Cabelegria. A ONG entrega as perucas pelos Correios, para qualquer lugar do Brasil, ou por meio dos seus bancos de perucas fixos e itinerantes.</li>
<li>Se você tem plano de saúde, pergunte à operadora se ela cobre a peruca e em que condições. A lei permite excluir próteses não ligadas a um ato cirúrgico, então não conte com a cobertura antes de ter a resposta.</li>
<li>Na declaração do Imposto de Renda, saiba que a peruca não consta do Perguntas e Respostas IRPF 2026 nem da lista de próteses ortopédicas da Receita. Para os aparelhos e as próteses ortopédicas que são dedutíveis, a Receita exige receituário médico e nota fiscal em nome do beneficiário (pergunta 367).</li>
</ol>

<h2>Comprar on-line ou no exterior</h2>
<p>Como não encontramos nenhuma regra federal nem dos planos de saúde que preveja o pagamento de peruca, comprar on-line ou em um marketplace estrangeiro como o AliExpress não faz você perder um reembolso que existiria numa loja física: nas fontes oficiais que lemos, esse reembolso não existe. As perucas doadas pelo INCA e pela Cabelegria não dependem de compra.</p>
<p>No Imposto de Renda, a Receita aceita despesas médicas feitas no exterior desde que comprovadas com documentação idônea, que identifique pelo menos o nome, o endereço e o CPF ou CNPJ de quem prestou o serviço (perguntas 367 e 368). Isso não muda o ponto principal: a peruca não está na lista de despesas dedutíveis, e nenhuma fonte diz se um recibo de marketplace atenderia a essas exigências.</p>
<p>Uma peruca comprada on-line ainda pode fazer sentido como peruca de reserva, ou como uma peruca que você paga do próprio bolso.</p>

<h2>Instituições e outras ajudas</h2>
<ul>
<li><b>INCA</b>: o Instituto Nacional de Câncer tem um serviço de voluntariado que empresta perucas aos seus pacientes durante o tratamento.</li>
<li><b>Cabelegria</b>: ONG de São Paulo que doa perucas a pacientes com câncer pelos Correios e por bancos de perucas fixos e itinerantes. O formulário também aceita casos de alopecia, com atestado médico informando o CID.</li>
<li><b>Doação de cabelo</b>: se você quer doar o seu cabelo, a Lei 15.127/2025 criou uma campanha nacional de incentivo à doação de cabelo, todos os anos na semana de 27 de novembro.</li>
</ul>

<h2>O que não conseguimos confirmar</h2>
<ul>
<li><b>Leis estaduais.</b> Notícias falam de leis, programas ou projetos ligados a perucas ou à doação de cabelo no Distrito Federal, no Amazonas, no Espírito Santo, no Rio de Janeiro, em Minas Gerais, no Paraná e na Paraíba, mas não conseguimos ler o texto oficial de nenhum deles. Pergunte à Secretaria de Saúde do seu estado se existe uma lei ou um programa de perucas e se ele está funcionando.</li>
<li><b>Banco de perucas em São Paulo.</b> A lei de 2016 autoriza o banco, mas não encontramos sinal de que ele tenha sido criado. Pergunte na unidade do SUS onde você se trata.</li>
<li><b>Projeto de lei federal.</b> Uma fonte secundária diz que o PL 5547/2026, apresentado em 13/10/2026, permitiria ao SUS organizar a doação, o processamento, a fabricação e a distribuição de próteses capilares. Não lemos o texto no site da Câmara e não há andamento informado. Um projeto não muda nada enquanto não for aprovado.</li>
<li><b>ANS.</b> Não encontramos nenhum documento da ANS sobre perucas. Pergunte à sua operadora se ela cobre e em que condições.</li>
<li><b>Receita Federal.</b> Não encontramos Solução de Consulta sobre “peruca”, “prótese capilar” ou alopecia. Em caso de dúvida, consulte a Receita ou um contador antes de declarar.</li>
<li><b>Alopecia sem câncer.</b> Das fontes que lemos, só a Cabelegria cita a alopecia expressamente; o INCA e as leis estaduais noticiadas tratam de câncer ou quimioterapia.</li>
<li><b>Recibos de marketplace.</b> Nenhuma fonte diz se um recibo do AliExpress ou de outro marketplace serve como comprovante para qualquer desses fins.</li>
</ul>
"""

BR_FAQ = [
    ("O SUS é obrigado a dar peruca para quem faz quimioterapia?",
     "Não encontramos nenhuma lei federal com essa obrigação. A Lei 15.127/2025 só cria uma campanha anual de incentivo à doação de cabelo. Em São Paulo, a Lei 16.122/2016 apenas autoriza um banco de perucas doadas. Notícias falam de leis em outros estados, mas não conseguimos confirmar nenhuma em texto oficial."),
    ("O plano de saúde cobre peruca?",
     "Não há garantia. A Lei 9.656/98, art. 10, inciso VII, permite que o plano-referência exclua próteses não ligadas ao ato cirúrgico, e não encontramos nenhum documento da ANS sobre perucas. Pergunte à sua operadora."),
    ("Posso deduzir a peruca no Imposto de Renda?",
     "Pelas regras publicadas, não conte com isso. A peruca não aparece no Perguntas e Respostas IRPF 2026, e a lista de aparelhos e próteses ortopédicas da Receita não a inclui. Não encontramos decisão da Receita específica sobre perucas."),
    ("Como conseguir uma peruca de graça para a quimioterapia?",
     "A ONG Cabelegria envia perucas gratuitas pelos Correios para qualquer lugar do Brasil, mediante documento com CPF e RG, laudo médico e comprovante de quimioterapia. Quem se trata no INCA pode pedir uma peruca emprestada ao serviço de voluntariado durante o tratamento."),
    ("Quem tem alopecia consegue peruca gratuita?",
     "A Cabelegria aceita pedidos de alopecia com atestado médico informando o CID. Das fontes que lemos, é a única que cita a alopecia expressamente."),
    ("Uma peruca comprada no AliExpress pode ser reembolsada ou deduzida?",
     "Não encontramos nenhum reembolso público ou de plano de saúde para perucas, e a peruca não está na lista de despesas dedutíveis do IRPF 2026. Nenhuma fonte oficial trata de recibos de marketplace."),
]

ARTICLES = [
    dict(
        key="chemo",
        slug="peruca-quimioterapia",
        title="Peruca na quimioterapia: quando escolher, tamanho, cor e cuidados",
        h1="Como escolher uma peruca durante a quimioterapia",
        desc="Quando escolher a peruca, como acertar a cor, por que o tamanho da cabeça muda, qual touca é mais suave e como comprar on-line sem se arrepender. Conferido com as orientações de entidades de apoio ao câncer.",
        lede="Perder o cabelo por causa do tratamento é difícil, e escolher uma peruca enquanto você lida com todo o resto pode parecer uma tarefa a mais. Este guia reúne o que a American Cancer Society, o National Cancer Institute, a Cancer Research UK, a Macmillan, o Breastcancer.org e a Look Good Feel Better realmente recomendam, para você escolher uma vez e escolher bem.",
        body=CHEMO_BODY,
        faq=CHEMO_FAQ,
        sources=src("acs_wig", "acs_hl", "acs_hat", "nci", "cruk_drug", "cruk_wig", "mac_wig", "mac_hl", "mac_cool", "bco", "lgfb", "nhs_hl", "auk_wig", "naaf_buy", "br_inca"),
        shop=[("Perucas curtas pixie", "pixie cut wig human hair"), ("Perucas chanel", "bob wig human hair"), ("Perucas com franja", "wig with bangs human hair"),
              ("Chapéus com cabelo", "hat with hair attached"), ("Toucas macias de algodão", "chemo cap cotton"), ("Toucas internas para peruca", "wig cap liner"),
              ("Faixas antideslizantes", "wig grip band"), ("Toucas de cetim para dormir", "satin sleep cap")],
    ),
    dict(
        key="alopecia",
        slug="peruca-alopecia",
        title="Peruca para alopecia: ajuste, fixação, cola e cuidados com o couro cabeludo",
        h1="Peruca para alopecia: o que segura, o que é confortável, o que evitar",
        desc="Como manter a peruca firme sem cabelo, faixa antideslizante, fita ou cola, toppers para perda parcial, sobrancelhas e cílios, e como comprar on-line com segurança. Com base na NAAF, na Alopecia UK e em dermatologistas.",
        lede="Na alopecia, a peruca não é uma escolha de moda e também não é um tratamento: é uma forma de se sentir como você mesmo enquanto convive com uma condição imprevisível. Este guia reúne os conselhos práticos da National Alopecia Areata Foundation, da Alopecia UK, da American Academy of Dermatology e da British Association of Dermatologists.",
        body=ALOPECIA_BODY,
        faq=ALOPECIA_FAQ,
        sources=src("naaf_aa", "naaf_basics", "naaf_buy", "naaf_scalp", "naaf_brow", "naaf_lash", "naaf_wr", "naaf_sg", "aad_aa", "aad_sc", "bad", "auk_wig", "auk_sg", "nhs_hl", "br_cabelegria"),
        shop=[("Perucas sem cola", "glueless wig human hair"), ("Toppers de cabelo humano", "hair topper human hair"), ("Perucas chanel curtas", "bob wig human hair"),
              ("Faixas antideslizantes", "wig grip band"), ("Toucas internas para peruca", "wig cap liner"), ("Cílios magnéticos", "magnetic eyelashes"),
              ("Próteses capilares masculinas", "toupee hair system")],
    ),
    dict(
        key="coverage",
        region="pt-BR",
        slug="peruca-sus-plano-de-saude-brasil",
        title="Peruca pelo SUS ou plano de saúde? O que vale no Brasil em 2026",
        h1="Peruca pelo SUS ou plano de saúde: o que vale no Brasil",
        desc="O SUS dá peruca? O plano de saúde cobre? Dá para deduzir no Imposto de Renda? O que dizem as leis no Brasil e onde conseguir peruca gratuita na quimioterapia ou na alopecia (INCA, Cabelegria).",
        lede=BR_LEDE,
        body=BR_BODY,
        faq=BR_FAQ,
        sources=src("br_l15127", "br_sp16122", "br_l9656", "br_irpf", "br_inca", "br_cabelegria"),
        shop=[("Perucas curtas pixie", "pixie cut wig human hair"), ("Perucas chanel", "bob wig human hair"), ("Chapéus com cabelo", "hat with hair attached"),
              ("Toucas macias de algodão", "chemo cap cotton"), ("Toucas internas para peruca", "wig cap liner"), ("Faixas antideslizantes", "wig grip band")],
    ),
]
