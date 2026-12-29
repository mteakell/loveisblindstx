"""North Houston (Zeke Lee) handoff fixes, drafted Dec 29 2026. Idempotent.

Scope is Zeke's territory only, per the Sable Society handoff PDF. Each part
can be applied on its own:

  python3 build/north_houston_handoff.py reviews   # /reviews section + local review links
  python3 build/north_houston_handoff.py header    # local number in the header on Zeke's pages
  python3 build/north_houston_handoff.py footer    # add North Houston to the footer area lines (sitewide)
  python3 build/north_houston_handoff.py captions  # drop the town label under photos on Zeke's pages

Nothing here touches forms, CallRail, the statewide rating numbers or any
other franchise's phone numbers. The CallRail swap.js (checked Dec 29) only
swaps (682) 553-7353, so neither the 866 nor the 281 number is tracked.
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(ROOT)
import territory as T  # noqa: E402

e = lambda s: html.escape(s or "", quote=True)
HOU = [c["slug"] for c in json.load(open("data/tx.json"))["cities"] if T.of(c["slug"])["key"] == "houston"]
ZEKE_PAGES = sorted([f for f in glob.glob("*.html") if " " not in f
                     and any(f[:-5] == c or f[:-5].endswith("-" + c) for c in HOU)]
                    + ["meet-the-team/zeke-lee.html", "blinds-the-woodlands-north-houston.html"])
LOCAL_TEL, LOCAL = "+12818643309", "(281) 864-3309"
MAIN_TEL, MAIN = "+18665182999", "(866) 518-2999"


def rw(f, fn):
    s = open(f, encoding="utf-8").read()
    n = fn(s)
    if n != s:
        open(f, "w", encoding="utf-8").write(n)
        return 1
    return 0


# --------------------------------------------------------------------------- reviews
def reviews():
    d = json.load(open("data/reviews-north-houston.json"))
    cards = "".join(
        '<div class="review"><div class="stars">' + "&#9733;" * r["rating"] + "</div>"
        + f'<p>"{e(r["quote"])}"</p><div class="who">{e(r["name"])}</div>'
        + '<div class="where">North Houston, TX</div></div>' for r in d["reviews"])
    section = (
        '<!-- nh:reviews --><section class="section bg-cream-tint" id="rv-houston"><div class="container">'
        '<h2 class="title">Love Is Blinds North Houston</h2>'
        f'<p class="lead">{d["count"]} reviews, {d["rating"]:.1f} stars, from the North Houston Google profile '
        'as of December 29, 2026. This newer profile is not part of the statewide totals at the top of this '
        'page.</p>'
        f'<h3 class="rvh-city">North Houston, TX <span class="sml">{d["count"]} reviews</span> '
        f'<a class="btn-link" href="{e(d["maps_url"])}" rel="noopener">Read on Google '
        '<span class="arw">&rarr;</span></a></h3>'
        f'<div class="reviews">{cards}</div></div></section><!-- /nh:reviews -->\n')
    chip = (f'<!-- nh:chip --><a class="chip" href="#rv-houston">Love Is Blinds North Houston '
            f'<span class="sml">{d["count"]}</span></a><!-- /nh:chip -->')
    lead_old = ("Every review below was left on one of our 24 Google Business Profiles by a\n      Texas "
                "homeowner we worked for, shown with the city it came from and a link to read it at the\n"
                "      source.")
    lead_new = ("Every review below was left on one of our Google Business Profiles by a\n      Texas "
                "homeowner we worked for, shown with the city it came from and a link to read it at the\n"
                "      source. The statewide totals above cover 24 profiles as of September 2026.")

    def fix(s):
        s = re.sub(r"<!-- nh:reviews -->.*?<!-- /nh:reviews -->\n?", "", s, flags=re.S)
        s = re.sub(r"<!-- nh:chip -->.*?<!-- /nh:chip -->", "", s, flags=re.S)
        if lead_old in s:
            s = s.replace(lead_old, lead_new)
        i = s.find('<section class="section closing-cta">')
        assert i > 0, "closing cta not found on /reviews"
        s = s[:i] + section + s[i:]
        j = s.find('</div></div></section>', s.find('class="faq-chips"'))
        s = s[:j] + chip + s[j:]
        s = s.replace("homeowners in DFW, North Texas, Dallas, Waco, Austin and Cedar Creek Lake say",
                      "homeowners in DFW, North Texas, Dallas, Waco, Austin, Cedar Creek Lake and North Houston say")
        return s
    n = rw("reviews.html", fix)

    # local review link: the contact strip on the hub and every North Houston town page
    def link(s):
        return s.replace('<a href="/reviews" rel="noopener"><b>Read our Google reviews</b>',
                         '<a href="/reviews#rv-houston"><b>Read our Google reviews</b>')
    towns = sum(rw(f"{c}.html", link) for c in HOU if c != "north-houston-tx")

    row = ('<!-- nh:rv --><li><span class="cc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 17.3 6.8 20l1-5.8-4.2-4.1 '
           '5.8-.9L12 4l2.6 5.2 5.8.9-4.2 4.1 1 5.8z"/></svg></span><span><span class="cc-label">Google '
           'reviews</span><a class="cc-value" href="/reviews#rv-houston">Read North Houston reviews</a></span>'
           '</li><!-- /nh:rv -->')

    def hub(s):
        s = re.sub(r"<!-- nh:rv -->.*?<!-- /nh:rv -->", "", s, flags=re.S)
        anchor = '<a class="cc-value" href="/schedule-now">Send us a message</a></span></li>'
        assert anchor in s, "hub contact card anchor not found"
        return s.replace(anchor, anchor + row, 1)
    h = rw("north-houston-tx.html", hub)
    print(f"reviews: /reviews {'updated' if n else 'unchanged'}, {towns} town pages relinked, hub {'updated' if h else 'unchanged'}")


# --------------------------------------------------------------------------- header
def header():
    def fix(s):
        head, sep, rest = s.partition("</header>")
        head = head.replace(f'<a href="tel:{MAIN_TEL}">{MAIN}</a>', f'<a href="tel:{LOCAL_TEL}">{LOCAL}</a>')
        head = head.replace(f'href="tel:{MAIN_TEL}">Call {MAIN}</a>', f'href="tel:{LOCAL_TEL}">Call {LOCAL}</a>')
        head = re.sub(rf'(<a class="nav-phone" href=")tel:\{MAIN_TEL}("><svg.*?</svg><span class="ph-text">)'
                      rf'{re.escape(MAIN)}(</span></a>)', rf'\1tel:{LOCAL_TEL}\2{LOCAL}\3', head, flags=re.S)
        rest = rest.replace(f'href="tel:{MAIN_TEL}" style="font-weight:700;color:var(--lead)">{MAIN}</a>',
                            f'href="tel:{LOCAL_TEL}" style="font-weight:700;color:var(--lead)">{LOCAL}</a>')
        return head + sep + rest
    n = sum(rw(f, fix) for f in ZEKE_PAGES)
    print(f"header: {n} of {len(ZEKE_PAGES)} North Houston pages now show {LOCAL} in the header")


# --------------------------------------------------------------------------- footer
def footer():
    pairs = [("Austin, Tyler and the Cedar Creek Lake area. Free in-home",
              "Austin, Tyler, the Cedar Creek Lake area and North Houston. Free in-home"),
             ("Serving DFW, North Texas, Waco, Austin and East Texas",
              "Serving DFW, North Texas, Waco, Austin, East Texas and North Houston")]

    def fix(s):
        for a, b in pairs:
            s = s.replace(a, b)
        return s
    files = [f for f in glob.glob("*.html") + glob.glob("*/*.html") + glob.glob("data/queued-posts/*.html")
             if " " not in f] + ["build/partials/footer.html"]
    n = sum(rw(f, fix) for f in files)
    print(f"footer: {n} files updated")


# --------------------------------------------------------------------------- captions
def captions():
    def fix(s):
        return re.sub(r'(<figcaption class="cx-cap"><span>[^<]*</span><span>)[^<]*, TX homes(</span>)',
                      r"\1Love Is Blinds Texas\2", s)
    n = sum(rw(f, fix) for f in ZEKE_PAGES)
    print(f"captions: {n} North Houston pages relabeled")


# --------------------------------------------------------------------------- on-page reviews
def onpage():
    """Zeke's Google reviews on the hub and the 14 town pages (same block other city pages use)."""
    d = json.load(open("data/reviews-north-houston.json"))
    revs = d["reviews"]
    towns = [c for c in HOU if c != "north-houston-tx"]
    n = 0
    for i, c in enumerate(towns):
        pick = [revs[(i + k * 2) % len(revs)] for k in range(3)]
        quotes = "".join(f'<blockquote class="cx-rv"><p>{e(r["quote"])}</p><cite>{e(r["name"])}, North Houston</cite></blockquote>'
                         for r in pick)
        block = ('<!-- nh:revs --><section class="cx-revs"><div class="wrap"><div class="cx-eyebrow">From our Google reviews'
                 '</div><h2 style="margin-top:12px">What North Houston homeowners say</h2>'
                 f'<div class="cx-revgrid">{quotes}</div></div></section><!-- /nh:revs -->')

        def fix(s):
            s = re.sub(r"<!-- nh:revs -->.*?<!-- /nh:revs -->", "", s, flags=re.S)
            i2 = s.find('<section class="cx-prod">')
            assert i2 > 0, c
            return s[:i2] + block + s[i2:]
        n += rw(f"{c}.html", fix)
    cards = "".join('<div class="review"><div class="stars">' + "&#9733;" * r["rating"] + "</div>"
                    + f'<p>"{e(r["quote"])}"</p><div class="who">{e(r["name"])}</div>'
                    + '<div class="where">North Houston, TX</div></div>' for r in revs[:6])
    hub_block = ('<!-- nh:revs --><section class="section bg-cream-tint"><div class="container">'
                 '<h2 class="title">What North Houston homeowners say</h2>'
                 f'<p class="lead">From the North Houston Google profile, {d["count"]} reviews, {d["rating"]:.1f} stars. '
                 '<a class="btn-link" href="/reviews#rv-houston">Read them all <span class="arw">&rarr;</span></a></p>'
                 f'<div class="reviews">{cards}</div></div></section><!-- /nh:revs -->\n')

    def hub(s):
        s = re.sub(r"<!-- nh:revs -->.*?<!-- /nh:revs -->\n?", "", s, flags=re.S)
        i2 = s.find('<section class="section"><div class="container center"><h2 class="title">Recent work')
        assert i2 > 0, "hub recent-work anchor"
        return s[:i2] + hub_block + s[i2:]
    h = rw("north-houston-tx.html", hub)
    print(f"onpage: {n} town pages, hub {'updated' if h else 'unchanged'}")


if __name__ == "__main__":
    for part in sys.argv[1:] or ["reviews", "header", "footer", "captions"]:
        {"reviews": reviews, "header": header, "footer": footer, "captions": captions, "onpage": onpage}[part]()
