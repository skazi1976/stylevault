// StyleVault home page, server-rendered results (2026-12-05).
//
// Why: the wig results used to be drawn only by /js/site.js in the browser. AI crawlers and answer engines
// (ChatGPT search / OAI-SearchBot, Bingbot, PerplexityBot...) mostly read the raw HTML, so they saw
// "Loading listings..." and no wigs at all. This function takes the static index.html and writes the same
// cards into it before it is sent: names, prices, ratings, order counts and links, plus an ItemList in JSON-LD.
// site.js sees data-ssr-q on the grid and does not fetch the same search a second time.
//
// Links come from /search?acct=sv on ae-hair-search = the second affiliate account (tracking id "stylevault").
// If the search is slow or fails, the static page goes out unchanged and the browser fills it as before.

const API = "https://ae-hair-search.ohadf1976.workers.dev";
const DEFAULT_Q = "glueless human hair wig";
const TIMEOUT_MS = 4500;

function esc(t) {
  return String(t == null ? "" : t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
function money(v, cur) {
  const n = Number(v);
  if (!(n > 0)) return "";
  try { return new Intl.NumberFormat("en-US", { style: "currency", currency: cur || "USD" }).format(n); }
  catch (e) { return (cur || "USD") + " " + n.toFixed(2); }
}
function count(v) {
  const n = parseInt(String(v || "").replace(/\D/g, ""), 10);
  return n > 0 ? n.toLocaleString("en-US") : "";
}
// same markup as card() in site.js
function card(p, cur) {
  const meta = [];
  if (p.rating) meta.push("★ " + esc(p.rating));
  if (count(p.sold)) meta.push(count(p.sold) + " orders");
  const off = /^\d{1,2}%$/.test(String(p.discount || "")) && parseInt(p.discount, 10) >= 5 ? '<span class="off">-' + esc(p.discount) + "</span>" : "";
  return '<a class="card" href="' + esc(p.affiliate_url) + '" target="_blank" rel="noopener nofollow sponsored" data-pid="' + esc(p.id) + '" data-t="' + esc(String(p.title).slice(0, 70)) + '">'
    + '<div class="img"><img src="' + esc(p.image) + '" alt="' + esc(String(p.title).slice(0, 140)) + '" loading="lazy" width="350" height="350">' + off + "</div>"
    + '<div class="body"><h3>' + esc(p.title) + "</h3>"
    + (meta.length ? '<div class="meta">' + meta.join(" · ") + "</div>" : "")
    + '<div class="price"><small>from</small>' + money(p.price, cur) + "</div>"
    + '<div class="note">Shortest length. Longer hair, a bigger lace and higher density cost more.</div>'
    + '<div class="go">See the price for your length →</div></div></a>';
}

export async function onRequestGet({ request, next }) {
  const page = await next();
  const type = page.headers.get("content-type") || "";
  if (page.status !== 200 || !type.includes("text/html")) return page;

  const url = new URL(request.url);
  const asked = (url.searchParams.get("q") || "").replace(/\s+/g, " ").trim().slice(0, 80);
  const q = asked || DEFAULT_Q;
  const term = /\bwig|\bunit\b|\bbob\b|\bfrontal|\bclosure/i.test(q) ? q : q + " wig";
  const cc = (request.cf && request.cf.country) || "";

  let d = null;
  try {
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), TIMEOUT_MS);
    const r = await fetch(API + "/search?acct=sv&q=" + encodeURIComponent(term) + (cc ? "&country=" + encodeURIComponent(cc) : ""), { signal: ctl.signal });
    clearTimeout(timer);
    if (r.ok) d = await r.json();
  } catch (e) { d = null; }
  const ps = ((d && d.products) || []).filter((p) => p && p.title && p.image && p.affiliate_url && Number(p.price) > 0);
  if (!ps.length) return page;

  const cur = d.currency || "USD";
  const where = d.country ? " for delivery to " + d.country : "";
  const status = ps.length + " listings, prices in " + cur + where + ". Read live from AliExpress.";
  const head = asked ? "Wigs for “" + asked + "”" : "Popular right now: glueless human hair wigs";
  const cards = ps.map((p) => card(p, cur)).join("");
  const low = Math.min(...ps.map((p) => Number(p.price)));
  const ld = {
    "@context": "https://schema.org", "@type": "ItemList",
    name: asked ? "Human hair wigs on AliExpress: " + asked : "Popular glueless human hair wigs on AliExpress",
    numberOfItems: ps.length,
    itemListElement: ps.map((p, i) => ({
      "@type": "ListItem", position: i + 1,
      item: {
        "@type": "Product", name: String(p.title).slice(0, 150), image: p.image,
        offers: { "@type": "Offer", price: Number(p.price).toFixed(2), priceCurrency: cur, url: p.affiliate_url, availability: "https://schema.org/InStock" },
      },
    })),
  };

  let rw = new HTMLRewriter()
    .on("#grid", { element(e) { e.setAttribute("data-ssr-q", q); e.setInnerContent(cards, { html: true }); } })
    .on("#status", { element(e) { e.setInnerContent(status); } })
    .on("#results-title", { element(e) { e.setInnerContent(head); } })
    .on("head", { element(e) { e.append('<script type="application/ld+json">' + JSON.stringify(ld).replace(/</g, "\\u003c") + "</script>", { html: true }); } });
  if (asked) {
    const title = asked + " wigs: " + ps.length + " AliExpress listings from " + money(low, cur) + " | StyleVault";
    const desc = ps.length + " human hair wig listings for “" + asked + "” on AliExpress, with prices in " + cur + where + ", ratings and order counts. Prices are for the shortest length.";
    rw = rw
      .on("title", { element(e) { e.setInnerContent(title); } })
      .on('meta[name="description"]', { element(e) { e.setAttribute("content", desc); } })
      .on('meta[property="og:title"]', { element(e) { e.setAttribute("content", title); } })
      .on("#q", { element(e) { e.setAttribute("value", asked); } });
  }
  const out = rw.transform(page);
  const h = new Headers(out.headers);
  h.set("Cache-Control", "private, max-age=0, must-revalidate");   // prices and links follow the visitor's country
  h.set("Vary", "Accept-Encoding");
  h.set("X-SV-SSR", String(ps.length));
  return new Response(out.body, { status: 200, headers: h });
}
