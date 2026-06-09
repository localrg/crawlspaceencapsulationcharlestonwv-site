#!/usr/bin/env python3
"""Generate Kanawha Crawlspace Co. city pages from city_template.html."""

from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOMAIN = "https://crawlspaceencapsulationcharlestonwv.com"
BRAND = "Kanawha Crawlspace Co."
CITIES = [
  {
    "name": "South Charleston",
    "description": "a Kanawha County city with established neighborhoods, older crawlspace foundations, and homes close to river corridors and commercial corridors",
    "landmark": "Little Creek Park",
    "nearby": [
      "Dunbar",
      "Charleston"
    ],
    "unique": "South Charleston homes often combine shaded lots, sloped driveways, and mature landscaping, so a crawlspace review should look at downspout discharge, foundation-wall dampness, access-door sealing, and insulation that may have absorbed seasonal humidity.",
    "terrain": "river-bend neighborhoods and hillside streets",
    "home_style": "brick ranch homes, split-level homes, and older framed houses"
  },
  {
    "name": "Dunbar",
    "description": "a compact Kanawha Valley community where many homes sit near the Kanawha River, Dunbar Avenue, and low-lying residential blocks",
    "landmark": "Dunbar Landing",
    "nearby": [
      "South Charleston",
      "Institute"
    ],
    "unique": "Dunbar crawlspaces deserve careful moisture planning because river proximity, older utility penetrations, and compact lots can move water toward foundation walls after heavy rain or long humid stretches.",
    "terrain": "low valley blocks and river-adjacent streets",
    "home_style": "older one-story houses, modest family homes, and neighborhood infill"
  },
  {
    "name": "Nitro",
    "description": "a historic Kanawha and Putnam County city with homes near river air, older basements, and crawlspaces that benefit from organized moisture control",
    "landmark": "Ridenour Memorial Park",
    "nearby": [
      "St. Albans",
      "Cross Lanes"
    ],
    "unique": "Nitro homes often need a practical look at crawlspace vents, rim joist gaps, and liner continuity because older neighborhoods can have mixed foundation details and service penetrations from multiple remodels.",
    "terrain": "river valley streets and gently rising residential areas",
    "home_style": "postwar homes, bungalows, and long-held family properties"
  },
  {
    "name": "St. Albans",
    "description": "a Kanawha River city with historic neighborhoods, shaded streets, and crawlspaces affected by humid summers and storm runoff",
    "landmark": "Roadside Park",
    "nearby": [
      "Nitro",
      "Jefferson"
    ],
    "unique": "St. Albans homeowners often ask about encapsulation when the crawlspace holds damp soil, musty air, sagging insulation, or duct condensation after long warm seasons along the valley floor.",
    "terrain": "riverfront areas, older residential grids, and hillside edges",
    "home_style": "historic homes, cottages, ranch houses, and additions"
  },
  {
    "name": "Cross Lanes",
    "description": "a growing Putnam and Kanawha County area with sloped lots, wooded pockets, and crawlspaces that benefit from drainage-aware sealing",
    "landmark": "Mardi Gras Casino and Resort",
    "nearby": [
      "Nitro",
      "Teays Valley"
    ],
    "unique": "Cross Lanes crawlspace projects should connect ground vapor control with exterior water movement because hillside grading, wooded shade, and long roof lines can concentrate moisture near foundation walls.",
    "terrain": "rolling suburban terrain and wooded slopes",
    "home_style": "suburban homes, split-level houses, and homes with additions"
  },
  {
    "name": "Teays Valley",
    "description": "a Putnam County growth corridor with subdivisions, wooded lots, and homes that often rely on crawlspace access for ducts and plumbing",
    "landmark": "Valley Park",
    "nearby": [
      "Hurricane",
      "Scott Depot"
    ],
    "unique": "Teays Valley homes often have larger footprints and active HVAC duct runs in the crawlspace, so encapsulation planning should protect service access while improving humidity control below the living space.",
    "terrain": "subdivision slopes, wooded lots, and valley-side grades",
    "home_style": "newer homes, ranch plans, and multi-level family houses"
  },
  {
    "name": "Hurricane",
    "description": "a Putnam County city with established neighborhoods, newer subdivisions, and crawlspaces that face humid summers and fast-moving stormwater",
    "landmark": "Hurricane City Park",
    "nearby": [
      "Teays Valley",
      "Winfield"
    ],
    "unique": "Hurricane crawlspaces benefit from a complete look at vent sealing, foundation penetrations, drainage discharge, and dehumidifier placement because growing neighborhoods often include both newer construction and older crawlspace layouts.",
    "terrain": "suburban lots, drainage swales, and wooded edges",
    "home_style": "subdivision homes, ranch homes, and newer family houses"
  },
  {
    "name": "Winfield",
    "description": "the Putnam County seat with homes near the Kanawha River, civic buildings, and residential areas where crawlspace moisture control supports long-term maintenance",
    "landmark": "Putnam County Courthouse",
    "nearby": [
      "Hurricane",
      "Buffalo"
    ],
    "unique": "Winfield properties near river influence and sloped local streets need crawlspace reviews that connect ground liner work with exterior drainage and serviceable access for plumbing, wiring, and HVAC equipment.",
    "terrain": "county-seat neighborhoods and river valley streets",
    "home_style": "traditional homes, newer builds, and homes with utility-heavy crawlspaces"
  },
  {
    "name": "Sissonville",
    "description": "a northern Kanawha County community with wooded hills, rural roads, and crawlspaces that often sit below shaded homes",
    "landmark": "Sissonville High School",
    "nearby": [
      "Elkview",
      "Charleston"
    ],
    "unique": "Sissonville crawlspaces often need attention to hillside runoff, shaded soil, vent openings, and uneven access because rural and semi-rural properties can collect moisture differently from in-town homes.",
    "terrain": "wooded hillsides, rural grades, and shaded lots",
    "home_style": "rural homes, hillside houses, and family properties with varied access"
  },
  {
    "name": "Elkview",
    "description": "an Elk River community with homes near wooded slopes, tributaries, and crawlspaces that benefit from clean moisture boundaries",
    "landmark": "Elk River",
    "nearby": [
      "Sissonville",
      "Clendenin"
    ],
    "unique": "Elkview encapsulation projects should consider river-valley humidity, crawlspace ventilation, ground liner attachment, and utility access because many homes sit between wooded slopes and local drainage paths.",
    "terrain": "river valley terrain and hillside roads",
    "home_style": "ranch homes, raised homes, and properties with utility runs below the floor"
  },
  {
    "name": "Belle",
    "description": "a Kanawha River town with residential streets, older foundations, and crawlspaces that respond well to liner, air sealing, and drainage planning",
    "landmark": "Belle Town Hall",
    "nearby": [
      "Marmet",
      "Charleston"
    ],
    "unique": "Belle homes often require a measured crawlspace review because older foundations, low access points, and river-valley humidity can affect insulation, joists, ducts, and service clearances over time.",
    "terrain": "river-adjacent streets and compact neighborhoods",
    "home_style": "older homes, cottages, and modest family houses"
  },
  {
    "name": "Kanawha City",
    "description": "a Charleston neighborhood with established homes, medical-area traffic, and crawlspaces near the Kanawha River corridor",
    "landmark": "CAMC Memorial Hospital",
    "nearby": [
      "Charleston",
      "Belle"
    ],
    "unique": "Kanawha City crawlspaces should be evaluated for crawlspace access, duct conditions, liner coverage, and foundation-wall moisture because many homes sit close to river air and mature shade.",
    "terrain": "flat neighborhood streets and river-corridor blocks",
    "home_style": "established homes, brick houses, and remodeled properties"
  },
  {
    "name": "Marmet",
    "description": "a Kanawha County river community where older homes and narrow lots can make crawlspace access and drainage details especially important",
    "landmark": "Marmet Lock and Dam",
    "nearby": [
      "Belle",
      "Chesapeake"
    ],
    "unique": "Marmet crawlspace reviews often focus on practical access, ground vapor, edge sealing, and bulk-water paths because valley homes can have compact lots and foundation openings that deserve careful detailing.",
    "terrain": "river corridor streets and narrow residential lots",
    "home_style": "older homes, small-lot houses, and homes with low crawlspace clearances"
  },
  {
    "name": "Malden",
    "description": "a historic Kanawha County community east of Charleston with older structures, shaded lots, and crawlspaces that benefit from careful inspection",
    "landmark": "Booker T. Washington boyhood home area",
    "nearby": [
      "Charleston",
      "Belle"
    ],
    "unique": "Malden homes can combine historic building materials, mature tree cover, and crawlspace access limitations, so encapsulation should be planned around structure, drainage, and a clean finished service path.",
    "terrain": "historic valley streets and shaded residential pockets",
    "home_style": "historic homes, older frame houses, and maintained family properties"
  }
]


