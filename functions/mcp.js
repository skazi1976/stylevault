// StyleVault MCP server (Streamable HTTP, stateless JSON responses), 2026-12-05.
//
// Lets AI assistants (Claude, ChatGPT, Cursor, ...) do what stylevaultdeals.com does: find human hair wigs on
// AliExpress with prices for the shopper's country, and read the site's guides (lace, density, cap size, length,
// delivered price, hair loss from chemotherapy and alopecia, who pays for a wig in 13 countries, 6 languages).
//
// Links: ae-hair-search /api/wigs?acct=sv = the SECOND affiliate account only (tracking id "stylevault"). A listing
// without a second-account link points at the StyleVault search page, never at a main-account link.
//
// Protocol: JSON-RPC 2.0 over POST. No server-initiated messages, so GET is not an SSE stream: a browser gets a
// short HTML description, an SSE client gets 405 (allowed by the spec). Same shape as onefindme.com/mcp.

import GUIDES from "./_guides.js";
import { htmlToMarkdown } from "./_markdown.js";

const SITE = "https://stylevaultdeals.com";
const WIGS_URL = "https://ae-hair-search.ohadf1976.workers.dev/api/wigs";
const VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const SERVER_INFO = { name: "stylevault", title: "StyleVault: human hair wig finder", version: "1.0.0",
                      websiteUrl: SITE + "/",
                      icons: [{ src: SITE + "/img/mark-512.png", mimeType: "image/png", sizes: ["512x512"] }] };

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept, Authorization, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID",
  "Access-Control-Expose-Headers": "Mcp-Session-Id, Mcp-Protocol-Version",
};
const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json", ...CORS } });

// Adult products never come back through the AI door (directories require under-18 suitability).
const ADULT = /sex ?toy|sex doll|sexy|erotic|porn|dildo|vibrator|fetish|bdsm|bondage|lingerie|g-?string|crotchless|adult toy|condom|orgasm|strap-?on|sexspielzeug|erotik|jouet sexuel|juguete sexual|érotique/i;

// Which AI app is calling (from the User-Agent): a short tag, never the raw UA.
const CLIENTS = [["claude", "claude"], ["anthropic", "claude"], ["chatgpt", "chatgpt"], ["openai", "chatgpt"],
  ["cursor", "cursor"], ["windsurf", "windsurf"], ["cline", "cline"], ["copilot", "copilot"], ["vscode", "vscode"],
  ["gemini", "gemini"], ["google", "google"], ["perplexity", "perplex"], ["mistral", "mistral"], ["smithery", "smithery"],
  ["glama", "glama"], ["n8n", "n8n"], ["zapier", "zapier"], ["python", "python"], ["node", "node"], ["curl", "curl"],
  ["mozilla", "browser"]];
// 2026-12-05: guide calls are logged on the hair worker's /track so they show in the StyleVault section of its
// dashboard (search_wigs is logged by /api/wigs itself as type "api", title "sv:sv<client>"). Fire-and-forget.
const TRACK_URL = "https://ae-hair-search.ohadf1976.workers.dev/track";
function logCall(ctx, tool, client, q) {
  const p = fetch(TRACK_URL, { method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ type: "mcp", title: "sv:" + tool + ":" + client, q: String(q || "").slice(0, 80) }) }).catch(() => {});
  if (ctx && ctx.wait) ctx.wait(p);
}

