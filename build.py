#!/usr/bin/env python3
"""Static site builder: data.csv -> ./dist (Python standard library only)."""
import csv, datetime, html, json, math, os

BASE_URL = "https://global-term-health-insurance-hub.onrender.com"  # locked
B = BASE_URL.rstrip("/")
OUT, SRC = "dist", "data.csv"
TODAY = datetime.date.today().isoformat()
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SITE = "Term & Health Insurance Hub"
VERIFY = '<meta name="google-site-verification" content="bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4" />'
NETWORK = ["nayagarh-fast-leads-hub", "daspalla-fast-leads-hub", "global-rto-onroad-tax-hub",
           "global-land-construction-hub", "global-debt-credit-settlement-hub", "global-salary-tax-hub"]
DEFAULT_CFG = {"brand": SITE, "primaryLink": "https://www.policybazaar.com/", "secondaryLink": "https://joinditto.in/",
               "whatsapp": "919827060887", "promo": "VIP2026INSURE", "adHtml": ""}
# Edit these if your CSV headers differ. First match wins.
ALIASES = {
    "title": ("title", "keyword", "page_title"), "slug": ("slug", "url_slug"),
    "city": ("city", "location"), "category": ("category", "insurance_type", "plan_type"),
    "insurer": ("insurer", "company", "provider"), "cover": ("cover_amount", "sum_insured"),
    "age": ("applicant_age", "age"), "premium": ("est_monthly_premium", "monthly_premium"),
    "csr": ("claim_settlement_ratio", "claim_ratio", "csr"),
}
esc = html.escape

CSS = """:root{--bg:#f5f8f7;--fg:#10231f;--card:#fff;--ac:#00695c;--line:#c9d8d4}
:root[data-theme=dark]{--bg:#0e1917;--fg:#e4f0ed;--card:#172624;--ac:#5fd3bf;--line:#2d423e}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,sans-serif}
main,header,footer,.bar{max-width:760px;margin:auto;padding:12px 16px}a{color:var(--ac)}
.bar{border-bottom:2px solid var(--ac)}section{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px;margin:16px 0}
label{display:block;margin:10px 0}input[type=range],input[type=text],textarea{width:100%}
button,.btn{display:inline-block;background:var(--ac);color:var(--bg);border:0;border-radius:6px;padding:10px 14px;margin:4px 4px 4px 0;font:inherit;cursor:pointer;text-decoration:none}
.big{font-size:2rem;font-weight:700}ul{padding-left:18px;overflow-wrap:anywhere}
dialog{background:var(--card);color:var(--fg);width:min(560px,90vw)}"""

JS = r"""(()=>{const $=i=>document.getElementById(i),B="__BASE__",admin=new URLSearchParams(location.search).get("admin")==="1";
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
let C=Object.assign(__CFG__,window.SITE_CONFIG||{});if(admin){try{Object.assign(C,JSON.parse(get("studio")||"{}"))}catch(e){}}
const safe=u=>/^https:\/\//i.test(u)?u:"#",inr=n=>"₹"+Math.round(n).toLocaleString("en-IN");
function brand(){$("brand").textContent=C.brand;$("ad").innerHTML=C.adHtml||"";
document.querySelectorAll("[data-link]").forEach(a=>a.href=safe(C[a.dataset.link]))}
brand();
$("today").textContent="Today is "+new Date().toLocaleDateString("en-IN",{dateStyle:"long"})+". Page data last built __TODAY__.";
const tips=["Compare exclusions, not just the premium","Disclose smoking and health history honestly","Check the latest IRDAI claim data for the insurer","Confirm the final premium on the insurer's quote"];let t=0;
const tick=()=>$("tick").textContent="Quote checklist: "+tips[t++%tips.length];tick();setInterval(tick,5000);
$("theme").onclick=()=>{const d=document.documentElement,n=d.dataset.theme==="dark"?"light":"dark";d.dataset.theme=n;set("theme",n)};
const box=$("calc");if(box){const d=box.dataset,health=d.health==="1",bc=+d.cover,ba=+d.age,bp=+d.premium;let text="",wa="";
const run=()=>{const c=+$("cover").value,a=+$("age").value,y=+$("tenure").value,s=$("smoker").checked;
const m=bp*Math.pow(c/bc,health?0.6:1)*Math.pow(health?1.03:1.05,a-ba)*(s?1.5:1)*(health?1:1+0.008*(y-20)),yr=m*12;
const cap=health?25000:150000,tax=Math.min(yr,cap)*+$("slab").value*1.04;
$("cv").textContent=inr(c);$("av").textContent=a;$("tv").textContent=y;$("m").textContent=inr(m);$("y").textContent=inr(yr);$("tax").textContent=inr(tax);
text=`${d.city}: cover ${inr(c)}, age ${a}, ${s?"smoker":"non-smoker"}, about ${inr(m)}/month (illustrative estimate)`;
wa=`Please send a quote. City: ${d.city}, cover: ${inr(c)}, age: ${a}, code: ${C.promo}`;
$("wa").href="https://wa.me/"+C.whatsapp.replace(/\D/g,"")+"?text="+encodeURIComponent(wa)};
box.addEventListener("input",run);run();
$("copy").onclick=()=>navigator.clipboard.writeText(text).then(()=>$("copy").textContent="Copied",()=>prompt("Copy:",text));
$("unlock").onclick=()=>$("pmsg").textContent=$("code").value.trim().toUpperCase()===C.promo.toUpperCase()?"Code noted. Quote it on WhatsApp. Any discount or benefit depends on the insurer's written terms.":"Code not recognised."}
const dlg=$("studio"),F=["brand","primaryLink","secondaryLink","whatsapp","promo","adHtml"];
const read=()=>Object.fromEntries(F.map(k=>[k,$("s_"+k).value]));
const open=()=>{F.forEach(k=>$("s_"+k).value=C[k]||"");dlg.showModal()};
$("gear").onclick=open;$("close").onclick=()=>dlg.close();
$("preview").onclick=()=>{C=Object.assign(C,read());set("studio",JSON.stringify(C));brand();$("calc")&&$("calc").dispatchEvent(new Event("input"))};
$("dl").onclick=()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["window.SITE_CONFIG="+JSON.stringify(Object.assign(read(),{baseUrl:B}),null,2)+";"],{type:"text/javascript"}));a.download="config.js";a.click()};
if(admin)open();
document.querySelectorAll("a[data-local]").forEach(a=>a.href=a.getAttribute("href"));
})();"""

