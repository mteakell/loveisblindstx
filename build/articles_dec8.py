"""Two posts from the Search Console gap scan, Dec 8 2026.

Search Console (Aug 22 - Nov 21 2026 export; live GSC access was not
available from the signed-in Chrome accounts on Dec 8):
  cloth blinds                  3,883 impressions, avg position 7.8
  fabric blinds for windows       402, pos 21.1
  fabric window blinds            395, pos 27.5
  blinds fabric / window fabric   550, pos 31-33
  -> no page on the site uses "cloth"; the older fabric post is a thin
     migrated page. New guide: /cloth-blinds-fabric-shades-guide
  dog proof blinds                773, pos 14.8
  pet friendly blinds             259, pos 14.3
  dog proof blinds for windows    250, pos 11.4
  scratch resistant blinds        146, pos 3.4 (best ... 89, pos 8.2)
  blinds for pet owners           111, pos 6.9
  -> pet owner buying guide (dogs and cats, scratching, cords, cleaning):
     /pet-friendly-blinds-scratch-resistant

Facts trace to build/products_spec.py and the product and solution pages
(roller, roman, cellular, dual, woven wood, panel track, drapery specs;
solutions/child-and-pet-safe: faux wood stands up to scratching and
moisture better than real wood, shutters' solid panels hold up with pets,
cordless as the baseline, cord cleats depend on an adult every time;
faux wood washable with a damp cloth and mild cleaner). No prices, no
lead times, no guarantees. Photos are real installs from the LIB photo
library (lib-photo-library-web.vercel.app), all already served from
images/lib, viewed before alts and captions were written.

Run: python3 build/articles_dec8.py [--preview]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import articles_nov as A
from articles_nov import p, fig
from newposts import li, sec, sub

POSTS = []
CITIES = {c["slug"]: c for c in json.load(open("data/tx.json"))["cities"]}


def post(**kw):
    POSTS.append(kw)


def local_links(prod, slugs):
    out = []
    for s in slugs:
        assert os.path.exists(f"{prod}-{s}.html"), (prod, s)
        out.append(f'<a href="/{prod}-{s}">{CITIES[s]["label"]}</a>')
    return ", ".join(out[:-1]) + " and " + out[-1]


CONSULT = ("The consultation is free. Your local team brings samples to the house, measures every opening and "
           "gives you a written quote with installation included, and the team that measures is the team that "
           "installs.")


# ---------------------------------------------------------------------------
post(
 slug="cloth-blinds-fabric-shades-guide",
 date="2026-12-08",
 title="Cloth Blinds: Fabric Window Shades Explained",
 desc="Cloth blinds are fabric shades: roller, Roman, cellular, dual and woven. How each one handles light, "
      "privacy and heat, and which rooms each suits.",
 hero="roman-shades-roman-shades-031-jpg",
 hero_alt="Bedroom with four tall windows, light fabric shades raised to the top of each one, a wood bed and "
          "a bench at its foot",
 body=
 p("<strong>Short answer:</strong> cloth blinds are fabric window shades. Instead of slats that tilt, a cloth "
   "blind is a panel of fabric that raises and lowers. The main types are roller shades, Roman shades, "
   "cellular (honeycomb) shades, dual or zebra shades, and woven shades. The fabric decides how much light, "
   "privacy and heat each one handles: sheer and solar weaves keep the view, light filtering fabrics soften the "
   "sun, and blackout fabrics darken a room.",
   "People search for cloth blinds, fabric blinds and fabric shades, and they usually mean the same thing. "
   "This guide explains each type, how to choose a fabric for each room, and what to ask before you buy. It is "
   "written for Texas homes, where west-facing glass and long summer afternoons shape most decisions.")
 + sec("Cloth blinds versus slatted blinds",
   p("Strictly speaking, a blind has slats and a shade is a panel of fabric. Wood, faux wood and aluminum "
     "blinds tilt to let light in while blocking the view. A cloth blind does not tilt. It controls light "
     "through the fabric itself and through how far you raise it."),
   p("That difference shapes the choice. Slats give you a middle setting with light in, view out and privacy "
     "kept. Fabric gives you softer light, a cleaner look when raised and a much wider range of light control, "
     "from a sheer weave to a full blackout. Roller blinds and roller shades are the same product, a fabric "
     "panel on a roller tube, so the names get mixed up all the time."))
 + sec("The main types of cloth blinds",
   sub("Roller shades",
     p("One flat panel of fabric that rolls up out of sight and drops flat when you need it. Roller shades come "
       "in solar screen, light filtering and blackout fabrics, and they suit wide glass because the raised roll "
       "is so small. They are also the shade people motorize most, since they are light and quiet."),
     fig("roller-shades-roller-shades-love-14-jpg",
         "Living room with two windows fitted with light fabric roller shades lowered partway, gray drapery "
         "panels on a black rod and a white sofa below",
         "Light filtering roller shades under drapery panels. The shade does the work and the drapery frames "
         "the window.")),
   sub("Roman shades",
     p("One piece of fabric trained into folds. Flat folds read tailored and modern, relaxed folds curve softly "
       "for a traditional room, and banded Romans add a strip of contrasting fabric. The liner decides what a "
       "Roman shade does: a privacy liner stops silhouettes after dark, and a blackout liner darkens a bedroom. "
       "Unlined Romans are a daytime treatment.")),
   sub("Cellular or honeycomb shades",
     p("Fabric folded into hollow cells that hold a pocket of air against the glass. That air slows summer heat "
       "coming in and winter warmth going out. Single-cell shades are slimmer when raised; double-cell shades "
       "insulate more and suit big glass and older single-pane windows. Top-down bottom-up versions let you "
       "lower the top for daylight while the bottom stays closed."),
     fig("honeycomb-shades-honeycomb-shades-tdbu-jpg",
         "Wide bedroom window with a white cellular shade covering the lower part of the glass and trees "
         "visible through the open top",
         "A cellular shade covering the lower part of a bedroom window, with the top of the glass open.")),
   sub("Dual and zebra shades",
     p("Two fabrics on one headrail. A dual shade pairs a sheer or solar layer for daytime with a "
       "room-darkening layer for night. A zebra or banded shade alternates sheer and solid stripes: line the "
       "bands up to see out, offset them for privacy."),
     fig("banded-shades-banded-shades-010-jpg",
         "Two windows fitted with banded zebra shades in alternating sheer and solid stripes behind a gray "
         "sofa",
         "Banded shades with the sheer and solid stripes offset for privacy.")),
   sub("Woven shades",
     p("Bamboo, rattan, jute and natural grasses woven into a shade with real texture. They are not cloth in the "
       "strict sense, but they fill the same role and filter light into a warm, dappled glow. Unlined, the "
       "natural gaps in the weave let some light and view through, so add a privacy or blackout liner where "
       "you need cover after dark."),
     fig("woven-wood-shades-woven-wood-shades-034-jpg",
         "Dining room with a woven wood shade on a window above a long wooden table, a lake view through the "
         "window beside it",
         "A woven shade in a dining room, where the natural texture suits the room.")),
   sub("Panel tracks and drapery",
     p("For sliding glass doors and wide window walls, panel track shades use wide fabric panels that glide "
       "along a track and stack to one side. They are the usual replacement for vertical blinds. Drapery is the "
       "softest cloth option of all, and most designed rooms layer drapery over a working shade.")))
 + sec("Light control: sheer, light filtering and blackout",
   li("<strong>Solar screen and sheer:</strong> an open weave that cuts glare and keeps the view. The openness "
      "factor is the percentage of the weave that is open. A lower percentage blocks more sun and gives more "
      "daytime privacy; a higher one keeps more of the view.",
      "<strong>Light filtering:</strong> soft, even daylight with privacy during the day.",
      "<strong>Room darkening and blackout:</strong> fabrics that block essentially all light. The fabric is "
      "rarely the problem; the edges are. An inside mount always leaks a little light at the sides, so real "
      "darkness needs an outside mount with overlap, side channels, or drapery over the top."),
   p("One point surprises people: solar shades do not give privacy at night. A weave that gives complete "
     "daytime privacy goes see-through once it is dark outside and the lights are on inside. Rooms that need "
     "privacy after dark need a blackout fabric, a dual shade or a layered treatment. See <a "
     "href=\"/solar-shades-vs-blackout-shades\">solar shades vs blackout shades</a> for the full comparison."))
 + sec("Choosing a fabric for each room",
   li("<strong>Bedrooms:</strong> blackout roller shades with side channels, blackout cellular shades, or Roman "
      "shades with a blackout liner.",
      "<strong>Living rooms:</strong> light filtering or solar fabrics that soften the sun without closing the "
      "room off.",
      "<strong>West-facing rooms:</strong> a solar shade with a tighter openness, or a cellular shade if heat "
      "rather than glare is the problem.",
      "<strong>Street-facing rooms:</strong> dual shades, so the sheer layer keeps light in by day and the solid "
      "layer closes things down at night.",
      "<strong>Kitchens:</strong> a wipeable fabric mounted clear of the splash zone. Over a sink or stove, faux "
      "wood or composite blinds handle steam better.",
      "<strong>Bathrooms and laundry rooms:</strong> usually faux wood or composite, since steam is hard on "
      "fabric. See <a href=\"/what-type-of-blinds-should-you-use-in-a-bathroom\">blinds for bathrooms</a>.",
      "<strong>Sunrooms and dining rooms:</strong> woven shades for texture, or cellular shades where the glass "
      "gets hot."),
   fig("roller-shades-roller-shades-090-jpg",
       "Living room with light fabric roller shades lowered on three windows, drapery panels at the sides and a "
       "tan leather sofa",
       "Fabric roller shades lowered across a living room, with daylight still coming through."))
 + sec("Cloth blinds and Texas heat",
   p("Fabric can do a lot against Texas sun. Solar shades cut glare and heat at the glass while keeping the "
     "view, which is the problem a west-facing window creates in summer. Cellular shades trap air at the window "
     "and slow heat on the way in, with the biggest difference on west and south glass."),
   p("For a covered patio or a wall that takes the full afternoon sun, an exterior shade stops the heat before "
     "it reaches the glass at all. <a href=\"/interior-vs-exterior-shades-for-texas-sun\">Interior vs exterior "
     "shades for Texas sun</a> explains when that is worth it."))
 + sec("Inside or outside mount",
   p("An inside mount sits within the window frame and shows off the trim, but it needs enough depth for the "
     "shade and it always leaks a little light at the edges. An outside mount covers the frame and overlaps the "
     "opening, which blocks more light at the sides and can make a window look larger. For a bedroom that needs "
     "to be truly dark, plan an outside mount, side channels, or drapery over the shade. See <a "
     "href=\"/inside-mount-vs-outside-mount-blinds\">inside mount vs outside mount</a> for how to decide."))
 + sec("Layering fabric shades with drapery",
   p("Many finished rooms use two layers: a shade that does the work and drapery that frames the window. A sheer "
     "or light filtering shade handles daytime glare, and blackout drapery closes the room at night, or the "
     "reverse. Mounting the drapery rod high and wide adds height and keeps the panels off the glass when they "
     "are open."))
 + sec("Cords, motors and safety",
   p("Cordless lift is standard on most fabric shades now, and it is the safe choice for any room a child uses. "
     "Motorized shades remove the cord entirely and suit tall, wide or hard-to-reach windows. A whole wall of "
     "roller shades can run from one remote or on a schedule. See <a href=\"/are-motorized-blinds-worth-it\">"
     "are motorized blinds worth it</a>."))
 + sec("Caring for fabric shades",
   p("Most fabric shades need little more than regular dusting with a soft brush or a vacuum on low with a "
     "brush attachment. Spot clean marks gently rather than soaking the fabric, and check the care guidance for "
     "your specific fabric before using any cleaner. Step-by-step guides: <a "
     "href=\"/how-to-clean-roller-shades-and-solar-screens\">cleaning roller shades and solar screens</a> and <a "
     "href=\"/how-to-clean-roman-shades\">cleaning Roman shades</a>."),
   p("If you have pets that jump at the window or scratch, a fabric shade within their reach will show wear. "
     "<a href=\"/pet-friendly-blinds-scratch-resistant\">Pet-friendly blinds</a> covers what holds up better."))
 + sec("What sets the price of cloth blinds",
   li("Size of each window",
      "The type of shade: roller, Roman, cellular, dual or woven",
      "The fabric and any liner, such as privacy or blackout",
      "Single or double cells on cellular shades",
      "Inside or outside mount, and side channels for blackout",
      "Cordless or motorized lift"),
   p("Every shade is built to the measured window, so a real number comes from a visit. " + CONSULT))
 + sec("See fabric samples in your own light",
   p("Fabric looks different in a showroom, on a screen and at your window at five in the afternoon. Your local "
     "team brings samples to hold up against your trim and walls in your own light. Roller shade pages for "
     "some of the cities we serve: " + local_links("roller-shades", ["dallas-tx", "fort-worth-tx", "plano-tx",
     "austin-tx", "waco-tx", "the-woodlands-tx"]) + ". Every other city is on the <a "
     "href=\"/areas-we-serve\">service areas page</a>.")),
 faqs=[
  ("What are cloth blinds called?",
   "Fabric shades. The common types are roller shades, Roman shades, cellular or honeycomb shades, dual or "
   "zebra shades, and woven shades. Roller blinds and roller shades are the same product."),
  ("Are cloth blinds good for bedrooms?",
   "Yes, in a blackout fabric. Blackout roller shades with side channels, blackout cellular shades or Roman "
   "shades with a blackout liner all darken a bedroom; an outside mount reduces light at the edges."),
  ("Do fabric shades give privacy at night?",
   "Light filtering and blackout fabrics do. Solar and sheer weaves do not: they become see-through when the "
   "lights are on inside after dark."),
  ("Do fabric blinds help with heat?",
   "Solar shades cut glare and heat at the glass, and cellular shades trap air at the window to slow heat "
   "transfer. Both help most on west and south windows."),
  ("Should I choose cloth blinds or wood blinds?",
   "Fabric for soft light, blackout or a clean look when raised. Wood or faux wood blinds when you want tilting "
   "slats. Faux wood is the better choice in steamy rooms such as bathrooms."),
 ],
 related=[("Solar Shades vs Blackout Shades", "/solar-shades-vs-blackout-shades"),
          ("Single Cell vs Double Cell Shades", "/single-cell-vs-double-cell-shades"),
          ("Roman Shade Fold Styles", "/roman-shade-fold-styles-guide"),
          ("Zebra Shades vs Roller Shades", "/zebra-shades-vs-roller-shades")],
)


# ---------------------------------------------------------------------------
post(
 slug="pet-friendly-blinds-scratch-resistant",
 date="2026-12-08",
 title="Pet-Friendly Blinds: What Holds Up to Dogs and Cats",
 desc="The best blinds for homes with dogs and cats: scratch-resistant faux wood, plantation shutters, "
      "cordless and motorized lifts, and pet cleanup tips.",
 hero="shutters-shutters-058-jpg",
 hero_alt="Bay window with white plantation shutters on all three sections, louvers open, and a cream "
          "armchair in the middle of the bay",
 body=
 p("<strong>Short answer:</strong> faux wood blinds and plantation shutters hold up best in homes with dogs "
   "and cats. Faux wood stands up to scratching and moisture better than real wood, and shutters have solid "
   "panels with no cords at all. Choose cordless or motorized lifts everywhere a pet can reach, and keep fabric "
   "shades for windows your pets do not jump at, or raise them out of reach.",
   "Pets are hard on window treatments in predictable ways. A dog bends slats checking the street, a cat climbs "
   "or bats at a cord, and noses and paws leave marks on the lower part of every window they can reach. This "
   "guide covers which materials last, what to do about cords, and how to plan each room around the animals "
   "that live in it.")
 + sec("What pets actually do to blinds",
   li("<strong>Dogs at the window:</strong> pushing through slats to see out, which bends thin slats and "
      "leaves nose prints on the glass and the blind.",
      "<strong>Scratching:</strong> paws at the bottom of a blind or shade, which wears fabric and marks soft "
      "materials.",
      "<strong>Cats:</strong> climbing, jumping onto sills and playing with anything that hangs, including "
      "cords and loose fabric.",
      "<strong>Hair and dust:</strong> fur collects on slats and fabric, especially near the floor and on sills "
      "where pets sleep."),
   p("Knowing which of these happen in your home decides more than any product list. A calm older dog and a "
     "young dog who barks at every passing car need different windows."))
 + sec("Materials that hold up to pets",
   sub("Plantation shutters",
     p("Shutters are the sturdiest option. The louvers sit in solid panels inside their own frame, there are no "
       "cords by design, and the panels hold up in homes with pets. Composite shutters also handle moisture, "
       "which matters near water bowls and in laundry rooms. A divider rail lets you keep the lower louvers "
       "closed while the top ones stay open for light."),
     p("<a href=\"/products/plantation-shutters\">Plantation shutters</a> cost more per window than blinds, so "
       "many homes put them on the windows pets use most and blinds elsewhere.")),
   sub("Faux wood blinds",
     p("Faux wood is the practical choice for most pet owners. It stands up to scratching and moisture better "
       "than real wood, the slats resist bending, cracking and warping, and moisture does not hurt them, which "
       "means they can be washed. It also looks close enough to real wood that only the slat ends give it away."),
     fig("blinds-blinds-016-jpg",
         "Room with three tall windows fitted with white blinds under a wood plank ceiling, the slats tilted "
         "open to a green yard",
         "White blinds on three tall windows. Tilted slats let light in without opening the room to the "
         "yard.")),
   sub("Real wood blinds",
     p("Real wood is beautiful, but it is softer than faux wood and shows scratches and chew marks. In a home "
       "with pets, save it for rooms the animals do not use, such as a formal dining room or a study.")),
   sub("Fabric shades",
     p("Roller, Roman and cellular shades work in pet homes when the fabric is out of reach. A shade raised "
       "above the sill, or one on a window your pets never jump at, lasts well. A fabric panel hanging where a "
       "dog stands or a cat climbs will collect hair and show scratches. A smooth roller shade is easier to wipe "
       "than a textured weave.")))
 + sec("Cords, cats and safety",
   p("Cords are the biggest safety issue for pets and children alike. Cordless lift is now standard on most "
     "blinds and shades, and it is the baseline for any room where a pet or a child spends time. Motorized "
     "treatments remove the cord entirely and suit high windows, where a cordless lift is still awkward to "
     "reach."),
   p("Cord cleats and tie-downs reduce the risk on older blinds, but they only work if someone wraps the cord "
     "every time. Replacing corded blinds with cordless or motorized ones removes it. <a "
     "href=\"/solutions/child-and-pet-safe\">Child and pet safe window treatments</a> covers the options in more "
     "detail."),
   p("When you walk the house, check three things: every room a pet or child sleeps or plays in, where "
     "furniture sits, since a chair or bed can put a higher window within reach, and older blinds in other "
     "rooms that still have cords. Those are the windows to fix first."),
   fig("roller-shades-roller-shades-motorized-remote-good-c-jpg",
       "Hand holding a white shade remote in front of a sunroom with dark roller shades lowered on a row of "
       "windows above a gray sectional",
       "Motorized roller shades in a sunroom. No cords for a pet or a child to reach."))
 + sec("Planning each room around your pets",
   li("<strong>The window your dog watches from:</strong> shutters or faux wood blinds. If your dog needs the "
      "view, plan for it: a shutter with the lower louvers tilted open, or a shade that raises fully, holds up "
      "better than slats a dog pushes through every day.",
      "<strong>Sliding doors with pet traffic:</strong> panel track shades stack to the side, sized so the "
      "stack clears the walkway. See <a href=\"/vertical-blind-alternatives-for-sliding-glass-doors\">vertical "
      "blind alternatives for sliding glass doors</a>.",
      "<strong>Rooms with cats:</strong> cordless or motorized everything, and shutters on windows with deep "
      "sills that cats sleep on.",
      "<strong>Kitchens and laundry rooms with water bowls:</strong> faux wood or composite, which handle "
      "splashes and humidity.",
      "<strong>Bedrooms where pets sleep:</strong> blackout fabric shades work well if they sit above the bed "
      "and out of reach; otherwise faux wood or shutters.",
      "<strong>Front rooms:</strong> faux wood or shutters keep the street view consistent even if a dog has "
      "favorite windows."),
   fig("shutters-shutters-066-jpg",
       "Bedroom window fitted with white plantation shutters, upper and lower louvers open, a quilt on the bed "
       "and coats on wall hooks",
       "Shutters in a bedroom. The panels stay sturdy around pets and have no cords."))
 + sec("Shutters or faux wood: how to choose",
   li("<strong>Choose shutters</strong> for the windows pets use most, front windows you want to look the same "
      "from the street, and wide or tall windows where sturdiness matters.",
      "<strong>Choose faux wood</strong> to cover more windows on the same budget, for kitchens, bathrooms and "
      "laundry rooms, and wherever you want slats you can wash.",
      "<strong>Mix them</strong> in one color so the house looks consistent: shutters where pets are hardest on "
      "the windows, faux wood blinds in the other rooms."),
   p("Both are measured and built to the opening, so the fit is tight and there is less for a paw to catch "
     "on at the edges."))
 + sec("Cleaning up after pets",
   p("<strong>Faux wood blinds:</strong> dust weekly to keep fur from building up, and wipe nose prints and paw "
     "marks with a damp cloth and a mild cleaner. Faux wood tolerates moisture, so it can be washed."),
   p("<strong>Plantation shutters:</strong> close the louvers flat, dust both sides, and wipe with a barely damp "
     "cloth when needed. See <a href=\"/how-to-clean-plantation-shutters\">how to clean plantation shutters</a>."),
   p("<strong>Fabric shades:</strong> use a soft brush or a vacuum on low with a brush attachment to lift hair. "
     "Spot clean marks gently rather than soaking the fabric."),
   fig("blinds-blinds-017-jpg",
       "Kitchen with white cabinets, a white blind on the window above the sink and a quartz counter",
       "A blind over a kitchen sink, where a washable slat makes cleanup easy."))
 + sec("Keeping pets from damaging blinds",
   p("A few habits help any window treatment last. Give your dog a spot with a view, such as a raised bed by a "
     "window with shutters, so it does not push through the blinds to see out. Keep blinds raised on the "
     "windows your dog guards most, or tilt the slats so the view is open. Move climbing furniture away from "
     "windows a cat likes, and keep any remaining cords wrapped and out of reach. For more on dogs specifically, "
     "see <a href=\"/top-10-dog-proof-window-blinds-durable-and-pet-friendly\">dog-proof window blinds</a>."))
 + sec("Colors that hide fur and nose prints",
   p("Very dark slats show dust and light-colored fur, and bright white shows dirt from noses and paws. "
     "Off-white and soft neutral shades matched to the trim tend to hide everyday marks best. If your dog has a "
     "dark coat, a darker neutral may hide hair better than white. Hold samples against your trim and look at "
     "them in daylight before you decide."))
 + sec("Bringing home a new puppy or kitten",
   p("Young animals are the hardest on window treatments. While they are learning, keep blinds raised on the "
     "windows they can reach, wrap or remove any remaining cords, and move furniture they could use to climb "
     "toward a window. When you plan new treatments, choose for the grown animal and the habits you expect, "
     "with cordless or motorized lifts throughout."))
 + sec("Questions to ask at the consultation",
   li("Which windows do your pets use, and how?",
      "Faux wood or shutters on those windows, and what elsewhere?",
      "Cordless or motorized in every room a pet or child uses?",
      "Which lift and mount keep fabric shades out of reach?",
      "Which colors hide fur and nose prints best against your trim?"),
   p("Bring these to the visit and your team can plan the house room by room."))
 + sec("What sets the price",
   li("Size of each window",
      "Material: shutters, faux wood, real wood or fabric",
      "Cordless or motorized lift",
      "Inside or outside mount",
      "How many windows you cover"),
   p("Many pet owners put shutters or faux wood on the windows pets use and fabric shades in rooms they do not. "
     + CONSULT))
 + sec("Find your local team",
   p("Faux wood blind pages for some of the cities we serve: " + local_links("faux-wood-blinds", ["dallas-tx",
     "fort-worth-tx", "frisco-tx", "austin-tx", "round-rock-tx", "conroe-tx"]) + ". Plantation shutter pages: "
     + local_links("plantation-shutters", ["plano-tx", "southlake-tx", "georgetown-tx", "the-woodlands-tx"])
     + ". Every other city is on the <a href=\"/areas-we-serve\">service areas page</a>.")),
 faqs=[
  ("What are the best blinds for dogs?",
   "Faux wood blinds and plantation shutters. Faux wood stands up to scratching and moisture better than real "
   "wood, and shutters have solid panels and no cords."),
  ("Are faux wood blinds scratch resistant?",
   "They stand up to scratching better than real wood, and the slats resist bending, cracking and warping. "
   "They can also be washed, which helps with nose prints and paw marks."),
  ("Are fabric shades OK with cats?",
   "Yes, if the fabric is out of reach and the lift is cordless or motorized. A fabric panel a cat can climb or "
   "bat at will show wear."),
  ("Are cordless blinds safer for pets?",
   "Yes. With no cord to chew or tangle in, cordless and motorized blinds remove the main hazard. Cord cleats "
   "only help if someone wraps the cord every time."),
  ("How do I stop my dog from ruining my blinds?",
   "Give the dog a window spot with a clear view, keep blinds raised or slats tilted open on the windows it "
   "guards, and choose faux wood or shutters for those windows."),
 ],
 related=[("Dog-Proof Window Blinds", "/top-10-dog-proof-window-blinds-durable-and-pet-friendly"),
          ("Faux Wood vs Real Wood Blinds", "/faux-wood-vs-real-wood-blinds"),
          ("Are Plantation Shutters Worth It?", "/are-plantation-shutters-worth-it"),
          ("How to Clean Plantation Shutters", "/how-to-clean-plantation-shutters")],
)


def main(preview_only=False):
    bad = A.lint(POSTS)
    if bad:
        print("\n".join(bad))
        sys.exit("articles_dec8: lint failed")
    for ps_ in POSTS:
        print(f"{ps_['date']}  {ps_['slug']}  {A.words(ps_)} words  title {len(ps_['title'])}  desc {len(ps_['desc'])}")
    if preview_only:
        return
    q = json.load(open("data/post-queue.json"))
    by = {x["slug"]: x for x in q}
    for ps_ in POSTS:
        entry = by.get(ps_["slug"])
        if entry and entry.get("published"):
            continue
        open(f"data/queued-posts/{ps_['slug']}.html", "w").write(A.render(ps_))
        rec = {"slug": ps_["slug"], "title": ps_["title"], "desc": ps_["desc"], "date": ps_["date"],
               "img": A.L + ps_["hero"] + ".webp", "published": False}
        if entry:
            entry.update(rec)
        else:
            q.append(rec)
    json.dump(q, open("data/post-queue.json", "w"), indent=1)


if __name__ == "__main__":
    main(preview_only="--preview" in sys.argv)