function clientTag(request) {
  const ua = String(request.headers.get("User-Agent") || "").toLowerCase();
  const hit = CLIENTS.find(([k]) => ua.includes(k));
  return (hit ? hit[1] : (ua.split(/[\/\s;(]/)[0] || "unknown")).replace(/[^a-z0-9]/g, "").slice(0, 10);
}

// ---------- search_wigs ----------
const WIGS_TOOL = {
  name: "search_wigs",
  title: "Search human hair wigs",
  description:
    "Search AliExpress for human hair wigs, toppers, closures and men's hair systems with StyleVault's wig finder: " +
    "human hair listings first, synthetic left out unless the query says synthetic. Write the query the way sellers " +
    "do: texture (bone straight, body wave, deep wave, water wave, kinky curly), length in inches, lace (13x4, 13x6, " +
    "5x5, 4x4, 360, glueless), colour code (1B, 613, 99J, P4/27) and density (150, 180, 200). English, Spanish, " +
    "Portuguese and French queries are understood. Returns listings with the starting price in the delivery " +
    "country's currency, orders, positive feedback and a link, the date the prices were read, and a link to all " +
    "results on stylevaultdeals.com. Starting price = the shortest length and smallest lace option of a listing. " +
    "Links are affiliate links (StyleVault may earn a commission; the price is the same for the buyer).",
  inputSchema: {
    type: "object",
    properties: {
      query: { type: "string", description: "The wig or hair piece in seller terms, e.g. \"24 inch body wave 13x6 lace front wig\", \"glueless bob wig 1B\" or \"wig for chemo patients\"." },
      country: { type: "string", description: "ISO 3166-1 alpha-2 code of the delivery country, e.g. US, GB, DE, FR, NG, BR. Default US." },
      max_results: { type: "integer", minimum: 1, maximum: 12, description: "How many listings to return (1-12). Default 6." },
    },
    required: ["query"],
  },
  annotations: { title: "Search human hair wigs", readOnlyHint: true, destructiveHint: false, openWorldHint: true, idempotentHint: true },
};

async function searchWigs(args, client) {
  const query = String(args.query || "").trim().slice(0, 120);
  if (!query) throw new Error("query is required");
  if (ADULT.test(query)) return { query, products: [], note: "This search is not available through StyleVault." };
  const country = /^[A-Za-z]{2}$/.test(args.country || "") ? args.country.toUpperCase() : "US";
  const n = Math.max(1, Math.min(12, parseInt(args.max_results || 6, 10) || 6));
  // src = "sv" + the client's name: utm_source on the all-results link + logged by the wig engine ("sv:svclaude")
  const src = ("sv" + client).replace(/[^a-z0-9]/g, "").slice(0, 10);
  const r = await fetch(WIGS_URL + "?" + new URLSearchParams({ q: query, country, max: String(Math.min(12, n + 2)), src, acct: "sv" }),
    { headers: { "User-Agent": "StyleVault-MCP/1.0" }, signal: AbortSignal.timeout(25000) });
  if (!r.ok) throw new Error("wig search returned " + r.status);
  const d = await r.json();
  // only second-account links or StyleVault's own pages: anything else is dropped, never passed on
  const okUrl = (u) => /^https:\/\/s\.click\.aliexpress\.com\//.test(u) || u.startsWith(SITE + "/");
  const seen = new Set();   // the same listing can come back twice (one per lace option): keep the first
  const products = (d.products || []).filter((x) => x && x.url && okUrl(x.url) && !ADULT.test(x.title || "") &&
    (x.url.startsWith(SITE) || !seen.has(x.url)) && seen.add(x.url)).slice(0, n);
  const all = d.all_results && d.all_results.startsWith(SITE + "/") ? d.all_results
    : SITE + "/?q=" + encodeURIComponent(query).replace(/%20/g, "+") + "&utm_source=" + src + "&utm_medium=assistant";
  return { query, country: d.country || country, currency: d.currency || null, checked: d.checked || null,
           prices_for_other_country: d.prices_for_other_country || undefined, products, all_results: all,
           note: "Prices are starting prices on AliExpress on the date in 'checked' and change often; the final price depends on the length and options chosen. Links are affiliate links: StyleVault may earn a commission at no extra cost to the buyer." };
}

function wigsText(r) {
  if (!r.products.length) return (r.note && !r.all_results ? r.note : `No wig listings found for "${r.query}" (delivery to ${r.country}). Try fewer words.`) +
    (r.all_results ? `\nSearch page: ${r.all_results}` : "");
  const lines = r.products.map((x, i) => `${i + 1}. ${x.title}\n   from ${x.price} ${x.currency || r.currency}` +
    `${x.orders ? " · " + Number(x.orders).toLocaleString("en-US") + " orders" : ""}` +
    `${x.positive_feedback ? " · " + x.positive_feedback + " positive feedback" : ""}\n   ${x.url}`);
  return `Wig listings for "${r.query}" (delivery to ${r.country}, prices in ${r.currency}, checked ${r.checked}). ` +
    `Prices are starting prices: the final price depends on the length and options chosen.\n\n` + lines.join("\n") +
    (r.prices_for_other_country ? `\n\nNo listings were priced for ${r.country}; these prices are for another country.` : "") +
    `\n\nAll results: ${r.all_results}\nLinks are affiliate links via StyleVault.`;
}

// ---------- search_guides / get_guide ----------
const GUIDES_TOOL = {
  name: "search_guides",
  title: "Search StyleVault wig guides",
  description:
    "Search StyleVault's guides (about 60 pages in English, German, French, Spanish, Portuguese and Dutch): reading " +
    "an AliExpress wig listing, lace types, density, cap size and length by height, what a wig costs delivered with " +
    "VAT and duty by country, prices by style and length, choosing a wig during chemotherapy, wigs for alopecia, and " +
    "whether insurance or the health service pays for a wig in the US, UK, Germany, Austria, Switzerland, France, " +
    "Belgium, the Netherlands, Spain, Mexico and Brazil. Returns title, URL, language, summary, sections and the " +
    "questions each page answers. Use get_guide to read one. The hair loss pages are general information, not medical advice.",
  inputSchema: {
    type: "object",
    properties: {
      query: { type: "string", description: "Topic in any of the six languages, e.g. \"does medicare pay for a wig\", \"NHS wig cost\", \"Perücke Krankenkasse\", \"perruque chimiothérapie remboursement\", \"13x4 vs 13x6\"." },
      language: { type: "string", description: "Prefer guides in this language (en, de, fr, es, pt, nl). Default: any, English first." },
      max_results: { type: "integer", minimum: 1, maximum: 10, description: "How many guides to return (1-10). Default 5." },
    },
    required: ["query"],
  },
  annotations: { title: "Search StyleVault wig guides", readOnlyHint: true, destructiveHint: false, openWorldHint: false, idempotentHint: true },
};

const GET_GUIDE_TOOL = {
  name: "get_guide",
  title: "Read a StyleVault guide",
  description: "Return the readable text of one StyleVault guide as Markdown (headings, tables, FAQ, sources, links), " +
    "by the URL returned by search_guides.",
  inputSchema: {
    type: "object",
    properties: {
      url: { type: "string", description: "Guide URL from search_guides, e.g. https://stylevaultdeals.com/hair-loss/nhs-wig-uk" },
      max_chars: { type: "integer", minimum: 2000, maximum: 30000, description: "Maximum length of the returned text. Default 12000." },
    },
    required: ["url"],
  },
  annotations: { title: "Read a StyleVault guide", readOnlyHint: true, destructiveHint: false, openWorldHint: false, idempotentHint: true },
};

const STOP = new Set(["the", "a", "an", "for", "to", "of", "and", "or", "in", "on", "with", "is", "are", "what", "which",
  "how", "best", "my", "i", "do", "does", "should", "can", "vs", "versus", "buy", "guide", "le", "la", "les", "de", "des",
  "du", "et", "un", "une", "el", "los", "las", "y", "o", "en", "por", "para", "que", "der", "die", "das", "und", "oder",
  "ein", "eine", "os", "as", "um", "uma", "do", "da", "het", "een", "van", "voor", "wat", "aliexpress", "wig", "wigs"]);
const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
const words = (s) => norm(s).split(/[^\p{L}\p{N}]+/u).filter((w) => w && (w.length > 1 || /\d/.test(w)));
const slug = (u) => String(u || "").replace(/^\/+|\/+$/g, "").replace(/\.html$/, "");
let IDX = null;
function index() {
  if (!IDX) IDX = GUIDES.map((g) => ({ g, t: new Set(words(g.t)), h: new Set(words(g.h)), q: new Set(words(g.q)),
                                       d: new Set(words(g.d)), u: new Set(words(g.u)) }));
  return IDX;
}
function hit(set, w) {
  if (set.has(w)) return 1;
  if (w.length >= 4) for (const x of set) if (x.length >= 4 && (x.startsWith(w) || w.startsWith(x))) return 0.7;
  return 0;
}
const pageUrl = (g) => SITE + g.u;

function searchGuides({ query, language, max_results } = {}) {
  const q = String(query || "").trim().slice(0, 200);
  if (!q) throw new Error("query is required");
  const want = ["en", "de", "fr", "es", "pt", "nl"].includes(String(language || "").toLowerCase().slice(0, 2)) ? String(language).toLowerCase().slice(0, 2) : "";
  const n = Math.min(Math.max(parseInt(max_results, 10) || 5, 1), 10);
  const terms = words(q).filter((w) => !STOP.has(w));
  const qs = terms.length ? terms : words(q);
  const scored = [];
  for (const e of index()) {
    let s = 0, matched = 0;
    for (const w of qs) {
      const m = 4 * hit(e.t, w) + 2 * hit(e.u, w) + 2 * hit(e.h, w) + 2 * hit(e.q, w) + 1.5 * hit(e.d, w);
      if (m > 0) { s += m; matched++; }
    }
    if (!matched) continue;
    s *= matched / qs.length;                        // pages matching every word rank first
    if (want && e.g.l === want) s *= 1.6;
    else if (want) s *= 0.5;                         // other language: weak fallback only
    else if (e.g.l === "en") s *= 1.15;
    scored.push([s, e.g]);
  }
  scored.sort((a, b) => b[0] - a[0]);
  const results = scored.slice(0, n).map(([s, g]) => ({ title: g.t, url: pageUrl(g), language: g.l, description: g.d,
    sections: g.h ? g.h.split(" | ").slice(0, 10) : [], questions: g.q ? g.q.split(" | ").slice(0, 8) : [], score: Math.round(s * 10) / 10 }));
  return { query: q, language: want || null, count: results.length, results,
           note: "Guides by StyleVault (stylevaultdeals.com). Hair loss pages are general information, not medical advice; each cites its official sources." };
}

function guidesText(r) {
  if (!r.results.length) return `No StyleVault guide matches "${r.query}". Try other words, or search listings with search_wigs.`;
  return [`StyleVault guides for "${r.query}":`, ""].concat(r.results.map((x, i) =>
    `${i + 1}. ${x.title} (${x.language})\n   ${x.url}\n   ${x.description}`)).join("\n") + "\n\n" + r.note;
}

function findGuide(ref) {
  let p = String(ref || "").trim();
  if (!p) return null;
  try { if (/^https?:/i.test(p)) { const u = new URL(p); if (!/(^|\.)stylevaultdeals\.com$/.test(u.hostname)) return null; p = u.pathname; } } catch (_) { return null; }
  const s = slug(p);
  return GUIDES.find((g) => slug(g.u) === s) || GUIDES.find((g) => slug(g.u).endsWith("/" + s)) || null;
}

async function getGuide({ url: ref, max_chars } = {}, env, origin) {
  const g = findGuide(ref);
  if (!g) throw new Error("Unknown guide. Pass a URL returned by search_guides (stylevaultdeals.com pages only).");
  const limit = Math.min(Math.max(parseInt(max_chars, 10) || 12000, 2000), 30000);
  const page = new URL(g.u, origin).toString();
  const get = (u) => (env && env.ASSETS ? env.ASSETS.fetch(new Request(u)) : fetch(u));
  let res = await get(page);
  if (res.status >= 300 && res.status < 400 && res.headers.get("Location"))
    res = await get(new URL(res.headers.get("Location"), page).toString());
  if (!res.ok) throw new Error("Guide page unavailable (" + res.status + ")");
  let md = htmlToMarkdown(await res.text(), pageUrl(g));
  const cut = md.length > limit;
  if (cut) md = md.slice(0, limit).replace(/\n[^\n]*$/, "") + `\n\n[...truncated. Full guide: ${pageUrl(g)}]`;
  return { title: g.t, url: pageUrl(g), language: g.l, truncated: cut, markdown: md };
}

// ---------- prompts (user-picked starters, not instructions to the model) ----------
const PROMPTS = [
  { name: "find_wig", title: "Find a human hair wig",
    description: "Describe the wig you want and get the best few listings priced for your country.",
    arguments: [{ name: "wig", description: "Texture, length, lace, colour, e.g. \"24 inch body wave glueless\"", required: true },
                { name: "country", description: "Delivery country, e.g. US, GB, DE", required: false },
                { name: "budget", description: "Most you want to spend, e.g. 120 USD", required: false }],
    text: (a) => `Find a ${a.wig} human hair wig with StyleVault` + (a.country ? ` for delivery to ${a.country}` : "") +
      (a.budget ? `, at most ${a.budget}` : "") + `. Compare the results by price, orders and feedback, and show me the best three with their links.` },
  { name: "wig_for_hair_loss", title: "Wig for chemotherapy or alopecia",
    description: "Practical help choosing a wig for hair loss, and whether insurance or the health service pays, for your country.",
    arguments: [{ name: "situation", description: "e.g. \"starting chemo next month\" or \"alopecia universalis\"", required: true },
                { name: "country", description: "Where you live, e.g. US, GB, DE, FR, NL, BR", required: false }],
    text: (a) => `I need a wig: ${a.situation}.` + (a.country ? ` I live in ${a.country}.` : "") +
      ` Use StyleVault's guides to tell me what to look for, when to buy, and whether my insurance or health service pays for it, with the sources.` },
];

async function handle(msg, client, ctx) {
  const { id, method, params } = msg || {};
  const isNote = id === undefined || id === null;
  const ok = (result) => ({ jsonrpc: "2.0", id, result });
  const err = (code, message) => ({ jsonrpc: "2.0", id: isNote ? null : id, error: { code, message } });
  if (!msg || msg.jsonrpc !== "2.0" || typeof method !== "string") return err(-32600, "Invalid Request");
  if (method.startsWith("notifications/")) return null;
  switch (method) {
    case "initialize": {
      const want = params && params.protocolVersion;
      return ok({
        protocolVersion: VERSIONS.includes(want) ? want : VERSIONS[0],
        capabilities: { tools: { listChanged: false }, prompts: { listChanged: false } },
        serverInfo: SERVER_INFO,
        // descriptive only, no behavioural instructions to the model (directory policy)
        instructions: "StyleVault finds human hair wigs on AliExpress. search_wigs takes the wig in seller terms " +
          "(texture, length, lace, colour, density) and a delivery country, and returns listings with starting prices " +
          "in that country's currency, orders, feedback and an affiliate link. search_guides and get_guide search and " +
          "return StyleVault's guides in six languages: wig listings, lace, density, cap size, length, delivered price " +
          "with VAT and duty, chemotherapy and alopecia, and who pays for a wig in 13 countries.",
      });
    }
    case "ping": return ok({});
    case "tools/list": return ok({ tools: [WIGS_TOOL, GUIDES_TOOL, GET_GUIDE_TOOL] });
    case "tools/call": {
      const name = params && params.name;
      const a = (params && params.arguments) || {};
      try {
        if (name === WIGS_TOOL.name) {
          const r = await searchWigs(a, client);
          return ok({ content: [{ type: "text", text: wigsText(r) }], structuredContent: r, isError: false });
        }
        if (name === GUIDES_TOOL.name) {
          const r = searchGuides(a);
          logCall(ctx, "guides", client, r.query + (r.language ? " [" + r.language + "]" : ""));
          return ok({ content: [{ type: "text", text: guidesText(r) }], structuredContent: r, isError: false });
        }
        if (name === GET_GUIDE_TOOL.name) {
          const g = await getGuide(a, ctx.env, ctx.origin);
          logCall(ctx, "read", client, String(g.url || a.url || "").replace(/^https?:\/\/[^/]+/, ""));
          return ok({ content: [{ type: "text", text: g.markdown }], structuredContent: g, isError: false });
        }
      } catch (e) {
        return ok({ content: [{ type: "text", text: "Failed: " + (e && e.message || e) }], isError: true });
      }
      return err(-32602, "Unknown tool: " + name);
    }
    case "resources/list": return ok({ resources: [] });
    case "prompts/list":
      return ok({ prompts: PROMPTS.map(({ name, title, description, arguments: x }) => ({ name, title, description, arguments: x })) });
    case "prompts/get": {
      const p = PROMPTS.find((x) => params && x.name === params.name);
      if (!p) return err(-32602, "Unknown prompt: " + (params && params.name));
      const a = (params && params.arguments) || {};
      const missing = p.arguments.filter((x) => x.required && !String(a[x.name] || "").trim()).map((x) => x.name);
      if (missing.length) return err(-32602, "Missing argument: " + missing.join(", "));
      const clean = {};
      for (const x of p.arguments) if (a[x.name] != null) clean[x.name] = String(a[x.name]).slice(0, 200);
      return ok({ description: p.description, messages: [{ role: "user", content: { type: "text", text: p.text(clean) } }] });
    }
    default: return isNote ? null : err(-32601, "Method not found: " + method);
  }
}

const INFO_HTML = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>StyleVault MCP server</title><meta name="description" content="Connect AI assistants to StyleVault's human hair wig finder and wig guides through MCP.">
<meta name="robots" content="index,follow"><link rel="canonical" href="${SITE}/mcp"><link rel="icon" href="/favicon.svg">
<style>body{font:16px/1.6 system-ui,sans-serif;max-width:680px;margin:40px auto;padding:0 16px;color:#1d1a17;background:#fff}code,pre{background:#f3f1ee;border-radius:6px}pre{padding:12px;overflow-x:auto}code{padding:1px 5px}a{color:#7a4b2a}</style></head><body>
<h1>StyleVault MCP server</h1>
<p>An <a href="https://modelcontextprotocol.io/">MCP</a> server that lets AI assistants use StyleVault: find human hair wigs on AliExpress with starting prices for the shopper's country, and read StyleVault's wig guides in English, German, French, Spanish, Portuguese and Dutch, including wigs during chemotherapy, wigs for alopecia and who pays for a wig in 13 countries.</p>
<p><b>Endpoint (Streamable HTTP):</b> <code>${SITE}/mcp</code><br><b>Tools:</b> <code>search_wigs(query, country, max_results)</code>, <code>search_guides(query, language, max_results)</code>, <code>get_guide(url)</code><br><b>Auth:</b> none.</p>
<p>Add it to a client that supports remote MCP servers, for example:</p>
<pre>{ "mcpServers": { "stylevault": { "type": "http", "url": "${SITE}/mcp" } } }</pre>
<p>Listing links are affiliate links (StyleVault may earn a commission at no extra cost to the buyer). Hair loss guides are general information, not medical advice. Website: <a href="${SITE}/">stylevaultdeals.com</a></p>
<p><b>Listed in:</b> <a href="https://registry.modelcontextprotocol.io/v0/servers?search=com.stylevaultdeals/wigs">Official MCP Registry</a> (<code>com.stylevaultdeals/wigs</code>) · <a href="https://glama.ai/mcp/connectors/com.stylevaultdeals/wigs">Glama</a> · <a href="https://github.com/skazi1976/stylevault-plugin">GitHub (plugin and install guide)</a></p>
</body></html>`;

export async function onRequest(context) {
  const { request } = context;
  if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
  if (request.method === "GET" || request.method === "HEAD") {
    const accept = request.headers.get("Accept") || "";
    if (accept.includes("text/event-stream") && !accept.includes("text/html"))
      return new Response("This server does not offer an SSE stream; use POST.", { status: 405, headers: { Allow: "POST, OPTIONS", ...CORS } });
    return new Response(request.method === "HEAD" ? null : INFO_HTML,
                        { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "public, max-age=3600", ...CORS } });
  }
  if (request.method !== "POST") return new Response(null, { status: 405, headers: { Allow: "POST, OPTIONS", ...CORS } });
  let body;
  try { body = await request.json(); } catch (e) {
    return json({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }, 400);
  }
  const client = clientTag(request);
  const ctx = { env: context.env, origin: new URL(request.url).origin, wait: (p) => context.waitUntil(p) };
  if (Array.isArray(body)) {
    const out = (await Promise.all(body.map((m) => handle(m, client, ctx)))).filter(Boolean);
    return out.length ? json(out) : new Response(null, { status: 202, headers: CORS });
  }
  const res = await handle(body, client, ctx);
  if (!res) return new Response(null, { status: 202, headers: CORS });
  return json(res);
}