SPEC = json.dumps({"prerender": [{"where": {"href_matches": ["/g/*", "/city/*", "/category/*", "/all-guides/*"]}, "eagerness": "moderate"}]})
FOOT = ('<footer><p><a href="%s/">Home</a> | <a href="%s/all-guides/page-1.html">All guides</a></p><p>Network: ' % (B, B)
        + " | ".join('<a href="https://%s.onrender.com/">%s</a>' % (n, n.replace("-", " ")) for n in NETWORK)
        + '</p><p>General information, not insurance or tax advice. We may earn a commission from partner links.</p>'
        '<button id="gear" aria-label="Owner Studio">⚙</button></footer>')
STUDIO = ('<dialog id="studio"><h2>Owner Studio</h2><p>Preview is saved in this browser only. To publish, download config.js, '
          'put it beside build.py and redeploy.</p><p>Base URL (locked): ' + B + '</p>'
          + "".join('<label>%s<input type="text" id="s_%s"></label>' % (l, k) for k, l in (
              ("brand", "Brand name"), ("primaryLink", "Primary affiliate link"), ("secondaryLink", "Secondary advisor link"),
              ("whatsapp", "WhatsApp number"), ("promo", "Promo code")))
          + '<label>Ad or banner HTML<textarea id="s_adHtml"></textarea></label><button id="preview">Preview</button>'
          '<button id="dl">Download config.js</button><button id="close">Close</button></dialog>')

PAGE = ('<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        + VERIFY + '<title>%(t)s</title><meta name="description" content="%(d)s"><link rel="canonical" href="%(u)s">'
        '<meta property="og:url" content="%(u)s"><meta property="og:title" content="%(t)s">'
        '<script type="application/ld+json">%(ld)s</script>'
        '<script>try{document.documentElement.dataset.theme=localStorage.getItem("theme")||"light"}catch(e){}</script>'
        '<link rel="stylesheet" href="/assets/style.css"><script type="speculationrules">' + SPEC + '</script></head><body>'
        '<div class="bar">Advisor or agency partner spot for %(city)s. <a data-link="secondaryLink" href="#">Enquire about renting this spot</a></div>'
        '<header><a href="' + B + '/" id="brand">' + SITE + '</a> <button id="theme">Light / dark</button>'
        '<p id="today"></p><p id="tick"></p></header><main><h1>%(h)s</h1>%(body)s<div id="ad"></div></main>'
        + FOOT + STUDIO + '<script src="/config.js"></script><script src="/assets/app.js"></script></body></html>')

