"""Q92: what does the allantois do in a chick embryo? It exchanges gases and stores uric acid
(ค). Storing food is the yolk sac's work and cushioning is the amnion's.

ข, getting rid of waste, is true but is only part of the answer."""

MEMBRANE = {"gas and uric acid": "allantois",
            "food": "yolk_sac",
            "cushion": "amnion",
            "outermost": "chorion"}
# membrane: (what it holds, does it enclose all the others?)
FACTS = {"amnion": ("fluid", False), "yolk_sac": ("yolk", False), "allantois": ("uric acid", False),
         "chorion": (None, True)}


def solve(case="gas and uric acid", parts=("amnion", "yolk_sac", "allantois", "chorion")):
    return parts.index(MEMBRANE[case]) + 1


def check(case="gas and uric acid", parts=("amnion", "yolk_sac", "allantois", "chorion")):
    wanted = {"gas and uric acid": lambda f: f[0] == "uric acid",
              "food": lambda f: f[0] == "yolk",
              "cushion": lambda f: f[0] == "fluid",
              "outermost": lambda f: f[1]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "gas and uric acid", "parts": ("amnion", "yolk_sac", "allantois", "chorion")}
VARIANTS = [{"case": c, "parts": ("allantois", "amnion", "chorion", "yolk_sac")}
            for c in MEMBRANE if c != "gas and uric acid"]
ANSWER = solve(**PARAMS)
