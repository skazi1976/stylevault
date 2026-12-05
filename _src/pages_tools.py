# -*- coding: utf-8 -*-
"""Tools: cap size, length, delivered price (import VAT + duty by country)."""


def build(b):
    hub = f"""
<div class="wrap page">
{b.crumbs([("Tools", None)])}
<h1>Wig tools</h1>
<p class="lede prose">Small calculators for the three things a listing does not tell you. They run in your browser; nothing you type is sent anywhere.</p>
<div class="tiles">
<a class="tile" href="/tools/delivered-price"><b>Delivered price calculator</b><span>Import VAT, duty and carrier fees for 7 countries, from official sources.</span></a>
<a class="tile" href="/tools/cap-size"><b>Cap size calculator</b><span>Petite, average or large from one measurement, in inches or centimetres.</span></a>
<a class="tile" href="/tools/length"><b>Where will the hair fall?</b><span>Your height and a wig length: chin, shoulder, mid-back or waist.</span></a>
<a class="tile" href="/finder"><b>Wig finder</b><span>Four questions build the search for you.</span></a>
</div></div>"""
    b.add("/tools/", "tools/index.html", "tools", "Wig tools: delivered price, cap size and length calculators",
          "Free wig calculators: delivered price with VAT and duty by country, cap size from one measurement, and where a wig length falls on you.",
          hub, [b.crumb_ld([("Tools", None)])])

    # ---------- cap size ----------
    cap_faq = [
        ("What if I am between two cap sizes?", "Choose the larger size. A cap that is slightly big can be tightened with the adjustable straps; a cap that is too small cannot be let out and will press on the hairline."),
        ("Do I need to measure if the wig has adjustable straps?", "It is still worth it. Straps take up a small difference, roughly half an inch either way. If your head is clearly petite or large, look for a listing that offers that cap size as an option."),
        ("Should I measure over my own hair?", "Measure the way you will wear the wig. If you wear braids or cornrows under it, measure over them; flat hair or a bare scalp measures smaller."),
    ]
    cap = f"""
<div class="wrap page">
{b.crumbs([("Tools", "/tools/"), ("Cap size", None)])}
<h1>Wig cap size calculator</h1>
<p class="lede prose">Measure around your head once and see which cap size fits. Most AliExpress wigs come in an average cap with adjustable straps; some listings also offer petite or large.</p>
<div class="tool" style="max-width:720px">
<div class="row">
<div><label for="cm">Around your head</label><input id="cm" type="number" inputmode="decimal" min="15" max="70" step="0.1" placeholder="e.g. 22.5"></div>
<div><label for="unit">Unit</label><select id="unit"><option value="in">inches</option><option value="cm">centimetres</option></select></div>
</div>
<div class="out" id="capout" aria-live="polite">Enter your measurement.</div>
</div>
<div class="prose">
<h2>How to measure</h2>
<ol>
<li>Use a soft tape measure. A phone charger cable and a ruler work too.</li>
<li>Start at your front hairline, in the middle of your forehead.</li>
<li>Go above the ear, round the back of the head along the nape where the hair starts, above the other ear, and back to the start.</li>
<li>Keep the tape flat and snug, not tight. Read the number where it meets the start.</li>
</ol>
<h2>The sizes</h2>
<div class="table-wrap"><table>
<tr><th>Cap size</th><th>Around the head</th></tr>
<tr><td>Petite (small)</td><td>20.5 to 21.5 in (52 to 54.5 cm)</td></tr>
<tr><td>Average (medium)</td><td>21.5 to 22.5 in (54.5 to 57 cm)</td></tr>
<tr><td>Large</td><td>22.5 to 23.5 in (57 to 59.5 cm)</td></tr>
</table></div>
<p class="small muted">These are the ranges used by most wig makers. A seller's own chart can differ by a little; if a listing shows its own chart, that one wins.</p>
{b.faq_html(cap_faq)}
</div></div>
<script>
(function(){{var i=document.getElementById("cm"),u=document.getElementById("unit"),o=document.getElementById("capout");
function f(){{var v=parseFloat(i.value);if(!(v>0)){{o.textContent="Enter your measurement.";return;}}
var inch=u.value==="cm"?v/2.54:v;if(inch<15||inch>28){{o.textContent="That looks outside a head measurement. Check the unit.";return;}}
var s,n;if(inch<20.5){{s="Petite, or smaller";n="Look for listings that offer a petite or small cap, or a wig with a lot of strap adjustment. An average cap will be loose.";}}
else if(inch<=21.5){{s="Petite";n="Choose petite where the listing offers it. An average cap will work with the straps pulled in.";}}
else if(inch<=22.5){{s="Average (medium)";n="The standard size. Almost every listing fits you.";}}
else if(inch<=23.5){{s="Large";n="Choose large where the listing offers it. An average cap may feel tight at the nape and push the lace back.";}}
else{{s="Large, or bigger";n="Look for listings that offer a large or custom cap. Message the seller with your measurement before you order.";}}
o.innerHTML='<div class="big">'+s+'</div><p style="margin:6px 0 0">'+(Math.round(inch*10)/10)+' in = '+(Math.round(inch*25.4)/10)+' cm. '+n+'</p>';}}
i.addEventListener("input",f);u.addEventListener("change",f);}})();
</script>"""
    b.add("/tools/cap-size", "tools/cap-size.html", "tools:cap", "Wig cap size calculator: petite, average or large",
          "Measure around your head once and see whether you need a petite, average or large wig cap, in inches or centimetres.",
          cap, [b.crumb_ld([("Tools", "/tools/"), ("Cap size", None)]), b.faq_ld(cap_faq)])

    # ---------- length ----------
    len_faq = [
        ("How is wig length measured?", "From the top of the head to the ends, with the hair pulled straight. That is why the same number looks shorter on a curly wig than on a straight one."),
        ("Why does my curly wig look shorter than the listing says?", "Curls and waves take up length. A deep wave or kinky curly wig of the same listed length ends noticeably higher than a straight one, so many buyers go one or two lengths up for curly textures."),
        ("Does a longer wig cost much more?", "Usually yes, and the jump grows with length. The price a listing opens on is its shortest option; choose your length in the listing to see the real price."),
    ]
    lengthp = f"""
<div class="wrap page">
{b.crumbs([("Tools", "/tools/"), ("Wig length", None)])}
<h1>Where will the hair fall? Wig length by height</h1>
<p class="lede prose">The same 24-inch wig ends at a different place on a short and a tall woman. Enter your height and a length to see roughly where it will fall.</p>
<div class="tool" style="max-width:760px">
<div class="row">
<div><label for="ft">Your height</label><select id="ft"></select></div>
<div><label for="ln">Wig length (inches)</label><select id="ln"></select></div>
<div><label for="tx">Texture</label><select id="tx"><option value="0">Straight</option><option value="1">Body wave</option><option value="2">Deep or water wave</option><option value="3">Kinky curly</option></select></div>
</div>
<div class="out" id="lenout" aria-live="polite"></div>
</div>
<div class="prose">
<h2>How this is worked out</h2>
<p>Lengths are measured from the top of the head with the hair pulled straight. We place the usual landmarks (chin, shoulder, collarbone, armpit, mid-back, waist, hips) at average positions for a woman of 5 ft 4 in and scale them with your height. It is an estimate: neck length, shoulders and where you part the hair all move it a little.</p>
<p>Wavy and curly hair ends higher than the listed length. We show that as a range, because how much a curl shrinks depends on the curl.</p>
{b.faq_html(len_faq)}
</div></div>
<script>
(function(){{var ft=document.getElementById("ft"),ln=document.getElementById("ln"),tx=document.getElementById("tx"),o=document.getElementById("lenout");
for(var h=58;h<=74;h++){{var op=document.createElement("option");op.value=h;op.textContent=Math.floor(h/12)+" ft "+(h%12)+" in ("+Math.round(h*2.54)+" cm)";if(h===64)op.selected=true;ft.appendChild(op);}}
[8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40].forEach(function(l){{var op=document.createElement("option");op.value=l;op.textContent=l+" in ("+Math.round(l*2.54)+" cm)";if(l===24)op.selected=true;ln.appendChild(op);}});
var M=[[9,"just below the ear"],[11,"at the chin"],[13,"at the neck"],[14.5,"at the shoulders"],[16.5,"at the collarbone"],[19,"at the armpit"],[21,"at the chest"],[24,"at the middle of the back"],[27,"at the waist"],[30,"at the hips"],[34,"below the hips"],[38,"at the top of the thighs"],[99,"at mid-thigh"]];
function where(x){{for(var i=0;i<M.length;i++)if(x<=M[i][0])return M[i][1];return M[M.length-1][1];}}
var SH=[[0,0],[1,2],[3,5],[5,9]];
function f(){{var h=+ft.value,l=+ln.value,s=SH[+tx.value],k=h/64;var a=where((l-s[0])/k),c=where((l-s[1])/k);
var t=s[1]===0?'<div class="big">'+a+'</div>':'<div class="big">'+(a===c?a:c+" to "+a)+'</div>';
o.innerHTML=t+'<p style="margin:6px 0 0">'+l+' in on '+Math.floor(h/12)+' ft '+(h%12)+' in'+(s[1]?', allowing for the texture':'')+'. Listings open on their shortest length; choose '+l+' in to see its price.</p>';}}
ft.addEventListener("change",f);ln.addEventListener("change",f);tx.addEventListener("change",f);f();}})();
</script>"""
    b.add("/tools/length", "tools/length.html", "tools:length", "Wig length by height: where will 16, 24 or 30 inches fall?",
          "Enter your height and a wig length to see where the hair ends on you, with an allowance for wavy and curly textures.",
          lengthp, [b.crumb_ld([("Tools", "/tools/"), ("Wig length", None)]), b.faq_ld(len_faq)])

    # ---------- delivered price ----------
    dp_faq = [
        ("Does this include the price of shipping?", "Enter the total you pay at checkout, shipping included. Customs value is normally the goods plus shipping."),
        ("What if the wig ships from a warehouse in my country?", "Then it is not imported when it reaches you, and none of the import charges apply. Choose 'a warehouse in my country' in the calculator."),
        ("Is this an official figure?", f"No. It applies the rules we checked on official sources on {b.CHECKED} to the price you enter. Carriers can add their own fees, and some rules change. Each country page lists the sources."),
    ]
    dp = f"""
<div class="wrap page">
{b.crumbs([("Tools", "/tools/"), ("Delivered price", None)])}
<h1>Delivered price calculator: VAT, duty and fees on a wig</h1>
<p class="lede prose">What a human hair wig from AliExpress costs once it reaches you: what is in the checkout price, and what you may be asked to pay at the door. Rules checked on official sources on {b.CHECKED}.</p>
<div class="tool" style="max-width:820px">
<div class="row">
<div><label for="dc">Delivered to</label><select id="dc">
<option value="US">United States</option><option value="GB">United Kingdom</option><option value="DE">Germany</option><option value="NL">Netherlands</option>
<option value="ES">Spain</option><option value="CH">Switzerland</option><option value="NG">Nigeria</option></select></div>
<div><label for="dv">Total at checkout, with shipping (<span id="dcur">USD</span>)</label><input id="dv" type="number" inputmode="decimal" min="1" step="0.01" value="120"></div>
<div><label for="df">Ships from</label><select id="df"><option value="cn">China</option><option value="local">A warehouse in my country</option></select></div>
</div>
<div class="row" id="vatrow"><div><label><input type="checkbox" id="dvat" checked style="width:auto;margin-right:6px">The checkout showed VAT as included</label></div></div>
<div class="out" id="dout" aria-live="polite"></div>
<p class="small muted" style="margin:10px 0 0">An estimate from published rules, not a customs decision. See the country page for every source.</p>
</div>
<div class="prose">
<h2>The rules behind it</h2>
<p>Each country has its own page with the rules, the amounts and the official source for each one:</p>
<ul>
<li><a href="/delivery/united-states">United States</a>: no duty-free allowance any more; about 12.5% on a wig made in China.</li>
<li><a href="/delivery/united-kingdom">United Kingdom</a>: VAT in the checkout price up to £135; VAT and 2% duty above it.</li>
<li><a href="/delivery/germany">Germany</a>, <a href="/delivery/netherlands">Netherlands</a>, <a href="/delivery/spain">Spain</a>: the EU €3 duty and €2 handling fee per item; VAT in the price up to €150.</li>
<li><a href="/delivery/switzerland">Switzerland</a>: no duty; no VAT on wigs up to about CHF 62.</li>
<li><a href="/delivery/nigeria">Nigeria</a>: no duty up to US$300, four times a year.</li>
</ul>
{b.faq_html(dp_faq)}
</div></div>
<script>
(function(){{
var C={{US:"USD",GB:"GBP",DE:"EUR",NL:"EUR",ES:"EUR",CH:"CHF",NG:"USD"}},P={{DE:"germany",NL:"netherlands",ES:"spain",US:"united-states",GB:"united-kingdom",CH:"switzerland",NG:"nigeria"}};
var dc=document.getElementById("dc"),dv=document.getElementById("dv"),df=document.getElementById("df"),dvat=document.getElementById("dvat"),o=document.getElementById("dout"),cur=document.getElementById("dcur"),vr=document.getElementById("vatrow");
function m(v,c){{try{{return new Intl.NumberFormat("en",{{style:"currency",currency:c}}).format(v);}}catch(e){{return c+" "+v.toFixed(2);}}}}
function li(a){{return "<ul>"+a.map(function(x){{return "<li>"+x+"</li>";}}).join("")+"</ul>";}}
function f(){{
var c=dc.value,k=C[c],v=parseFloat(dv.value)||0;cur.textContent=k;var eu=c==="DE"||c==="NL"||c==="ES";vr.style.display=eu&&v<=150?"":"none";
var more='<p style="margin:10px 0 0"><a href="/delivery/'+P[c]+'">All the rules and sources for this country</a></p>';
if(df.value==="local"){{o.innerHTML='<div class="big">'+m(v,k)+'</div><p style="margin:6px 0 0">Stock already in your country is not imported when it reaches you, so no import VAT, duty or clearance fee applies. Check that the listing really says it ships from your country.</p>'+more;return;}}
var door=0,lines=[],head="";
if(c==="US"){{var d=v*0.125;lines.push("Section 301 tariff on products of China: 12.5% = "+m(d,k)+" (since 24 July 2026).");lines.push("No US$800 duty-free allowance: suspended for all countries since 29 August 2025.");lines.push("For mail, the duty is paid by the shipper's side through CBP, not collected from you at the door. AliExpress may show it in the checkout price; we could not confirm how it does.");lines.push("State sales tax is not included here.");
head='<div class="big">about '+m(v+d,k)+'</div><p style="margin:6px 0 0">if the duty is passed on to you in full.</p>';}}
else if(c==="GB"){{if(v<=135){{lines.push("VAT (20%) is charged at checkout by the marketplace and is in the price you entered.");lines.push("No customs duty on goods up to £135.");head='<div class="big">'+m(v,k)+'</div><p style="margin:6px 0 0">Nothing more to pay at the door.</p>';}}
else{{var du=v*0.02,va=(v+du)*0.2,fee=8;door=du+va+fee;lines.push("Customs duty 2%: "+m(du,k));lines.push("Import VAT 20% on price plus duty: "+m(va,k));lines.push("Royal Mail handling fee: "+m(fee,k)+" (other couriers charge their own fee)");head='<div class="big">'+m(v+door,k)+'</div><p style="margin:6px 0 0">'+m(door,k)+' of it paid to the carrier at delivery.</p>';}}}}
else if(eu){{var rate={{DE:.19,NL:.21,ES:.21}}[c],nm={{DE:"19%",NL:"21%",ES:"21%"}}[c];
if(v<=150){{lines.push("EU duty of €3 per item and €2 handling fee per item: owed by the seller or its customs agent. They may already be in the price.");
if(dvat.checked){{lines.push("VAT ("+nm+") is in the checkout price (IOSS).");head='<div class="big">'+m(v,k)+'</div><p style="margin:6px 0 0">Normally nothing more at the door. If the seller did not pay the €3 + €2, the carrier may ask you for them.</p>';}}
else{{var va2=(v+3+2)*rate;door=va2+5;lines.push("Without VAT at checkout: import VAT "+nm+" on price + €3 + €2 = "+m(va2,k)+", plus the €3 and €2 = "+m(door,k)+", plus the carrier's clearance fee.");head='<div class="big">about '+m(v+door,k)+'</div><p style="margin:6px 0 0">plus the carrier fee, paid at delivery.</p>';}}}}
else{{var du2=v*0.022,va3=(v+du2+2)*rate,cf={{DE:7.5,NL:16,ES:32.66}}[c],cn={{DE:"Deutsche Post fee €7.50",NL:"PostNL fee about €16 plus VAT (reported, not confirmed)",ES:"Correos import declaration €26.39 + handling €6.27"}}[c];
door=du2+2+va3+cf;lines.push("Customs duty 2.2%: "+m(du2,k));lines.push("EU handling fee: €2.00");lines.push("Import VAT "+nm+" on price + duty + fee: "+m(va3,k));lines.push(cn);
head='<div class="big">about '+m(v+door,k)+'</div><p style="margin:6px 0 0">about '+m(door,k)+' of it paid at delivery. No VAT is charged at checkout above €150.</p>';}}}}
else if(c==="CH"){{var vat=v*0.081;if(vat<=5){{lines.push("Swiss VAT 8.1% = "+m(vat,k)+". Import tax up to CHF 5 is not collected.");lines.push("No customs duty: Switzerland abolished duty on industrial goods, wigs included, on 1 January 2024.");lines.push("We could not confirm whether Swiss Post still charges a clearance fee when no tax is due.");head='<div class="big">'+m(v,k)+'</div><p style="margin:6px 0 0">No VAT on a wig up to about CHF 62.</p>';}}
else{{var pf=Math.min(70,16+0.03*(v+vat));door=vat+pf;lines.push("Swiss VAT 8.1%: "+m(vat,k)+" (AliExpress is not on the Swiss list of registered platforms, so it is collected at the border).");lines.push("Swiss Post clearance fee: CHF 16 + 3% of the value = "+m(pf,k)+" (max CHF 70; CHF 1.50 less if you pay online).");lines.push("No customs duty.");head='<div class="big">'+m(v+door,k)+'</div><p style="margin:6px 0 0">'+m(door,k)+' of it paid at delivery.</p>';}}}}
else if(c==="NG"){{if(v<=300){{lines.push("No customs duty on parcels up to US$300 (from 8 September 2025), for up to 4 imports a year.");lines.push("Whether VAT (7.5%) is also waived is not stated clearly in the published rule.");head='<div class="big">'+m(v,k)+'</div><p style="margin:6px 0 0">no customs duty, if this is one of your first four imports this year.</p>';}}
else{{lines.push("Above US$300 the normal duty applies. We could not confirm the rate for wigs on an official Nigerian source. Commonly quoted: 20% duty, a 7% surcharge on the duty, 0.5% ETLS, and 7.5% VAT.");var du3=v*0.2,est=du3+du3*0.07+v*0.005+(v+du3)*0.075;head='<div class="big">about '+m(v+est,k)+'</div><p style="margin:6px 0 0">if the commonly quoted rates apply (not confirmed).</p>';}}}}
o.innerHTML=head+li(lines)+more;}}
[dc,dv,df,dvat].forEach(function(x){{x.addEventListener("input",f);x.addEventListener("change",f);}});f();}})();
</script>"""
    b.add("/tools/delivered-price", "tools/delivered-price.html", "tools:dp", "What a wig from AliExpress really costs delivered: VAT and duty calculator",
          "Import VAT, customs duty and carrier fees on a human hair wig for the US, UK, Germany, Netherlands, Spain, Switzerland and Nigeria, checked December 2026.",
          dp, [b.crumb_ld([("Tools", "/tools/"), ("Delivered price", None)]), b.faq_ld(dp_faq)])