CALC = """<section id="calc" data-city="%(city)s" data-cover="%(cover)d" data-age="%(age)d" data-premium="%(premium).2f" data-health="%(health)d">
<h2>Premium and tax estimator</h2>
<label>Cover amount: <b id="cv"></b><input type="range" id="cover" min="%(lo)d" max="%(hi)d" step="any" value="%(cover)d"></label>
<label>Age: <b id="av"></b><input type="range" id="age" min="18" max="65" value="%(age)d"></label>
<label>Tenure in years (term plans): <b id="tv"></b><input type="range" id="tenure" min="10" max="40" value="20"></label>
<label><input type="checkbox" id="smoker"> Smoker</label>
<label>Tax slab (old regime) <select id="slab"><option value="0">New regime</option><option value="0.05">5%%</option><option value="0.2" selected>20%%</option><option value="0.3">30%%</option></select></label>
<p>Estimated monthly premium</p><p class="big" id="m"></p><p>Annual: <b id="y"></b></p>
<p>Possible annual tax saving under %(sec)s: up to <b id="tax"></b></p><p>Claim settlement ratio: <b>%(csr)s</b></p>
<p><small>Illustrative only, scaled from the listed premium. It assumes the deduction limit is unused; the health limit shown is for under-60s.</small></p>
<a class="btn" data-link="primaryLink" rel="sponsored noopener" href="#">Compare Live Insurer Quotes</a>
<a class="btn" id="wa" rel="noopener" href="#">Get Free Quote on WhatsApp</a><button id="copy">Copy Premium Estimate</button></section>
<section><h2>VIP code</h2><input type="text" id="code" placeholder="Enter code" aria-label="Promo code"><button id="unlock">Apply code</button><p id="pmsg"></p></section>"""


def write(path, text):
    full = os.path.join(OUT, path)
    with open(full, "w", encoding="utf-8", buffering=65536) as f:
        f.write(text)


def page(path, title, desc, body, city="your city"):
    url = B + "/" + path
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url,
                     "name": title, "dateModified": TODAY}).replace("<", "\\u003c")
    write(path or "index.html", PAGE % {"t": esc(title), "h": esc(title), "d": esc(desc), "u": url,
                                        "ld": ld, "city": esc(city), "body": body})


def slugify(s):
    out = "".join(c if c.isascii() and c.isalnum() else "-" for c in s.lower())
    return "-".join(p for p in out.split("-") if p)[:90]


def number(s, default):
    try:
        v = float(str(s).replace(",", "").replace("₹", "").strip())
        return v if math.isfinite(v) and v > 0 else default
    except ValueError:
        return default


def links(items):
    return "<ul>" + "".join('<li><a href="%s/%s">%s</a></li>' % (B, p, esc(t)) for p, t in items) + "</ul>"


def paginate(prefix, title, items, city="your city"):
    """Write 500-link pages; return [(path, label)]."""
    n = max(1, math.ceil(len(items) / 500))
    pages = [("%s-%d.html" % (prefix, i + 1), "%s, page %d" % (title, i + 1)) for i in range(n)]
    for i, (path, label) in enumerate(pages):
        nav = "<p>" + " ".join('<a href="%s/%s">%d</a>' % (B, p, j + 1) for j, (p, _) in enumerate(pages)) + "</p>"
        page(path, label, label, nav + links(items[i * 500:(i + 1) * 500]), city)
    return pages


