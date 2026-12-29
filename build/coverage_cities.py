"""Dec 29 2026 coverage cities: 44 new city pages plus their product-city pages.

Plan (city, territory, nearest verified Google profile, phone, coordinates,
hero photo) lives in build/coverage_plan.json. City copy lives in
build/city_copy_batch7.py .. batch10.py; product copy is added to
build/pc_copy/{product}.json under the new slugs.

This script only touches the new cities:
  1. adds them to data/tx.json ("custom": true, "added": "2026-12")
  2. writes {product}-{slug}.html for every product with a copy entry (pc_v2 layout)
  3. writes {slug}.html from the city copy (city_v2 layout; written last so its
     product list sees the new product pages)
Existing pages are never re-rendered here.

Run from the repo root: python3 build/coverage_cities.py
Then the usual passes (see the commit message for the list).
"""
import importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(ROOT)

PLAN = json.load(open("build/coverage_plan.json"))
NEW = {c["slug"] for c in PLAN}

# --- 1. data/tx.json --------------------------------------------------------
d = json.load(open("data/tx.json"))
have = {c["slug"]: c for c in d["cities"]}
for c in PLAN:
    rec = {"slug": c["slug"], "label": c["label"], "url": "/" + c["slug"], "phone": c["phone"],
           "street": "", "locality": c["label"], "postal": "", "lat": c["lat"], "lng": c["lng"],
           "gbp": [], "twin": None, "geo_source": "town-center", "added": "2026-12", "custom": True}
    if c["slug"] in have:
        have[c["slug"]].update(rec)
    else:
        d["cities"].append(rec)
json.dump(d, open("data/tx.json", "w"), indent=1, ensure_ascii=False)

import pages as P, territory as T, city_v2 as V  # noqa: E402  (after tx.json is updated)

CITIES = []
for b in ("city_copy_batch7", "city_copy_batch8", "city_copy_batch9", "city_copy_batch10"):
    if os.path.exists(f"build/{b}.py"):
        CITIES += [t for t in importlib.import_module(b).CITIES if t["slug"] in NEW]


def ctx_for(t):
    c = P.BY[t["slug"]]
    terr = T.of(t["slug"])
    leads = terr.get("leads") or []
    named = terr.get("name_cities", True) and leads
    who = " and ".join(leads)
    team_rule = (f"Measured and installed by the {terr['brand']} team, run by {who}" if named
                 else f"Measured and installed by the same local {terr['brand']} team")
    near = [o for o in P.nearby(c, 8) if not o.get("hub")][:5]
    return dict(
        phone=c["phone"], eyebrow=terr["brand"], crumbs=[],
        team_rule=team_rule, team_call=f"Call {terr['brand']}",
        near=[(o["label"], o["url"], round(V.miles(c, o))) for o in near],
        near_all=("All Texas service areas", "/areas-we-serve", ""),
        map_src=P.map_embed(c), title=P.title_for(c), extra=t["extra"],
        reviews=[], address=None, gbp=None)


if __name__ == "__main__":
    only = set(sys.argv[1:]) or NEW
    import pc_v2 as PV, products_spec as PS  # noqa: E402
    m = 0
    for prod in PS.SPEC:
        for slug in PV.COPY.get(prod, {}):
            if slug in only and slug in P.BY:
                open(f"{PS.SPEC[prod]['slug']}-{slug}.html", "w", encoding="utf-8").write(PV.render(prod, slug))
                m += 1
    print(f"coverage_cities: wrote {m} product-city pages")
    n = 0
    for t in CITIES:
        if t["slug"] in only:
            open(t["slug"] + ".html", "w", encoding="utf-8").write(V.render(t, ctx_for(t)))
            n += 1
    print(f"coverage_cities: wrote {n} city pages")