def slugify(value: str) -> str:
    value = value.lower().replace(".", "")
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def city_links_html() -> str:
    return "\n".join(
        f'          <a href="{slugify(city["name"])}.html">Crawlspace Encapsulation in {escape(city["name"])}</a>'
        for city in CITIES
    )


def replacements_for_city(city: dict[str, object]) -> dict[str, str]:
    name = str(city["name"])
    nearby = list(city["nearby"])
    description = str(city["description"])
    landmark = str(city["landmark"])
    unique = str(city["unique"])
    terrain = str(city["terrain"])
    home_style = str(city["home_style"])
    nearby_mentions = []
    for place in [nearby[0], nearby[1], "Charleston"]:
        if place != name and place not in nearby_mentions:
            nearby_mentions.append(place)
    nearby_text = ", ".join(nearby_mentions)
    service_area_text = ", ".join([name] + nearby_mentions)
    serve_mentions = []
    for place in nearby_mentions:
        if place == "Charleston":
            serve_mentions.append("Charleston")
        else:
            serve_mentions.append(f"nearby {place}")
    serve_text = ", ".join(serve_mentions)
    city_faqs = [
        (f"What does crawlspace encapsulation in {name} include?", f"Crawlspace encapsulation in {name} includes liner installation, seam sealing, pier wrapping, vent sealing, access review, drainage planning, insulation review, and dehumidifier-ready moisture control based on the home's crawlspace conditions."),
        (f"Why do {name} homes benefit from a crawlspace review?", f"{name} homes benefit from a crawlspace review because {terrain} can influence how roof runoff, ground vapor, humid air, and foundation-wall moisture reach the area below the floor system."),
        (f"Does {BRAND} serve homes near {landmark}?", f"{BRAND} serves homes near {landmark}, {serve_text}, Kanawha County, Putnam County, and surrounding communities."),
        (f"Can encapsulation help homes with older insulation in {name}?", f"Encapsulation can support homes with older insulation in {name} when the inspection reviews moisture exposure, sagging batts, duct surroundings, access clearances, and the right insulation approach for a sealed crawlspace."),
        (f"How does scheduling work for a {name} crawlspace estimate?", f"Scheduling starts with a call or form submission, then {BRAND} reviews the property location, crawlspace access, visible moisture signs, drainage concerns, and service goals before recommending the next step."),
    ]
    city_faq_html = "\n".join(
        f'          <article class="faq"><h3>{escape(q)}</h3><p>{escape(a)}</p></article>'
        for q, a in city_faqs
    )
    return {
        "[CITY_NAME]": name,
        "[CITY_SLUG]": slugify(name),
        "[CITY_DESCRIPTION]": description,
        "[LOCAL_LANDMARK]": landmark,
        "[NEARBY_CITY_1]": nearby[0],
        "[NEARBY_CITY_2]": nearby[1],
        "[NEARBY_SERVICE_TEXT]": nearby_text,
        "[SERVICE_AREA_TEXT]": service_area_text,
        "[UNIQUE_PARAGRAPH]": unique,
        "[ROBOTS]": "index, follow",
        "[LOCAL_CONTEXT_PARAGRAPH]": f"{name} sits within {description}, so crawlspace encapsulation should account for {terrain}, roof runoff, shaded soil, seasonal humidity, utility penetrations, and the way air moves between the crawlspace and the living area above it.",
        "[PROBLEM_PARAGRAPH]": f"Homeowners in {name} commonly request a review when {home_style} show damp soil, duct condensation, musty air near vents, soft wood, stained framing, insect activity, or insulation that has lost contact with the floor system. Those signs point to moisture movement that should be measured, explained, and addressed with a complete crawlspace scope.",
        "[SOLUTION_PARAGRAPH]": f"{BRAND} responds with a practical system for {name}: reinforced vapor barrier coverage, sealed liner seams, wrapped piers, closed vents, access-door attention, drainage recommendations, waterproofing support, insulation planning, and dehumidifier-ready humidity control when active drying will help the crawlspace stay stable.",
        "[SERVICE_LEAD]": f"{BRAND} designs {name} crawlspace encapsulation around the home, the lot, the foundation, and the service access that plumbers, HVAC technicians, electricians, and homeowners need after the liner is installed.",
        "[SERVICE_ONE]": f"The ground liner in a {name} crawlspace creates a clean service surface over exposed soil and helps limit ground vapor that can reach joists, ducts, insulation, and subflooring.",
        "[SERVICE_TWO]": f"Vent sealing and air sealing help a {name} crawlspace move away from uncontrolled outdoor air, which is useful during warm humid months and after rain settles into shaded areas.",
        "[SERVICE_THREE]": f"Drainage planning connects downspouts, low points, foundation seepage, sump pump needs, and dehumidifier placement so the moisture-control system works as a coordinated path.",
        "[SERVICE_FOUR]": f"The inspection notes repair concerns in beams, joists, piers, foundation walls, masonry edges, and access openings before the finished liner is treated as the final layer.",
        "[SERVICE_FIVE]": f"Insulation is reviewed because {home_style} may have older batts, duct runs, or rim joist details that need to support a sealed crawlspace instead of trapping damp air.",
        "[SERVICE_SIX]": f"The finished crawlspace is planned for visibility and service access so a homeowner in {name} can understand the work and future maintenance teams can reach important utilities.",
        "[PROCESS_LEAD]": f"The {name} process is built around inspection first, because crawlspace encapsulation works best when drainage, structure, access, liner details, and humidity control are decided from real site conditions.",
        "[PROCESS_ONE]": f"The review checks crawlspace entry, exposed soil, foundation vents, wall conditions, grading, downspouts, plumbing penetrations, duct runs, and the outside drainage patterns around {name} homes.",
        "[PROCESS_TWO]": f"The scope identifies wood moisture concerns, visible growth conditions, insect access, bulk-water routes, foundation seepage, and repair priorities before liner installation begins.",
        "[PROCESS_THREE]": f"The crew clears debris, smooths usable pathways, protects utility access, and prepares surfaces so the vapor barrier can be fitted neatly across the crawlspace floor and walls.",
        "[PROCESS_FOUR]": f"{BRAND} installs reinforced liner, overlaps seams, seals edges, wraps piers, and details penetrations so the crawlspace has a continuous moisture-control boundary.",
        "[PROCESS_FIVE]": f"The plan addresses vent sealing, dehumidifier readiness, drainage improvements, and humidity monitoring because {name} homes benefit from steady moisture control after the liner is installed.",
        "[PROCESS_SIX]": f"The final walkthrough shows the homeowner the liner edges, service paths, access points, humidity-control recommendations, and maintenance notes for the completed crawlspace.",
        "[TRUST_PARAGRAPH]": f"{BRAND} helps {name} homeowners make confident decisions by connecting each recommendation to observed conditions, local terrain, foundation access, and the desired outcome below the home.",
        "[TRUST_ONE]": f"Photos help a {name} homeowner see ground vapor, insulation condition, drainage paths, utility penetrations, and framing concerns before approving a scope.",
        "[TRUST_TWO]": f"The page connects {name} with {nearby_text} and the Kanawha Valley so the service area matches real homeowner search behavior.",
        "[TRUST_THREE]": f"The scope connects vapor barrier material, air sealing, waterproofing support, drainage review, insulation details, dehumidifier readiness, and crawlspace repair notes.",
        "[TRUST_FOUR]": f"The finished result is a brighter, more serviceable crawlspace with clearer access, better moisture management, and a practical maintenance path.",
        "[OUTCOME_ONE]": f"After encapsulation, a {name} crawlspace has a defined ground boundary, sealed edges, cleaner access paths, and a more predictable under-home environment.",
        "[OUTCOME_TWO]": f"That finished space supports the floor system, ducts, plumbing lines, HVAC components, and foundation perimeter by reducing uncontrolled moisture contact and outside-air movement.",
        "[OUTCOME_THREE]": f"The outcome for {name} homeowners is a crawlspace that is easier to inspect, easier to maintain, better prepared for humidity control, and more aligned with long-term comfort and home value.",
        "[CITY_LINKS]": city_links_html(),
        "[CITY_FAQS]": city_faq_html,
    }


def main() -> int:
    template = (ROOT / "city_template.html").read_text(encoding="utf-8")
    cities_dir = ROOT / "cities"
    cities_dir.mkdir(exist_ok=True)
    for city in CITIES:
        html = template
        for key, value in replacements_for_city(city).items():
            html = html.replace(key, value)
        (cities_dir / f"{slugify(city['name'])}.html").write_text(html.strip() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
