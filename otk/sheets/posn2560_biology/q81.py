"""Q81: which statement about transport in plants is wrong? That flow in the phloem comes from
the difference in the amount of sugar (ง). Pressure drives it: sugar draws water in at the
source, so the pressure is higher there than at the sink.

Paper problem: ง is loosely worded, as sugar does set up that pressure difference. It is
recorded because ก to ค all hold. The generator asks for the step pressure drives."""

STEP = {"pushed by pressure": "flow",
        "uses energy at the source": "load",
        "osmosis from xylem": "water_in",
        "sugar to the sink": "unload"}
# step: (what moves, from, to)
FACTS = {"load": ("sugar", "leaf", "phloem"), "water_in": ("water", "xylem", "phloem"),
         "flow": ("sap", "phloem", "phloem"), "unload": ("sugar", "phloem", "root")}


def solve(case="pushed by pressure", parts=("load", "water_in", "flow", "unload")):
    return parts.index(STEP[case]) + 1


def check(case="pushed by pressure", parts=("load", "water_in", "flow", "unload")):
    wanted = {"pushed by pressure": lambda f: f[1] == f[2],
              "uses energy at the source": lambda f: f[1] == "leaf",
              "osmosis from xylem": lambda f: f[1] == "xylem",
              "sugar to the sink": lambda f: f[2] == "root"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "pushed by pressure", "parts": ("load", "water_in", "flow", "unload")}
VARIANTS = [{"case": c, "parts": ("flow", "load", "unload", "water_in")}
            for c in STEP if c != "pushed by pressure"]
ANSWER = solve(**PARAMS)
