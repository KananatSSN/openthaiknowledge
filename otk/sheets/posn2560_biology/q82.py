"""Q82: which statement about plant nutrients is wrong? That yellowing of old leaves first is a
sign of too little nitrogen or sulfur (ง). It fits nitrogen, which the plant moves out of old
leaves. Sulfur moves poorly, so the young leaves turn yellow first."""

LACKS = {"young leaves first": "sulfur",
         "old leaves, all over": "nitrogen",
         "old leaves, between veins": "magnesium",
         "purple and stunted": "phosphorus"}
# nutrient: (moved out of old leaves?, leaf colour, veins stay green?)
FACTS = {"nitrogen": (True, "yellow", False), "sulfur": (False, "yellow", False),
         "phosphorus": (True, "purple", False), "magnesium": (True, "yellow", True)}


def solve(case="young leaves first", parts=("nitrogen", "sulfur", "phosphorus", "magnesium")):
    return "ABCD"[parts.index(LACKS[case])]


def check(case="young leaves first", parts=("nitrogen", "sulfur", "phosphorus", "magnesium")):
    wanted = {"young leaves first": lambda f: not f[0],
              "old leaves, all over": lambda f: f == (True, "yellow", False),
              "old leaves, between veins": lambda f: f[2],
              "purple and stunted": lambda f: f[1] == "purple"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "young leaves first", "parts": ("nitrogen", "sulfur", "phosphorus", "magnesium")}
VARIANTS = [{"case": c, "parts": ("phosphorus", "nitrogen", "magnesium", "sulfur")}
            for c in LACKS if c != "young leaves first"]
ANSWER = solve(**PARAMS)
