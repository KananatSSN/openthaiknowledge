"""Q116: which is not a cement of sedimentary rock? Manganese sulfate (ค), which dissolves easily
in water. Calcite and silica are the usual cements.

Paper problem: aluminium oxide (ง) is not a usual cement either; iron oxide is. ค is recorded.
The generator asks how loose sediment becomes rock."""

STAGE = {"firmly cemented": "cemented",
         "cement starting": "rimmed",
         "pressed only": "pressed",
         "not yet buried": "loose"}
# stage: (grains pressed together?, share of the gaps filled with crystals)
FACTS = {"loose": (False, 0), "pressed": (True, 0), "rimmed": (True, 0.5), "cemented": (True, 1)}


def solve(case="firmly cemented", parts=("loose", "pressed", "rimmed", "cemented")):
    return "ABCD"[parts.index(STAGE[case])]


def check(case="firmly cemented", parts=("loose", "pressed", "rimmed", "cemented")):
    wanted = {"firmly cemented": lambda f: f[1] == 1,
              "cement starting": lambda f: 0 < f[1] < 1,
              "pressed only": lambda f: f == (True, 0),
              "not yet buried": lambda f: not f[0]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "firmly cemented", "parts": ("loose", "pressed", "rimmed", "cemented")}
VARIANTS = [{"case": c, "parts": ("rimmed", "loose", "cemented", "pressed")}
            for c in STAGE if c != "firmly cemented"]
ANSWER = solve(**PARAMS)
