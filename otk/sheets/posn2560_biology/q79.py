"""Q79: which statement about sugar making is right? Sugar from photosynthesis is turned into
starch and stored in the chloroplast (ค). The Calvin cycle's own product is a three-carbon
sugar, not glucose or fructose, and the five-carbon RuBP is used again."""

POOL = {"day store": "starch",
        "first acid": "pga",
        "leaves the cycle": "g3p",
        "travels": "sucrose"}
# pool: (carbons in one unit, place, moves in phloem?)
FACTS = {"pga": (3, "cycle", False), "g3p": (3, "cycle exit", False), "starch": (None, "stroma", False),
         "sucrose": (12, "cytosol", True)}


def solve(case="day store", parts=("pga", "g3p", "starch", "sucrose")):
    return parts.index(POOL[case]) + 1


def check(case="day store", parts=("pga", "g3p", "starch", "sucrose")):
    wanted = {"day store": lambda f: f[1] == "stroma",
              "first acid": lambda f: f[1] == "cycle",
              "leaves the cycle": lambda f: f[1] == "cycle exit",
              "travels": lambda f: f[2]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "day store", "parts": ("pga", "g3p", "starch", "sucrose")}
VARIANTS = [{"case": c, "parts": ("starch", "pga", "sucrose", "g3p")}
            for c in POOL if c != "day store"]
ANSWER = solve(**PARAMS)
