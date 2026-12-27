"""Q126: what does a lack of STH, growth hormone, cause? Dwarfism (ง). Cretinism comes from a lack
of thyroxine in early life."""

from otk.sets._support.hormone_diagrams import HEIGHTS

CURVE = {"dwarfism": "lacks_sth",
         "gigantism": "excess_sth",
         "early puberty": "early_puberty",
         "normal": "normal"}
# curve: (height at 8, adult height), in cm more than normal
FACTS = {name: (heights[4] - HEIGHTS["normal"][4], heights[-1] - HEIGHTS["normal"][-1]) for name, heights in HEIGHTS.items()}


def solve(case="dwarfism", parts=("normal", "lacks_sth", "excess_sth", "early_puberty")):
    return parts.index(CURVE[case]) + 1


def check(case="dwarfism", parts=("normal", "lacks_sth", "excess_sth", "early_puberty")):
    wanted = {"dwarfism": lambda f: f[0] < 0 and f[1] < 0,
              "gigantism": lambda f: f[0] > 0 and f[1] > 0,
              "early puberty": lambda f: f[0] > 0 > f[1],
              "normal": lambda f: f == (0, 0)}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "dwarfism", "parts": ("normal", "lacks_sth", "excess_sth", "early_puberty")}
VARIANTS = [{"case": c, "parts": ("excess_sth", "normal", "early_puberty", "lacks_sth")}
            for c in CURVE if c != "dwarfism"]
ANSWER = solve(**PARAMS)
