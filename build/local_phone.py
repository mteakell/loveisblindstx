"""Local phone number in the header, Dec 2026. Idempotent.

Maddie, Dec 29 2026: show the closest Google profile number at the top,
"location based, not necessarily franchise based".

  static   Pages that already carry one local number in their content (city
           pages and product-city pages with their own Google profile
           number) get that number in the top bar, the header phone and the
           mobile menu call button, and in the form thank-you message.
  js       Writes js/local-phone.js. On every page whose header still shows
           the statewide (866) 518-2999, it asks /api/geo (a Vercel function
           that echoes Vercel's IP location headers) where the visitor is and
           swaps the header to the closest profile number within MAX_MILES.
           Outside that, or with no location, the header stays (866).
  inject   Adds the script tag to every page, the footer partial and queued
           posts.

The page HTML that search engines read keeps its normal numbers, so listings
and structured data are unaffected. CallRail swap.js only swaps (682)
553-7353, which no page shows, so the two do not interact.

  python3 build/local_phone.py              # all three
  python3 build/local_phone.py static js inject
"""
import collections, glob, hashlib, html, json, os, re, sys
e = lambda t: html.escape(t, quote=True)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MAIN = "8665182999"
MAX_MILES = 60
# Real Google Business Profiles only (Business Profile Manager, read Dec 29 2026). One point per
# profile: storefronts at their town, service-area profiles at the town they are named for.
# Maddie, Dec 29: Tyler is not managed (left out); Keller = "Love is Blinds-Keller", the Northlake
# area goes to the other "Love is Blinds" profile; Fort Worth = Park Place storefront; Grapevine =
# (682) 452-1181. Allen/Celina service-area profile left out until its number is confirmed.
PROFILES = [
 ("Keller", 32.9346, -97.2292, "8179693372"), ("Northlake", 33.1273, -97.2656, "8175876007"),
 ("Arlington", 32.7357, -97.1081, "8176970553"), ("Fort Worth", 32.7255, -97.3449, "8176178826"),
 ("Grapevine", 32.9410, -97.0942, "6824521181"), ("Colleyville", 32.8898, -97.1489, "8178597116"),
 ("Denton", 33.1995, -97.1228, "9402040142"), ("Granbury", 32.4427, -97.7871, "8177753212"),
 ("Weatherford", 32.7590, -97.7971, "8177749493"), ("Hurst", 32.8235, -97.1706, "8178138846"),
 ("Gainesville", 33.6248, -97.1428, "9402362599"),
 ("Irving", 32.8606, -96.9349, "9729475677"), ("Plano", 33.0183, -96.7939, "4697079424"),
 ("Sherman", 33.6573, -96.6000, "9032268817"), ("Celina", 33.3194, -96.7876, "9728469683"),
 ("Highland Park", 32.8335, -96.7919, "4697153316"),
 ("Waco", 31.5262, -97.2010, "2542325744"), ("Austin", 30.4497, -97.7920, "5128868604"),
 ("Waxahachie", 32.3905, -96.8486, "4699728287"), ("Taylor", 30.5714, -97.4092, "7372606887"),
 ("Round Rock", 30.5083, -97.6789, "5126413922"), ("Georgetown", 30.6596, -97.6946, "7372576722"),
 ("Gun Barrel City", 32.3349, -96.1386, "4304445359"), ("Kerens", 32.1307, -96.2280, "9032075569"),
 ("Magnolia", 30.2094, -95.7508, "2818643309"),
]
fmt = lambda d: f"({d[:3]}) {d[3:6]}-{d[6:]}"
digits = lambda s: re.sub(r"\D", "", s or "")[-10:]


def pages():
    fs = glob.glob("*.html") + glob.glob("*/*.html") + glob.glob("data/queued-posts/*.html")
    return sorted(f for f in fs if " " not in f)


def rw(f, fn):
    s = open(f, encoding="utf-8").read()
    n = fn(s)
    if n != s:
        open(f, "w", encoding="utf-8").write(n)
        return 1
    return 0


# --------------------------------------------------------------------------- static
CITY_SLUGS = [c["slug"] for c in json.load(open("data/tx.json"))["cities"]]


def is_local_page(f):
    n = f[:-5]
    if "/" in n:
        return n.startswith("meet-the-team/")
    return n.endswith("-tx") and any(n == c or n.endswith("-" + c) for c in CITY_SLUGS)