def main():
    start = datetime.datetime.now()
    for root, _, files in os.walk(OUT, topdown=False):  # clear stale output
        for f in files:
            os.remove(os.path.join(root, f))
    for d in ("g", "city", "category", "all-guides", "assets"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)

    seen, guides, cities, cats, top = set(), [], {}, {}, []
    with open(SRC, newline="", encoding="utf-8-sig", errors="replace") as fh:
        reader = csv.DictReader(fh)
        heads = {h.strip().lower(): h for h in reader.fieldnames or []}
        col = {k: next((heads[a] for a in v if a in heads), None) for k, v in ALIASES.items()}
        missing = [k for k in ("city", "cover", "age", "premium") if not col[k]]
        if missing:
            raise SystemExit("Missing columns %s. Found: %s. Edit ALIASES." % (missing, list(heads)))
        for i, row in enumerate(reader, 1):
            g = lambda k: (row.get(col[k]) or "").strip() if col[k] else ""
            city, cat, insurer = g("city") or "India", g("category") or "Term Life Insurance", g("insurer")
            cover, premium = number(g("cover"), 0), number(g("premium"), 0)
            age = int(min(65, max(18, number(g("age"), 30))))
            if not cover or not premium:
                continue  # never invent prices
            title = g("title") or " ".join(x for x in (insurer, cat, "in", city) if x) + ": ₹{:,.0f} cover, age {}".format(cover, age)
            slug = slugify(g("slug") or title) or "guide"
            if slug in seen:
                slug += "-%d" % i
            seen.add(slug)
            path = "g/%s.html" % slug
            health = "health" in cat.lower()
            raw = g("csr").rstrip("%")
            csr = raw + "% (from dataset; verify with insurer / IRDAI)" if raw else "not in our data; check IRDAI"
            ck, cc = slugify(cat) or "other", slugify(city) or "india"
            desc = "%s in %s: estimate for ₹%s cover at age %d, about ₹%s a month." % (cat, city, format(cover, ",.0f"), age, format(premium, ",.0f"))
            body = ("<p>%s</p>" % esc(desc) + CALC % {
                "city": esc(city), "cover": cover, "age": age, "premium": premium, "health": health,
                "lo": cover * 0.25, "hi": cover * 4, "csr": esc(csr),
                "sec": "section 126 (formerly 80D)" if health else "section 123 (formerly 80C)"}
                + '<p>More: <a href="%s/city/%s-1.html">%s</a> | <a href="%s/category/%s-1.html">%s</a></p>'
                % (B, cc, esc(city), B, ck, esc(cat)))
            page(path, title, desc, body, city)
            item = (path, title)
            guides.append(item)
            cities.setdefault(cc, (city, []))[1].append(item)
            cats.setdefault(ck, (cat, []))[1].append(item)
            top.append((cover, path, title, desc))
            if len(top) > 3000:
                top = sorted(top, reverse=True)[:150]

    if not guides:
        raise SystemExit("No usable rows in data.csv")
    extra = []
    for folder, groups in (("city", cities), ("category", cats)):
        for key, (name, items) in groups.items():
            extra += paginate("%s/%s" % (folder, key), name + " insurance guides", items, name if folder == "city" else "your city")
    directory = paginate("all-guides/page", "All insurance guides", guides)

    hubs = lambda folder, groups: links(("%s/%s-1.html" % (folder, k), v[0]) for k, v in sorted(groups.items()))
    page("", SITE, "Compare term life and health insurance estimates by city.",
         "<h2>Categories</h2>" + hubs("category", cats) + "<h2>Cities</h2>" + hubs("city", cities)
         + "<h2>Directory</h2>" + links(directory))

    urls = [B + "/"] + [B + "/" + p for p, _ in directory + extra + guides]
    ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    maps = []
    for i in range(0, len(urls), 5000):
        name = "sitemap-%d.xml" % (i // 5000 + 1)
        write(name, '<?xml version="1.0" encoding="UTF-8"?><urlset %s>%s</urlset>' % (
            ns, "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (u, TODAY) for u in urls[i:i + 5000])))
        maps.append(name)
    write("sitemap_index.xml", '<?xml version="1.0" encoding="UTF-8"?><sitemapindex %s>%s</sitemapindex>' % (
        ns, "".join("<sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>" % (B, m, TODAY) for m in maps)))

    xml = lambda s: esc("".join(c for c in s if c >= " "))
    entries = "".join('<entry><title>%s</title><link href="%s/%s"/><id>%s/%s</id><updated>%s</updated><summary>%s</summary></entry>'
                      % (xml(t), B, p, B, p, NOW, xml(d)) for _, p, t, d in sorted(top, reverse=True)[:150])
    write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom"><title>%s</title>'
          '<id>%s/</id><link href="%s/feed.xml" rel="self"/><author><name>%s</name></author><updated>%s</updated>%s</feed>'
          % (xml(SITE), B, B, xml(SITE), NOW, entries))
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap_index.xml\nSitemap: %s/feed.xml\n" % (B, B))
    write("llms.txt", "# %s\n\n> Illustrative term life and health insurance premium estimates for India. Not advice.\n\n"
          "## Key pages\n- [Home](%s/)\n- [All guides](%s/all-guides/page-1.html)\n- [Feed](%s/feed.xml)\n" % (SITE, B, B, B))
    write("assets/style.css", CSS)
    write("assets/app.js", JS.replace("__BASE__", B).replace("__CFG__", json.dumps(DEFAULT_CFG)).replace("__TODAY__", TODAY))
    if os.path.exists("config.js"):
        with open("config.js", encoding="utf-8") as f:
            write("config.js", f.read())
    else:
        write("config.js", "window.SITE_CONFIG=%s;" % json.dumps(DEFAULT_CFG))
    print("%d guides, %d URLs, %d sitemaps in %.1fs" % (len(guides), len(urls), len(maps), (datetime.datetime.now() - start).total_seconds()))


if __name__ == "__main__":
    main()
