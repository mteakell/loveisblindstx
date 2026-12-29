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
import collections, glob, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MAIN = "8665182999"
MAX_MILES = 60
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
var MAIN="__MAIN__",MAX=__MAX__,P=__POINTS__;
var links=[].slice.call(document.querySelectorAll('.topbar a[href^="tel:"],.site-header a[href^="tel:"]'));
function dg(s){return String(s||"").replace(/\D/g,"").slice(-10)}
if(!links.length||links.some(function(a){return dg(a.getAttribute("href"))!==MAIN}))return;
function f(d){return "("+d.slice(0,3)+") "+d.slice(3,6)+"-"+d.slice(6)}
function mi(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2);
  return 7917.6*Math.asin(Math.sqrt(x*x+Math.cos(a*r)*Math.cos(c*r)*y*y))}
function pick(g){
  if(!g||(g.country&&g.country!=="US")||typeof g.lat!=="number"||typeof g.lng!=="number")return null;
  var best=null,bd=1e9;
  for(var i=0;i<P.length;i++){var d=mi(g.lat,g.lng,P[i][0],P[i][1]);if(d<bd){bd=d;best=P[i][2]}}
  return bd<=MAX?best:null}
function apply(ph){
  var old=f(MAIN),nu=f(ph);
  links.forEach(function(a){
    a.setAttribute("href","tel:+1"+ph);
    var w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(n.nodeValue.indexOf(old)>-1)n.nodeValue=n.nodeValue.replace(old,nu)}
  });
  document.documentElement.setAttribute("data-local-phone",ph)}
function go(g){var ph=pick(g);if(ph&&ph!==MAIN)apply(ph)}
var K="lib-geo-v1",c=null;
try{c=JSON.parse(sessionStorage.getItem(K)||"null")}catch(e){}
if(c){go(c);return}
if(!window.fetch)return;
fetch("/api/geo",{credentials:"same-origin"}).then(function(r){return r.ok?r.json():null}).then(function(g){
  if(!g)return;try{sessionStorage.setItem(K,JSON.stringify(g))}catch(e){}go(g)}).catch(function(){});
})();
"""


def points():
    seen, pts = set(), []
    for c in json.load(open("data/tx.json"))["cities"]:
        ph = digits(c.get("phone"))
        if len(ph) != 10 or c.get("lat") is None:
            continue
        key = (round(c["lat"], 4), round(c["lng"], 4), ph)
        if key not in seen:
            seen.add(key)
            pts.append([key[0], key[1], ph])
    return pts


def js():
    os.makedirs("js", exist_ok=True)
    src = (JS.replace("__MAIN__", MAIN).replace("__MAX__", str(MAX_MILES))
           .replace("__POINTS__", json.dumps(points(), separators=(",", ":"))))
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


if __name__ == "__main__":
    for part in sys.argv[1:] or ["static", "js", "inject"]:
        {"static": static, "js": js, "inject": inject}[part]()
