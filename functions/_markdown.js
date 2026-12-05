// Markdown for agents (2026-11-12). An agent that sends `Accept: text/markdown` gets the page's
// readable content as Markdown instead of ~100 KB of HTML, CSS and scripts. Browsers never send
// text/markdown, so nothing changes for people. Cloudflare sells this as a Pro-plan toggle
// ("Markdown for Agents"); this is the same idea done in the Pages middleware, without the plan.
//
// Regex-based on purpose: Pages Functions have no DOM, and the site's HTML is our own and
// regular enough. It keeps headings, paragraphs, lists, links, tables and image alt text, and
// drops scripts, styles, navigation, forms and footers.

const ENT = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", "#39": "'", hellip: "…",
  mdash: "—", ndash: "–", rsquo: "’", lsquo: "‘", rdquo: "”", ldquo: "“", times: "×", shekel: "₪" };

function decode(s) {
  return s.replace(/&(#x[0-9a-f]+|#\d+|[a-z0-9]+);/gi, (m, e) => {
    if (e[0] === "#") {
      const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      try { return String.fromCodePoint(n); } catch (_) { return m; }
    }
    return ENT[e.toLowerCase()] ?? m;
  });
}

function attr(tag, name) {
  const m = tag.match(new RegExp("\\s" + name + "\\s*=\\s*(\"([^\"]*)\"|'([^']*)')", "i"));
  return m ? decode(m[2] ?? m[3] ?? "") : "";
}

function abs(href, base) {
  try { return new URL(href, base).toString(); } catch (_) { return href; }
}

function inline(s) {
  return decode(s.replace(/<[^>]+>/g, "")).replace(/\s+/g, " ").trim();
}

export function htmlToMarkdown(html, pageUrl) {
  const title = inline((html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "");
  const descTag = (html.match(/<meta[^>]+name=["']description["'][^>]*>/i) || [])[0] || "";
  const desc = attr(descTag, "content");
  const canonTag = (html.match(/<link[^>]+rel=["']canonical["'][^>]*>/i) || [])[0] || "";
  const canonical = attr(canonTag, "href") || pageUrl;

  // Prefer <main>/<article> only when it really is the page: the homepage has a small
  // <article> that is just a sample product card.
  const whole = (html.match(/<body[^>]*>[\s\S]*<\/body>/i) || [html])[0];
  const size = s => s.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, "").replace(/<[^>]+>/g, "").replace(/\s+/g, "").length;
  const wholeSize = size(whole) || 1;
  let body = whole;
  for (const re of [/<main[\s\S]*<\/main>/i, /<article[\s\S]*<\/article>/i]) {
    const m = whole.match(re);
    if (m && size(m[0]) >= 0.4 * wholeSize) { body = m[0]; break; }
  }

  body = body
    .replace(/<!--[\s\S]*?-->/g, "")
    .replace(/<(script|style|noscript|svg|template|iframe|form|select|button|nav|footer|dialog)\b[\s\S]*?<\/\1>/gi, "")
    .replace(/<(input|meta|link)\b[^>]*>/gi, "");

  // tables → pipe tables (header separator after the first row)
  body = body.replace(/<table\b[\s\S]*?<\/table>/gi, (t) => {
    const rows = [...t.matchAll(/<tr\b[\s\S]*?<\/tr>/gi)].map(r =>
      [...r[0].matchAll(/<t[hd]\b[^>]*>([\s\S]*?)<\/t[hd]>/gi)].map(c => inline(c[1]).replace(/\|/g, "\\|")));
    if (!rows.length) return "";
    const w = Math.max(...rows.map(r => r.length));
    const line = r => "| " + Array.from({ length: w }, (_, i) => r[i] || "").join(" | ") + " |";
    return "\n\n" + [line(rows[0]), "|" + " --- |".repeat(w), ...rows.slice(1).map(line)].join("\n") + "\n\n";
  });

  body = body
    .replace(/<img\b[^>]*>/gi, (t) => { const a = attr(t, "alt"); return a ? " ![" + a + "](" + abs(attr(t, "src"), pageUrl) + ") " : ""; })
    .replace(/<a\b([^>]*)>([\s\S]*?)<\/a>/gi, (m, a, t) => {
      const text = inline(t); const href = attr("<a" + a + ">", "href");
      if (!text) return "";
      if (!href || href.startsWith("#") || href.startsWith("javascript:")) return text;
      return "[" + text + "](" + abs(href, pageUrl) + ")";
    })
    .replace(/<h([1-6])\b[^>]*>([\s\S]*?)<\/h\1>/gi, (m, n, t) => { const x = inline(t); return x ? "\n\n" + "#".repeat(+n) + " " + x + "\n\n" : ""; })
    .replace(/<li\b[^>]*>/gi, "\n- ")
    .replace(/<(strong|b)\b[^>]*>([\s\S]*?)<\/\1>/gi, (m, _t, t) => { const x = inline(t); return x ? "**" + x + "**" : ""; })
    .replace(/<br\s*\/?>/gi, "\n")
    .replace(/<\/(span|label|time|small|em|i)>/gi, " ")
    .replace(/<\/?(p|div|section|ul|ol|header|aside|figure|figcaption|details|summary|blockquote|dl|dt|dd)\b[^>]*>/gi, "\n\n")
    .replace(/<[^>]+>/g, "");

  body = decode(body)
    .split("\n").map(l => l.replace(/[ \t\u00a0]+/g, " ").trim()).join("\n")
    .replace(/\n- \n/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();

  let out = "# " + (title || canonical) + "\n\n";
  if (desc) out += "> " + desc + "\n\n";
  out += "Source: " + canonical + "\n\n";
  // the first heading usually repeats the title
  out += body.replace(/^#\s+.+\n+/, (h) => (inline(h.slice(1)) === title ? "" : h));
  return out + "\n";
}