def static():
    done = 0
    for f in pages():
        if not is_local_page(f):
            continue
        s = open(f, encoding="utf-8").read()
        if "<main" not in s:
            continue
        main = s.split("<main", 1)[1].split("</main>")[0]
        local = [k for k in collections.Counter(digits(x) for x in re.findall(r'href="tel:([^"]+)"', main))
                 if k != MAIN]
        if len(local) != 1:
            continue
        ph = local[0]
        LT, L = f"+1{ph}", fmt(ph)

        def fix(s):
            head, sep, rest = s.partition("</header>")
            head = head.replace(f'<a href="tel:+1{MAIN}">{fmt(MAIN)}</a>', f'<a href="tel:{LT}">{L}</a>')
            head = head.replace(f'href="tel:+1{MAIN}">Call {fmt(MAIN)}</a>', f'href="tel:{LT}">Call {L}</a>')
            head = re.sub(rf'(<a class="nav-phone" href=")tel:\+1{MAIN}("><svg.*?</svg><span class="ph-text">)'
                          rf'{re.escape(fmt(MAIN))}(</span></a>)', rf'\1tel:{LT}\2{L}\3', head, flags=re.S)
            rest = rest.replace(f'href="tel:+1{MAIN}" style="font-weight:700;color:var(--lead)">{fmt(MAIN)}</a>',
                                f'href="tel:{LT}" style="font-weight:700;color:var(--lead)">{L}</a>')
            return head + sep + rest
        done += rw(f, fix)
    print(f"static: {done} pages updated to their own local number")


# --------------------------------------------------------------------------- js
JS = r"""/* Local phone in the header: closest Google profile number by visitor location.
   Built by build/local_phone.py from data/tx.json. Leaves the header alone when the
   page already shows a local number, or when the visitor is outside MAX miles. */
(function(){
var MAIN="__MAIN__",MAX=__MAX__,NEAR=15,P=__POINTS__,C=__CITIES__;
try{var st=document.createElement("style");st.textContent=__CSS__;document.head.appendChild(st)}catch(e){}
var links=[].slice.call(document.querySelectorAll('.topbar a[href^="tel:"],.site-header a[href^="tel:"]'));
function dg(s){return String(s||"").replace(/\D/g,"").slice(-10)}
if(!links.length||links.some(function(a){return dg(a.getAttribute("href"))!==MAIN}))return;
function f(d){return "("+d.slice(0,3)+") "+d.slice(3,6)+"-"+d.slice(6)}
function mi(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2);
  return 7917.6*Math.asin(Math.sqrt(x*x+Math.cos(a*r)*Math.cos(c*r)*y*y))}
function pick(g){
  if(!g||(g.country&&g.country!=="US")||typeof g.lat!=="number"||typeof g.lng!=="number")return null;
  var best=null,bd=1e9;
  for(var i=0;i<P.length;i++){var d=mi(g.lat,g.lng,P[i][0],P[i][1]);if(d<bd){bd=d;best=P[i]}}
  if(!best||bd>MAX)return null;
  var lab=null,ld=1e9;
  for(var j=0;j<C.length;j++){var e=mi(g.lat,g.lng,C[j][0],C[j][1]);if(e<ld){ld=e;lab=C[j][2]}}
  if(ld>NEAR||lab===best[3]+", TX")lab=null;
  return [best[2],lab,best[3]]}
function label(city){
  var tb=document.querySelector(".topbar .tb-right"),np=document.querySelector(".nav-phone .ph-text");
  if(tb&&!tb.querySelector(".tb-city")){var a=document.createElement("span");a.className="tb-city";a.textContent="Serving "+city;tb.appendChild(a)}
  if(np&&!np.parentNode.classList.contains("ph-stack")){var w=document.createElement("span");w.className="ph-stack";
    np.parentNode.insertBefore(w,np);w.appendChild(np);var b=document.createElement("span");b.className="ph-city";b.textContent="Serving "+city;w.appendChild(b)}}
function loc(name){
  links.forEach(function(a){if(a.querySelector(".ph-loc"))return;
    var s=document.createElement("span");s.className="ph-loc";s.textContent=name+" ";
    var t=a.querySelector(".ph-text")||a;var w=document.createTreeWalker(t,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(/\(\d{3}\)/.test(n.nodeValue)){n.parentNode.insertBefore(s,n);break}}})}
function apply(ph){
  var old=f(MAIN),nu=f(ph);
  links.forEach(function(a){
    a.setAttribute("href","tel:+1"+ph);
    var w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(n.nodeValue.indexOf(old)>-1)n.nodeValue=n.nodeValue.replace(old,nu)}
  });
  document.documentElement.setAttribute("data-local-phone",ph)}
function go(g){var r=pick(g);if(r&&r[0]&&r[0]!==MAIN){apply(r[0]);loc(r[2]);if(r[1])label(r[1])}}
var K="lib-geo-v2",c=null;
try{c=JSON.parse(sessionStorage.getItem(K)||"null")}catch(e){}
if(c){go(c);return}
if(!window.fetch)return;
fetch("/api/geo",{credentials:"same-origin"}).then(function(r){return r.ok?r.json():null}).then(function(g){
  if(!g)return;try{sessionStorage.setItem(K,JSON.stringify(g))}catch(e){}go(g)}).catch(function(){});
})();
"""


