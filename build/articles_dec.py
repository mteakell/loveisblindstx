"""Four territory buying guides, first week of December 2026.

One product per franchise territory, picked from Search Console queries
(Aug 22 - Nov 21 2026) where the site already shows on pages 2-3:
  DFW            motorized shades     "motorized shades fort worth/keller/
                                      southlake/coppell", "electric shades"
  North Texas    plantation shutters  "shutters plano/mckinney/irving"
  Austin         exterior shades      "exterior shades austin" (pos ~16),
                                      "exterior roller shades georgetown"
  North Houston  blinds               new territory, no data yet; blinds
                                      autocomplete for The Woodlands
Sub-questions from Google autocomplete (Ubersuggest, Dec 1 2026).

Each guide links to every product-city page in its territory, which is
how these posts help the 945 local pages: those pages sit around
positions 6-30 and gain from contextual internal links.

Facts trace to the product pages and build/products_spec.py (motor power
options, battery charge life and USB charging, Wi-Fi behaviour, groups set
on install day; shutter materials, 2.5-4.5 inch louvers, hidden tilt rods,
three-point measuring, frame depth, doors and arches, timeline confirmed
on the quote; patio openness by direction, motorized for wide spans and
wind, track-guided edges and insects, retract in high wind; blind
materials by room, slat sizes, built to the sixteenth, old blinds hauled
away). No prices, no lead times, no guarantee or warranty claims (removed
site-wide Nov 23 2026). Owners are not named (Danny's naming preference;
kept consistent across all four). Photos are real installs from
images/lib, viewed before alts and captions were written; snow and garage
screen shots skipped.

Run: python3 build/articles_dec.py [--preview]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import articles_nov as A
from articles_nov import p, fig
from newposts import li, sec, sub
import territory as T

POSTS = []
CITIES = json.load(open("data/tx.json"))["cities"]


def post(**kw):
    POSTS.append(kw)


def fmt(ph):
    d = "".join(c for c in ph or "" if c.isdigit())
    return f"({d[:3]}) {d[3:6]}-{d[6:]}" if len(d) == 10 else ""


def city_links(terr, prod_slug, note=""):
    """Links to every product-city page in one territory, with the local number."""
    items = []
    for c in CITIES:
        if T.of(c["slug"])["key"] != terr or c.get("hub"):
            continue
        if not os.path.exists(f"{prod_slug}-{c['slug']}.html"):
            continue
        ph = fmt(c.get("phone"))
        label = c["label"] + (" (W 7th Ave)" if c["slug"].startswith("w-7th") else "")
        items.append(f'<a href="/{prod_slug}-{c["slug"]}">{label}</a>'
                     + (f', <a href="tel:+1{"".join(x for x in c["phone"] if x.isdigit())}">{ph}</a>' if ph else ""))
    assert items, (terr, prod_slug)
    return li(*items)


CONSULT = ("The consultation is free. Your local team brings samples to the house, measures every opening "
           "and gives you a written quote with installation included, and the team that measures is the team "
           "that installs.")


# ---------------------------------------------------------------------------
post(
 slug="motorized-shades-fort-worth-dfw-guide",
 date="2026-12-02",
 title="Motorized Shades in Fort Worth and DFW: A Buyer's Guide",
 desc="Motorized shades for Fort Worth, Keller, Southlake and the Mid-Cities: which windows to motorize, "
      "battery or hardwired power, controls and cost factors.",
 hero="roller-shades-roller-shades-245-jpg",
 hero_alt="Two-story living room with tall windows, dark shades lowered on the lower glass, arched "
          "windows above and a pool visible outside",
 body=
 p("<strong>Short answer:</strong> motorize the windows you cannot reach, the ones too wide or heavy to "
   "work by hand, and the ones you want closing on a schedule against the afternoon sun. In most DFW "
   "homes that is three to six openings. Battery motors are the easiest retrofit, hardwired motors suit a "
   "remodel, and solar charging keeps sunny windows topped up. The price depends on how many openings "
   "you motorize, the power option and the shade itself.",
   "This guide is written for homeowners in Fort Worth, Keller, Southlake, Colleyville, Grapevine, "
   "Coppell, Bedford, Euless, Hurst and the rest of the area served by Love Is Blinds DFW. It covers "
   "which windows to motorize first, how each power option works, how you control the shades day to day "
   "and what goes into the quote. Your city's page and local number are at the bottom.")
 + sec("Where motorized shades earn their place",
   p("Motorization is worth the most on a handful of specific windows. Plenty of DFW homes have a "
     "two-story living room or entry with a row of windows above the first-floor glass. Those windows "
     "usually stay covered or uncovered all year because nobody wants to climb a ladder to change them. "
     "Put a motor on them and they open in the morning and close when the sun comes around."),
   p("The second group is wide glass. A bank of windows across the back of the house, or a pair of tall "
     "windows beside a fireplace, is heavy to raise by hand and awkward to keep even. One button raises "
     "the whole wall to the same height."),
   p("The third group is west-facing rooms. Texas afternoon sun pours into west windows in summer and heats "
     "the room. A schedule closes those shades before the hottest part of "
     "the day whether anyone is home or not."),
   fig("roller-shades-roller-shades-motorized-remote-good-a-jpg",
       "Hand holding a white shade remote in front of tall living room windows with the shades lowered",
       "One remote runs a whole wall of shades. Your local team groups them on install day."))
 + sec("The windows to motorize first",
   li("<strong>High windows:</strong> clerestory and second-story windows in two-story rooms. See "
      "<a href=\"/solutions/tall-and-two-story-windows\">tall and two-story windows</a>.",
      "<strong>Wide spans:</strong> anything too heavy or too wide to lift comfortably by hand.",
      "<strong>West and south glass:</strong> rooms you want closed against the sun on a schedule. See "
      "<a href=\"/solutions/heat-and-glare\">heat and glare solutions</a>.",
      "<strong>Bedrooms:</strong> shades that close at night and open at a set time in the morning.",
      "<strong>Kids' rooms and play areas:</strong> no cords at all. See "
      "<a href=\"/solutions/child-and-pet-safe\">child and pet safe window treatments</a>."),
   p("Everything else can stay manual or cordless. You do not need a motor on every window to get the "
     "benefit, and a walk-through usually shows which openings are worth it. If you are still deciding "
     "whether to motorize at all, <a href=\"/are-motorized-blinds-worth-it\">are motorized blinds worth "
     "it</a> covers that question in more depth."))
 + sec("Battery, hardwired or solar power",
   sub("Battery",
     p("Battery motors are the simplest retrofit because they need no electrician and no new wiring. A "
       "charge typically lasts several months to a year, depending on the size of the window and how "
       "often the shade moves. You recharge it with a USB cable at the headrail.")),
   sub("Hardwired",
     p("Hardwired motors run on house power, so there is nothing to recharge. They make the most sense "
       "during a build or remodel, while walls are open and an electrician is already on site.")),
   sub("Solar charged",
     p("A small solar panel keeps the battery topped up. It suits sunny windows, and the windows most "
       "worth motorizing in Texas tend to be the sunny ones.")),
   p("Many homes use more than one. A remodeled living room might be hardwired while the bedrooms use "
     "batteries. The full comparison is in <a href=\"/battery-vs-hardwired-vs-solar-motorized-shades\">"
     "battery vs hardwired vs solar motorized shades</a>."))
 + sec("How you control them",
   p("Motorized shades run on a remote, a wall switch, an app, a voice assistant or a schedule. Shades "
     "can be grouped so a whole room or a whole floor moves from one button, and your local team sets up "
     "those groups on install day."),
   p("In practice, the wall switch by the door gets used most. Apps and voice control are useful for "
     "schedules and for checking the house when you are away. If you already run a smart home system, "
     "tell your team which one at the consultation so compatibility is confirmed before anything is "
     "ordered. For app options, see <a href=\"/5-smart-apps-for-motorized-window-treatments\">smart apps "
     "for motorized window treatments</a>."),
   p("If the Wi-Fi goes down, battery motors keep working from the remote. Features that depend on a hub "
     "or voice assistant come back when the network does."))
 + sec("Schedules and groups that work in DFW homes",
   p("A schedule is where motorization pays off day to day. A few setups homeowners use most:"),
   li("<strong>West rooms in summer:</strong> lower the west-facing shades in early afternoon and raise "
      "them again after sunset.",
      "<strong>Bedrooms:</strong> open at the time you want to wake up, close at dusk.",
      "<strong>Front of the house:</strong> lower the street-facing shades together in the evening for "
      "privacy.",
      "<strong>Two-story rooms:</strong> group the high windows with the windows below so the whole wall "
      "moves as one.",
      "<strong>Away from home:</strong> run the normal schedule so the house looks lived in."),
   p("Schedules are easy to change later from the app, so it is fine to start simple and adjust after a "
     "few weeks of living with them."))
 + sec("Planning motorized shades for two-story windows",
   p("High windows need a little extra planning. Choose the same fabric for the upper and lower windows so "
     "the wall looks like one design when the shades are down. Solar charging suits high windows that get "
     "sun, since nobody wants to reach them to charge a battery. Put a wall switch where you actually "
     "walk past, such as the bottom of the stairs or the door to the room, and group the upper and lower "
     "shades so one press moves them all."),
   p("If the windows face west, decide if the high shades should come down every afternoon. That one "
     "schedule does a lot of the work of keeping a tall room comfortable."))
 + sec("Which shades can be motorized",
   p("Roller and solar shades are the most common choice, but honeycomb shades, woven wood shades, dual "
     "shades and drapery tracks all motorize. The motor sits inside the headrail, so a motorized shade "
     "looks the same as its manual version without the cord. Blinds can also have motorized lifts."),
   li("<a href=\"/products/roller-shades\">Roller shades</a> and solar shades for glare and view",
      "<a href=\"/products/honeycomb-shades\">Honeycomb shades</a> for bedrooms and insulation",
      "<a href=\"/products/woven-wood-shades\">Woven wood shades</a> for natural texture",
      "<a href=\"/products/dual-shades\">Dual shades</a> for alternating sheer and solid bands",
      "<a href=\"/services/drapery-installation\">Drapery</a> on a motorized track across wide glass"),
   fig("smart-drapes-smart-drapes-008-jpg",
       "Bedroom with a wood beamed ceiling, cream drapery along one wall and a shade lowered on the "
       "patio door",
       "Drapery on a track along one wall, with a shade on the patio door."))
 + sec("What sets the price of motorized shades",
   p("Motorization is priced per opening, so the number of windows you motorize matters most. The other "
     "factors:"),
   li("Power option: battery, hardwired or solar charged",
      "The shade itself, since the motor moves whatever fabric or blind you choose",
      "Width and weight, which decide motor sizing on large spans",
      "Controls: remotes, wall switches, a hub, or app and voice control",
      "How many openings are grouped together"),
   p("Because every shade is built to your openings, a real number comes from measuring the windows. "
     "For more on what drives the total, read <a href=\"/motorized-blinds-cost-is-motorization-worth-it\">"
     "motorized blinds cost</a>."))
 + sec("Motorized patio shades",
   p("Motorization also matters outside. A large exterior shade over a covered patio is heavy to crank by "
     "hand, and a motor brings it up much faster when the wind picks up, which protects the fabric. "
     "Exterior shades should be retracted in high wind, and your team covers wind guidance for your patio "
     "at the consultation. See <a href=\"/motorized-patio-shades-for-texas-patios\">motorized patio "
     "shades for Texas patios</a> and the <a href=\"/products/exterior-patio-shades\">exterior patio "
     "shades</a> page."))
 + sec("Safety for kids and pets",
   p("Motorized shades have no looped cords for children or pets to get caught in. Motorized and cordless "
     "treatments are the safety standard we recommend for every family home, and a motor is often the "
     "simplest way to make a large window cord free."))
 + sec("What happens at the consultation",
   p("Your local team walks the house with you and marks which openings are worth motorizing and which "
     "can stay manual. They bring fabric samples, measure every window, check where power is available "
     "and talk through control options. " + CONSULT),
   p("On install day, the shades are hung, paired and programmed before the team leaves, including any "
     "groups and schedules. If a motor needs reprogramming later, you call the same local team that "
     "installed it. For a step-by-step view, see <a href=\"/what-happens-at-a-free-in-home-consultation\">"
     "what happens at a free in-home consultation</a>."))
 + sec("Motorized shades by city in DFW",
   p("Each page below covers motorized shades for that city, with the local phone number and booking "
     "form."),
   city_links("dfw", "motorized-shades"),
   p("Outside these cities? The <a href=\"/areas-we-serve\">service areas page</a> lists every team in "
     "Texas.")),
 faqs=[
  ("How many windows should I motorize?",
   "Usually three to six: the windows you cannot reach, the ones too wide or heavy to work by hand, and "
   "any you want on a schedule. The rest can stay manual or cordless."),
  ("How long do motorized shade batteries last?",
   "Typically several months to a year per charge, depending on the window size and how often the shade "
   "moves. Recharging is a USB cable at the headrail."),
  ("Do motorized shades work if the Wi-Fi goes out?",
   "Battery motors keep working from the remote. Features that run through a hub or voice assistant come "
   "back when the network does."),
  ("Can I motorize only some of my shades?",
   "Yes. Most homes motorize a few key openings and keep the rest manual or cordless, with matching "
   "fabric so the room still looks consistent."),
  ("Do motorized shades work with smart home systems?",
   "App and voice control are available. Tell your team which system you use at the consultation so "
   "compatibility is confirmed before you order."),
 ],
 related=[("Battery vs Hardwired vs Solar Motorized Shades", "/battery-vs-hardwired-vs-solar-motorized-shades"),
          ("Are Motorized Blinds Worth It?", "/are-motorized-blinds-worth-it"),
          ("Motorized Patio Shades for Texas Patios", "/motorized-patio-shades-for-texas-patios"),
          ("Smart Apps for Motorized Window Treatments", "/5-smart-apps-for-motorized-window-treatments")],
)


# ---------------------------------------------------------------------------
post(
 slug="plantation-shutters-plano-frisco-mckinney",
 date="2026-12-03",
 title="Plantation Shutters in Plano, Frisco and McKinney: A Guide",
 desc="Plantation shutters for Plano, Frisco, McKinney and North Texas homes: hardwood or composite, "
      "louver sizes, frames, doors, arches and cost factors.",
 hero="shutters-shutters-109-jpg",
 hero_alt="Breakfast nook with white plantation shutters on three windows, louvers open, a round glass "
          "table and a pendant light",
 body=
 p("<strong>Short answer:</strong> choose hardwood shutters for dry living areas where the finish "
   "shows, and composite for kitchens, bathrooms and windows that take hard sun. Pick a louver size from "
   "2.5 to 4.5 inches based on the view and the size of the window, and let the frame style handle "
   "openings that are out of square. Cost comes down to the size and number of openings, the material, "
   "the panel layout and any specialty shapes.",
   "This guide is for homeowners in Plano, Frisco, McKinney, Celina, Prosper, Sherman, Dallas, Highland "
   "Park, Irving and Las Colinas, the cities served by Love Is Blinds North Texas. It walks through the "
   "choices in the order they come up at a consultation, and ends with your city's page and local number.")
 + sec("Why shutters suit North Texas homes",
   p("A plantation shutter is a set of wide-louver panels hung in its own frame and built to fit one "
     "opening. Tilt the louvers and you control light precisely without opening the room to the street. "
     "Close them and the solid panels insulate against summer heat and winter drafts better than a blind "
     "does."),
   p("Shutters also stay with the house. Buyers see them as part of the property."
     " That is why many homeowners put shutters in the rooms that show, such as "
     "the front windows, living room and dining room, and use blinds or shades elsewhere. Many also phase "
     "the work, starting with the front of the house. If you are weighing shutters against other options, "
     "<a href=\"/are-plantation-shutters-worth-it\">are plantation shutters worth it</a> covers that "
     "decision."))
 + sec("Hardwood or composite, room by room",
   p("The material decision is made room by room. Hardwood is lighter, takes stain well and has real "
     "grain, so it belongs in dry living areas, studies and bedrooms where the finish is on display."),
   p("Composite handles moisture and hard sun without warping. That makes it the right material over a "
     "kitchen sink, in bathrooms and laundry rooms, and on west-facing walls that bake every afternoon. "
     "Many homes end up with both, painted to match so the house reads as one set."),
   fig("shutters-shutters-068-jpg",
       "Kitchen with white cabinets, a gray brick backsplash and white plantation shutters closed over the "
       "window above a dark farmhouse sink",
       "Shutters over a kitchen sink, where a moisture-resistant material earns its place."),
   p("For a closer comparison, read <a href=\"/real-wood-vs-faux-wood-shutters\">real wood vs faux wood "
     "shutters</a>."))
 + sec("Louver size and the view",
   p("Louvers run from 2.5 to 4.5 inches. Larger louvers mean fewer lines across the glass and a clearer "
     "view when they are open, which suits big windows and modern rooms. Smaller louvers suit smaller "
     "windows and more traditional rooms. Louver size also changes how much material goes into each "
     "panel, which affects the price."),
   p("You can also choose a hidden tilt rod for a cleaner look, in place of the rod that runs down the "
     "front of the louvers. <a href=\"/plantation-shutter-louver-sizes\">Plantation shutter louver "
     "sizes</a> covers the trade-offs in detail."))
 + sec("Panel styles",
   li("<strong>Full height panels:</strong> one run of louvers top to bottom. The cleanest look and the "
      "usual choice.",
      "<strong>Divider rail:</strong> a horizontal rail so the top and bottom louvers tilt separately, "
      "with light up high and privacy down low.",
      "<strong>Tier on tier:</strong> top and bottom panels that open separately, for tall windows.",
      "<strong>Cafe style:</strong> covers the lower half only, keeping privacy at eye level.",
      "<strong>Bay, angled and arched:</strong> each panel measured and built individually.",
      "<strong>Sliding and bypass panels:</strong> for patio doors and wide openings."))
 + sec("Frames, depth and out-of-square windows",
   p("A shutter is a rigid panel in a frame. It cannot flex to hide a crooked opening the way a fabric "
     "shade can, and houses that have settled for a few years are often wider at the top of a window "
     "than at the bottom. That is why every opening is measured in three places before a frame style is "
     "chosen."),
   p("Depth matters too. Every shutter needs a minimum depth for the louvers to rotate. If a window is "
     "shallow, the answer is a frame that projects from the opening, and the window can still "
     "take shutters."),
   fig("shutters-shutters-116-jpg",
       "Bay window with white plantation shutters on each angled section, louvers tilted open toward the "
       "yard",
       "A bay window. Each angled section is measured and built on its own."))
 + sec("Doors, sliders and arched windows",
   p("French doors take hinged panels, measured for swing and clearance so nothing binds against the "
     "handle. Sliding glass doors take bypass or bifold panels on a track. See <a "
     "href=\"/plantation-shutters-for-sliding-glass-doors\">plantation shutters for sliding glass doors"
     "</a> and <a href=\"/solutions/french-doors\">French doors and door glass</a>."),
   p("Arches, angles and other specialty shapes are measured on site and built individually. The <a "
     "href=\"/solutions/arched-and-specialty-windows\">arched and specialty windows</a> page shows the "
     "options."),
   fig("shutters-shutters-040-jpg",
       "Two-story entry with white shutters on the sidelights beside the front door and on the window at "
       "the top of the stairs",
       "Sidelights and a stair window fitted with shutters to match."))
 + sec("Shutters on west-facing windows",
   p("West windows take the hardest sun of the day. Composite holds up to that sun without warping, which "
     "is why it is the usual material on those walls. Tilt the louvers up or down to block direct sun while "
     "still letting light bounce in, and close them fully in the late afternoon to keep the heat out of "
     "the room."))
 + sec("Shutters, blinds or shades",
   p("Shutters cost more per window than blinds or most shades, so many homes mix them. Shutters go in the "
     "rooms that show and on windows where insulation matters. Faux wood blinds go in secondary rooms, and "
     "shades go where you want soft fabric, blackout or motorization on a wide span. Using one color "
     "across all of them keeps the house consistent from the street. <a "
     "href=\"/shutters-vs-blinds-which-is-right-for-your-home\">Shutters vs blinds</a> compares the two "
     "in more detail."))
 + sec("Where to start if you are phasing",
   p("Plenty of homeowners do shutters in stages. The usual order is the windows that face the street, "
     "then the main living areas, then bedrooms. Doing the front first means the house looks finished "
     "from outside right away, and the frame style and color you choose for those windows set the "
     "standard for the rest of the house. Ask for the whole house to be measured and quoted at the first "
     "visit, even if you only order part of it, so later rooms match."))
 + sec("Paint or stain",
   p("White suits most trim. Stained shutters suit rooms with wood "
     "floors, beams or cabinetry. Either way, the color is matched to your trim during the consultation, "
     "in your own light. <a href=\"/white-or-stained-plantation-shutter-finishes\">White or stained "
     "plantation shutters</a> goes through the choice room by room."))
 + sec("What sets the price of plantation shutters",
   li("Size of each opening, which drives material more than anything else",
      "Material: hardwood, composite or vinyl",
      "Louver size",
      "Frame style, and whether the opening is square enough for an inside fit",
      "Panel layout, since a wide window split into four panels costs more than one split into two",
      "Specialty shapes such as bays, arches and angles"),
   p("For a fuller breakdown, read <a href=\"/how-much-do-plantation-shutters-cost-in-texas\">how much "
     "plantation shutters cost in Texas</a>. Shutters take longer than a stock blind because they are "
     "built to your measurements, and the timeline is confirmed in writing on your quote."))
 + sec("Divider rails and hidden tilt rods",
   p("A divider rail splits each panel into a top and bottom section that tilt on their own. On a tall "
     "window facing the street, that lets you open the top louvers for daylight while the bottom stays "
     "closed for privacy. A hidden tilt rod moves the control to the back edge of the louvers, which "
     "leaves the front of the panel clean and gives a more modern look."))
 + sec("What to have ready for the consultation",
   li("A list of the rooms you want done now and the ones you might do later",
      "Which windows get the hardest afternoon sun",
      "Any French doors or sliding doors, and how they open",
      "Your trim color, and whether any rooms have wood trim or beams",
      "Arched or angled windows you want covered"),
   p("With that, your team can recommend materials and panel layouts room by room and quote the whole "
     "house in one visit."))
 + sec("Shutters in bedrooms",
   p("Closed shutters block most light, and the louvers let you open the top of a window for air and "
     "light without giving up privacy. In bedrooms facing a neighbor or the street, many homeowners choose "
     "a divider rail so the lower louvers can stay shut all day."))
 + sec("How shutters are measured and installed",
   p("Every opening is measured on site in three places, and the depth is checked before a frame style "
     "is chosen. Nothing is ordered from a photo. The shutters are then built to those measurements, and "
     "the same team that measured comes back to install them, hang the panels and adjust them so the "
     "louvers turn smoothly and the panels close evenly."))
 + sec("Keeping them looking new",
   p("Shutters are easy to care for. Close the louvers flat and dust both sides every week or two, and "
     "wipe them with a barely damp cloth a few times a year. The full routine for wood and composite is "
     "in <a href=\"/how-to-clean-plantation-shutters\">how to clean plantation shutters</a>."))
 + sec("Book a measure in North Texas",
   p("Love Is Blinds North Texas measures and installs shutters in the cities below. " + CONSULT),
   city_links("north", "plantation-shutters"),
   p("Other cities are on the <a href=\"/areas-we-serve\">service areas page</a>.")),
 faqs=[
  ("Are plantation shutters better than blinds?",
   "They insulate better when closed, last as part of the house and give precise light control. Blinds "
   "cost less per window, which is why many homes put shutters in the front rooms and blinds elsewhere."),
  ("Should I choose wood or composite shutters?",
   "Hardwood for dry living areas where the finish shows. Composite for kitchens, bathrooms, laundry "
   "rooms and west-facing windows, since it handles moisture and sun without warping."),
  ("What louver size is best?",
   "Larger louvers, up to 4.5 inches, give a clearer view on big windows. Smaller louvers suit small "
   "windows and traditional rooms."),
  ("Will shutters fit my windows?",
   "Almost always. Every shutter needs a minimum depth for the louvers to turn, and shallow openings get a "
   "frame that projects from the window."),
  ("How long do custom shutters take?",
   "Longer than stock blinds, because each shutter is built to your measurements. The timeline is "
   "confirmed in writing on your quote."),
 ],
 related=[("How Much Do Plantation Shutters Cost in Texas?", "/how-much-do-plantation-shutters-cost-in-texas"),
          ("Real Wood vs Faux Wood Shutters", "/real-wood-vs-faux-wood-shutters"),
          ("Plantation Shutter Louver Sizes", "/plantation-shutter-louver-sizes"),
          ("Plantation Shutters for Sliding Glass Doors", "/plantation-shutters-for-sliding-glass-doors")],
)


# ---------------------------------------------------------------------------
post(
 slug="exterior-shades-austin-round-rock-georgetown",
 date="2026-12-04",
 title="Exterior Shades in Austin, Round Rock and Georgetown",
 desc="Exterior patio shades for Austin, Round Rock, Georgetown and Taylor: openness, motorized or "
      "manual, track-guided screens, wind and what sets the price.",
 hero="exterior-patio-shades-exterior-patio-shades-023-jpg",
 hero_alt="Covered stone patio with outdoor seating and a dark mesh exterior shade lowered along one side, "
          "the pool and yard visible through it",
 body=
 p("<strong>Short answer:</strong> exterior shades block sun and heat outside the glass, before they "
   "reach a covered patio or the room behind it. Choose a tighter weave for west-facing patios and a more "
   "open one where the sun is gentler. Motorize anything wide, use track-guided screens if you want sealed "
   "edges against wind and insects, and retract the shades in high wind. Price depends on the span, the "
   "fabric, the motor and the track.",
   "This guide is for homeowners in Austin, Round Rock, Georgetown and Taylor, the area served by Love Is "
   "Blinds Austin. It covers how to choose fabric, controls and the type of shade for your patio, porch "
   "or outdoor kitchen. Your city's page and local number are at the end.")
 + sec("Why exterior shades beat interior blinds on a hot patio",
   p("An interior blind stops light after the sun has already come through the glass and heated the "
     "room. An exterior shade stops it before it gets there. On a west wall in a Central Texas summer, "
     "that difference decides if the patio is usable after lunch."),
   p("Shading the patio also shades the wall and the glass behind it, so the rooms on that side take less "
     "heat. Many homeowners buy patio shades for the outdoor space and then notice the difference in "
     "the living room. <a href=\"/interior-vs-exterior-shades-for-texas-sun\">Interior vs exterior shades "
     "for Texas sun</a> explains the comparison in more detail."))
 + sec("Choose openness for the way the patio faces",
   p("Openness is how much of the weave is open. A more open weave keeps more of the view and cuts glare. "
     "A tighter weave blocks more sun and gives more daytime privacy, but softens the view."),
   li("<strong>West-facing:</strong> takes the full afternoon sun and usually wants a tighter weave.",
      "<strong>North-facing:</strong> gentler light, so a more open weave keeps more of the view.",
      "<strong>Fabric color:</strong> darker fabrics reflect less light toward your eyes, so the view "
      "through them is clearer than through a light fabric with the same openness."),
   fig("exterior-patio-shades-exterior-patio-shades-037-jpg",
       "Covered deck with wood posts and shades lowered between them, open land visible through the "
       "fabric and outdoor chairs on the deck",
       "Shades lowered between the posts. The fabric cuts the glare and keeps the view."),
   p("Samples look different in the shade of a porch than in a showroom, so hold them up outside at the "
     "time of day you use the space. See <a href=\"/how-to-choose-patio-shade-openness-factor\">how to "
     "choose patio shade openness</a> for more."))
 + sec("Planning a covered patio for afternoon use",
   p("Start with the side of the patio the afternoon sun comes from. On most patios that is the west "
     "opening, and shading it alone can make the space usable again. Large patios with several openings "
     "between posts usually get one shade per opening so each can be lowered on its own. If the patio "
     "wraps a corner, shading both sides of the corner keeps the low sun from slipping in at an angle."),
   p("Think about the view too. If you want to see the pool or the yard from the kitchen, a more open "
     "weave on that side keeps the view while it cuts the glare. If you entertain in the evening, a west "
     "shade lowered late in the day also cuts the glare when the sun is at its lowest."))
 + sec("Manual, motorized or scheduled",
   p("Small openings work fine with a manual crank. On a wide span, motorization is usually the practical "
     "choice, because a large exterior shade is heavy to raise by hand. A motor also brings the shade up "
     "much faster when the wind picks up, which protects the fabric."),
   p("Motorized patio shades run on a remote, a wall switch, an app or a schedule, and they can be "
     "battery powered, hardwired or solar charged. A schedule can lower the west shades every afternoon "
     "without anyone thinking about it. <a href=\"/motorized-patio-shades-for-texas-patios\">Motorized "
     "patio shades for Texas patios</a> covers the options."),
   fig("exterior-patio-shades-exterior-patio-shades-025-jpg",
       "Covered patio with a wood ceiling and brick columns, the shades rolled up into the housings under "
       "the beam and the lawn in full view",
       "Rolled up, the shades disappear under the beam and the patio is fully open."))
 + sec("Track-guided screens, wind and insects",
   p("On a track-guided screen, the fabric runs in side channels so it does not billow, and the edges "
     "seal. That sealed edge also helps keep insects out. A free-hanging roller shade is for sun and "
     "glare, and it does not seal against insects."),
   p("Any exterior shade should be retracted in high wind. The hardware is sized to the opening, and your "
     "team covers the wind guidance for your patio at the consultation. <a "
     "href=\"/wind-rated-patio-shades-texas\">Wind and patio shades in Texas</a> goes into more detail."))
 + sec("Retractable shades and storm season",
   p("Retractable shades roll up out of the weather when the space is not in use. Keeping the fabric "
     "rolled away from wind and hail extends its working life, which matters through a Texas spring. "
     "If storms are your main concern, read <a href=\"/do-exterior-window-treatments-help-with-storms\">"
     "do exterior window treatments help with storms</a>."))
 + sec("Patios, porches and outdoor kitchens",
   p("Exterior shades work on covered patios, porches, outdoor rooms and pergola-covered kitchens. On a "
     "porch, they enclose the space so it stays usable through the hottest part of the day while air "
     "still moves through. Over an outdoor kitchen, they keep sun off the grill and the counter."),
   fig("exterior-patio-shades-exterior-patio-shades-010-jpg",
       "Outdoor kitchen bar under a pergola with a light-colored exterior shade fully lowered behind the "
       "counter",
       "An outdoor kitchen with the shade lowered behind the bar."),
   p("For windows without a patio in front of them, exterior solar shades mount outside the glass, so the "
     "heat is stopped before it enters and the cooling load on that wall drops."))
 + sec("Exterior shades for windows without a patio",
   p("Some of the hottest windows in a house have no patio in front of them. A west-facing bedroom or "
     "living room window can take an exterior solar shade mounted outside the glass. It stops the heat "
     "before it enters, so the cooling load on that wall drops, and it can be motorized and put on a "
     "schedule just like a patio shade. From inside, the window still looks out through the weave."))
 + sec("Exterior shades, screened porches, fans and misters",
   p("A screened porch keeps insects out but does little about low afternoon sun. Exterior shades stop "
     "the sun, and track-guided screens also seal the edges. Some homeowners use both. See <a "
     "href=\"/screened-porch-vs-motorized-patio-shades\">screened porch vs motorized patio shades</a>."),
   p("Fans and misters cool the people on the patio, while shades stop the sun from heating the space in "
     "the first place. They work well together. <a href=\"/cooling-texas-patio-shades-vs-fans-vs-"
     "misters\">Patio shades vs fans vs misters</a> compares them."))
 + sec("Choosing a fabric color for the house",
   p("Exterior shades are part of how the house looks from the yard and the street. Many homeowners pick "
     "a fabric that matches the trim or the darkest color on the house, so the shades blend in when they "
     "are lowered. Darker fabrics also give a clearer view out, which matters on a patio that looks over "
     "a pool or a yard. Lighter fabrics stand out more from outside and soften the view a little more. "
     "Hold both against the house before you decide."))
 + sec("Living with patio shades through the year",
   p("In summer, most homeowners lower the west shades in the afternoon and raise them in the evening. "
     "A motor schedule can handle that every day. In the cooler months, the shades can stay rolled up so "
     "the patio gets the low winter sun. Through storm season, keep them retracted whenever high wind is "
     "in the forecast and whenever the patio is empty, which also keeps the fabric out of hail."))
 + sec("HOA rules",
   p("Some Austin-area neighborhoods have rules about what can be mounted on the outside of a house, "
     "including fabric color. Check with your HOA before you order, and bring any guidelines to the "
     "consultation. <a href=\"/exterior-shades-hoa-rules-texas\">Exterior shades and HOA rules in "
     "Texas</a> explains what to ask."))
 + sec("What sets the price of exterior shades",
   li("The span of the opening, which drives hardware and motor sizing",
      "Fabric openness, since a tighter weave costs more per square foot",
      "Motorization, and the power option: battery, hardwired or solar",
      "Track-guided systems, which add hardware and installation time",
      "How many openings you shade"),
   p("Every shade is built to the measured opening, so the real number comes from a visit. For more on "
     "cost, see <a href=\"/patio-shade-cost-what-drives-the-price\">what drives the price of patio "
     "shades</a>."))
 + sec("What the measure covers",
   p("Your team measures each opening, notes which way the patio faces and brings fabric samples to hold "
     "up in your own shade. The hardware is sized to each opening. " + CONSULT))
 + sec("Questions to ask before you buy",
   li("Which way does each opening face, and what openness suits it?",
      "Manual or motorized, and if motorized, battery, hardwired or solar?",
      "Free-hanging or track-guided, and do you want help with insects?",
      "What color fabric suits the house and any HOA guidelines?",
      "What is the wind guidance for this patio?"),
   p("Bring these to the consultation and your team will work through them with samples in hand."))
 + sec("Exterior patio shades by city",
   p("Each page below covers patio shades for that city, with the local phone number and booking form."),
   city_links("austin", "patio-shades"),
   p("Outside the Austin area? The <a href=\"/areas-we-serve\">service areas page</a> lists every Love Is "
     "Blinds team in Texas.")),
 faqs=[
  ("What openness should I choose for an Austin patio?",
   "A tighter weave for west-facing patios that take the afternoon sun, and a more open weave for north "
   "or east-facing spaces where you want to keep more of the view."),
  ("Should exterior shades be motorized?",
   "On a wide span, usually yes. A large shade is heavy to crank by hand, and a motor brings it up "
   "faster when the wind picks up."),
  ("Do patio shades keep bugs out?",
   "Track-guided screens seal at the edges and help keep insects out. A free-hanging roller shade is for "
   "sun and glare."),
  ("Can exterior shades stay down in the wind?",
   "Exterior shades should be retracted in high wind. Your team sizes the hardware to the opening and "
   "goes over wind guidance at the consultation."),
  ("Do exterior shades cool the house?",
   "They shade the wall and glass behind the patio, so the rooms on that side take less heat."),
 ],
 related=[("What Drives the Price of Patio Shades", "/patio-shade-cost-what-drives-the-price"),
          ("How to Choose Patio Shade Openness", "/how-to-choose-patio-shade-openness-factor"),
          ("Wind and Patio Shades in Texas", "/wind-rated-patio-shades-texas"),
          ("Exterior Shades and HOA Rules in Texas", "/exterior-shades-hoa-rules-texas")],
)


# ---------------------------------------------------------------------------
post(
 slug="blinds-the-woodlands-north-houston",
 date="2026-12-05",
 title="Blinds in The Woodlands and North Houston: Faux vs Real Wood",
 desc="Choosing blinds for The Woodlands, Conroe, Magnolia, Tomball and Spring: faux or real wood for "
      "humid rooms, slat sizes, cordless lifts and cost factors.",
 hero="blinds-blinds-015-jpg",
 hero_alt="Kitchen with a vaulted ceiling, white cabinets and white blinds on the window over the sink "
          "and the tall window beside the counter",
 body=
 p("<strong>Short answer:</strong> use faux wood blinds in kitchens, bathrooms, laundry rooms and any "
   "room with steam or splashes, because faux wood does not warp in humidity. Save real wood for dry "
   "living rooms, dining rooms, studies and bedrooms, where the grain shows and the lighter slats are "
   "easier to lift on big windows. Most North Houston homes end up with a mix, matched in color so the "
   "house looks consistent.",
   "This guide is for homeowners in The Woodlands, Conroe, Magnolia, Tomball, Spring, Montgomery and the "
   "rest of the area served by Love Is Blinds North Houston. It covers materials, slat sizes, mounting, "
   "lift options and what goes into the quote, with links to your town's page at the end.")
 + sec("Why humidity decides the material",
   p("Real wood is a natural material, and it moves with moisture. In a dry living room that is not a "
     "problem. Over a kitchen sink, in a bathroom with a daily shower or in a laundry room, steam and "
     "splashes can warp and crack real wood slats over time."),
   p("Faux wood blinds are made from composite and PVC slats. They resist moisture, steam and temperature "
     "swings without warping, and they stand up to cleaning products, kids and pets. In a humid climate "
     "like North Houston's, that makes faux wood the default for every wet room. Modern faux wood looks "
     "close enough to real wood that only the slat ends give it away on close inspection."))
 + sec("Faux or real wood, room by room",
   li("<strong>Kitchen:</strong> faux wood. Steam from the stovetop and splashes at the sink.",
      "<strong>Bathrooms:</strong> faux wood. Daily steam is what ruins real wood blinds. See <a "
      "href=\"/what-type-of-blinds-should-you-use-in-a-bathroom\">what type of blinds to use in a "
      "bathroom</a>.",
      "<strong>Laundry room:</strong> faux wood, for the same reason.",
      "<strong>Living and dining rooms:</strong> real wood if you want the grain and warmth, faux wood if "
      "the room gets heavy use.",
      "<strong>Bedrooms and studies:</strong> real wood works well in dry rooms.",
      "<strong>Kids' rooms and playrooms:</strong> faux wood for durability, with a cordless lift."),
   fig("blinds-blinds-014-jpg",
       "Kitchen with white blinds on a small window above the sink and a taller window beside the "
       "cabinets, an espresso machine on the counter",
       "Kitchen windows by the sink, where a moisture-resistant slat makes sense."),
   p("For a side-by-side comparison, read <a href=\"/faux-wood-vs-real-wood-blinds\">faux wood vs real "
     "wood blinds</a>."))
 + sec("Where real wood earns its place",
   p("Real wood is the lightest slat material and the only one with real grain. Because the slats are "
     "lighter, large windows lift more easily and the stack at the top is smaller when the blind is "
     "raised. Stains run from pale natural tones to deep espresso, and paints are matched to your trim."),
   p("Use it in the front-of-house rooms your guests see, where the warmth shows. Pairing real wood in "
     "those rooms with faux wood in the wet rooms keeps the house looking consistent and lowers the total "
     "price."),
   fig("blinds-blinds-008-jpg",
       "Living room with gray shiplap walls and three windows fitted with white blinds above a tufted "
       "sofa",
       "Three matching blinds across a living room wall."))
 + sec("Slat size: 1, 2 or 2.5 inches",
   li("<strong>2 inch:</strong> the classic slat for most windows in the house.",
      "<strong>2.5 inch:</strong> fewer lines across the glass and a clearer view when open. Good on "
      "large windows.",
      "<strong>1 inch:</strong> a slim slat for small and shallow windows."),
   p("Slat size also changes how big the stack is at the top when the blind is raised. Your team can show "
     "you the sizes side by side on your windows."))
 + sec("Light control and privacy",
   p("Blinds give you a setting fabric shades cannot: tilt the slats and you get light in and a view out "
     "while people outside cannot see in. Closed, real wood and faux wood blinds block most light. For a "
     "bedroom that needs true blackout, pair the blinds with drapery or a blackout shade."))
 + sec("Composite blinds and vertical blinds",
   p("Composite blinds sit between faux wood and real wood on cost and durability, with a finish closer to "
     "real wood than vinyl. Vertical blinds suit sliding glass doors and wide openings, where a horizontal "
     "blind would be heavy and awkward to raise. Ask to see composite next to faux wood and real wood, "
     "since it can be the right middle ground for a busy family room."))
 + sec("Inside or outside mount",
   p("An inside mount sits within the window frame and shows off the trim. It needs enough depth for the "
     "slats to tilt and a reasonably square opening. An outside mount covers the frame, blocks more light "
     "at the edges and can make a window look larger. <a href=\"/inside-mount-vs-outside-mount-blinds\">"
     "Inside mount vs outside mount blinds</a> covers how to choose."))
 + sec("Cordless and motorized lifts",
   p("Cordless lifts are standard on most blinds now, which removes dangling cords for children and pets. "
     "Motorized lifts suit windows that are high, wide or hard to reach, such as windows over a tub or "
     "the upper windows in a two-story room. See <a href=\"/cordless-vs-corded-vs-motorized-lift-"
     "systems\">cordless vs corded vs motorized lift systems</a>."))
 + sec("Custom blinds versus stock",
   p("Stock blinds are made for standard sizes, and most windows are a little off, out of square or a "
     "different depth than the bracket expects. Custom blinds are built to the sixteenth of an inch from "
     "the in-home measurement, so there are no light gaps at the sides, no rattling and no forced fit."))
 + sec("Choosing colors",
   p("White and off-white matched to the window trim are the safest choice and suit almost any wall "
     "color. Wood-look stains and solid colors are available in faux wood, and darker colors can tie "
     "blinds to dark window frames or furniture. Samples are held against your trim in your own light at "
     "the consultation."),
   fig("blinds-blinds-013-jpg",
       "Living room with three windows fitted with dark gray blinds behind a black leather sofa",
       "Dark blinds can tie the windows to darker furniture and frames."))
 + sec("Blinds on west-facing windows",
   p("West windows take the hardest sun of the day. Faux wood and composite handle that sun without "
     "warping, which makes them the safe choice on those walls in any room. Cheaper vinyl blinds tend to "
     "warp on a west-facing window. If you want real wood in a west-facing living room, ask your team "
     "about the exposure at the consultation and weigh it against faux wood in the same color."))
 + sec("Bathroom windows and windows over a tub",
   p("Bathroom windows need privacy and moisture resistance at the same time. Faux wood handles the "
     "steam, and tilting the slats upward lets light in while blocking the view from outside. A window "
     "over a tub is hard to reach, which makes it a good candidate for a motorized lift. Check the depth "
     "of the window frame too: tile and trim around bathroom windows can make an inside mount tight."))
 + sec("Matching blinds across an open floor plan",
   p("In a home where the kitchen, dining and living areas share one open space, the windows are seen "
     "together. Use the same color and slat size across the whole space, even if the kitchen gets faux "
     "wood and the living area gets real wood. Matching the mounting style and the height the blinds "
     "rest at when raised keeps the room looking planned. Your team can lay this out room by room at "
     "the consultation."))
 + sec("Cleaning blinds in a humid house",
   p("Dust faux wood blinds weekly and wipe them with a damp cloth and a mild cleaner when they need more. "
     "Moisture does not hurt them, and you can wash them. Real wood needs gentler care: dust it and avoid "
     "soaking the slats. See <a href=\"/the-best-way-to-clean-wooden-blinds-fast-easy\">the best way to "
     "clean wooden blinds</a>."))
 + sec("Questions to ask at the consultation",
   li("Which rooms should get faux wood and which can take real wood?",
      "Which slat size suits each window?",
      "Inside or outside mount for each opening?",
      "Cordless everywhere, and motorized anywhere hard to reach?",
      "Which color matches the trim in your own light?"),
   p("Your team brings real wood, faux wood and composite samples to compare on your "
     "windows."))
 + sec("What sets the price of blinds",
   li("Size of each opening",
      "Material: real wood, faux wood, composite or vinyl",
      "Slat size",
      "Inside or outside mount",
      "Cordless or motorized lift",
      "How many windows you cover"),
   p("Faux wood usually costs less than real wood, which matters when you are covering a whole house. "
     "The consultation ends with an itemized written quote. For more on cost, read <a "
     "href=\"/how-much-do-blinds-cost\">how much do blinds cost</a>."))
 + sec("Install day",
   p("Installation includes taking down your old window treatments, hanging and testing the new blinds, "
     "and hauling the boxes and old hardware away before the team leaves. " + CONSULT))
 + sec("Blinds by town in North Houston",
   p("Love Is Blinds North Houston serves the towns below. Each page covers blinds for that town, and "
     "the local number for every town is <a href=\"tel:+12818643309\">(281) 864-3309</a>."),
   city_links("houston", "blinds"),
   p("Looking for a specific material? The <a href=\"/faux-wood-blinds-the-woodlands-tx\">faux wood "
     "blinds</a> and <a href=\"/wood-blinds-the-woodlands-tx\">real wood blinds</a> pages for The "
     "Woodlands go into each one, and the <a href=\"/north-houston-tx\">North Houston page</a> covers "
     "every product the team installs.")),
 faqs=[
  ("What blinds are best for humid rooms?",
   "Faux wood. The composite and PVC slats resist moisture and steam without warping, which is why they "
   "go in kitchens, bathrooms and laundry rooms."),
  ("Do real wood blinds warp in humidity?",
   "In wet rooms they can warp and crack over time. In dry living areas and bedrooms they hold up well."),
  ("Are faux wood blinds cheaper than real wood?",
   "Yes, usually by a meaningful margin, which adds up when you are covering a whole house."),
  ("Can you tell faux wood blinds from real wood?",
   "Modern faux wood is close enough that only the slat ends give it away on close inspection. Your team "
   "brings both to compare in your own light."),
  ("Do you remove my old blinds?",
   "Yes. Install day includes taking down the old treatments and hauling the boxes and old hardware away."),
 ],
 related=[("Faux Wood vs Real Wood Blinds", "/faux-wood-vs-real-wood-blinds"),
          ("What Type of Blinds to Use in a Bathroom", "/what-type-of-blinds-should-you-use-in-a-bathroom"),
          ("Best Window Treatments for Kitchens", "/best-window-treatments-for-kitchens"),
          ("How Much Do Blinds Cost?", "/how-much-do-blinds-cost")],
)


def main(preview_only=False):
    bad = A.lint(POSTS)
    if bad:
        print("\n".join(bad))
        sys.exit("articles_dec: lint failed")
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