# Styles ship inside the script: /css/* is served immutable for a year, so a CSS edit
# would not reach returning visitors.
CSS = (".topbar .tb-right{line-height:1.3}"
       ".tb-city{display:block;font-size:11px;font-weight:600;opacity:.8;letter-spacing:.01em}"
       ".nav-phone .ph-stack{display:inline-flex;flex-direction:column;line-height:1.15}"
       ".topbar .ph-loc{font-weight:700}.nav-phone .ph-loc{display:none}"
       ".nav-phone .ph-city{font-size:11px;font-weight:600;color:var(--ink-muted,#67737C)}"
       "@media (min-width:881px){.tb-city{display:none}}"
       "@media (max-width:880px){.topbar .tb-right{text-align:center}.nav-phone .ph-city{display:none}}")


def points():
    return [[la, ln, ph, name] for name, la, ln, ph in PROFILES]


def js():
    os.makedirs("js", exist_ok=True)
    cities = [[round(c["lat"], 4), round(c["lng"], 4), c["label"] + ", TX"]
              for c in json.load(open("data/tx.json"))["cities"] if c.get("lat") is not None]
    src = (JS.replace("__MAIN__", MAIN).replace("__MAX__", str(MAX_MILES))
           .replace("__POINTS__", json.dumps(points(), separators=(",", ":")))
           .replace("__CITIES__", json.dumps(cities, separators=(",", ":")))
           .replace("__CSS__", json.dumps(CSS)))
    open("js/local-phone.js", "w", encoding="utf-8").write(src)
    os.makedirs("api", exist_ok=True)
    open("api/geo.js", "w", encoding="utf-8").write(
        "// Echo Vercel's IP location headers to the visitor's own browser. No logging, no storage.\n"
        "module.exports = (req, res) => {\n"
        "  const h = req.headers;\n"
        "  const n = (v) => { const x = parseFloat(v); return Number.isFinite(x) ? x : null; };\n"
        "  res.setHeader('Cache-Control', 'private, no-store');\n"
        "  res.setHeader('X-Robots-Tag', 'noindex');\n"
        "  res.status(200).json({\n"
        "    lat: n(h['x-vercel-ip-latitude']),\n"
        "    lng: n(h['x-vercel-ip-longitude']),\n"
        "    region: h['x-vercel-ip-country-region'] || null,\n"
        "    country: h['x-vercel-ip-country'] || null,\n"
        "  });\n"
        "};\n")
    print(f"js: js/local-phone.js with {len(points())} profile points, api/geo.js")


# --------------------------------------------------------------------------- inject
def inject():
    ver = hashlib.md5(open("js/local-phone.js", "rb").read()).hexdigest()[:10]
    tag = f'<!-- lp --><script defer src="/js/local-phone.js?v={ver}"></script><!-- /lp -->'

    def fix(s):
        s = re.sub(r"<!-- lp -->.*?<!-- /lp -->\n?", "", s, flags=re.S)
        if "</body>" not in s:
            return s
        i = s.rfind("</body>")
        return s[:i] + tag + "\n" + s[i:]
    n = sum(rw(f, fix) for f in pages() + ["build/partials/footer.html"])
    print(f"inject: {n} files")


# --------------------------------------------------------------------------- labels
def labels():
    """'Serving <City>, TX' in small text under the header number on pages with a local number."""
    cities = {c["slug"]: c["label"] for c in json.load(open("data/tx.json"))["cities"]}
    done = 0
    for f in pages():
        n = f[:-5]
        if "/" in n or not n.endswith("-tx"):
            continue
        slug = next((c for c in cities if n == c or n.endswith("-" + c)), None)
        if not slug:
            continue
        city = e(cities[slug] + ", TX")

        def fix(s):
            head, sep, rest = s.partition("</header>")
            if f'href="tel:+1{MAIN}"' in head.split('class="tb-right"', 1)[-1][:200]:
                return s                     # header still statewide: the script handles it
            head = re.sub(r'<span class="tb-city">[^<]*</span>', "", head)
            head = re.sub(r'<span class="ph-stack">(<span class="ph-text">[^<]*</span>)<span class="ph-city">[^<]*</span></span>',
                          r"\1", head)
            head = re.sub(r'(<span class="tb-right">Call <a href="tel:[^"]+">[^<]+</a>)(</span>)',
                          rf'\1<span class="tb-city">Serving {city}</span>\2', head, count=1)
            head = re.sub(r'(<span class="ph-text">[^<]+</span>)(</a>)',
                          rf'<span class="ph-stack">\1<span class="ph-city">Serving {city}</span></span>\2', head, count=1)
            return head + sep + rest
        done += rw(f, fix)
    print(f"labels: {done} pages labeled")


if __name__ == "__main__":
    for part in sys.argv[1:] or ["static", "labels", "js", "inject"]:
        {"static": static, "labels": labels, "js": js, "inject": inject}[part]()
