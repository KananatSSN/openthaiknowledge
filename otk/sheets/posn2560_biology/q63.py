"""Q63: which systems keep the body's acid-base balance? The respiratory system and the
kidneys (ข), not the lymphatic system.

The generator numbers four steps between the lungs, the blood and a kidney."""

STEP = {"lungs": "breath",
        "carbonic anhydrase": "enzyme",
        "acid to urine": "acid_out",
        "base to blood": "base_back"}
# step: (where, what moves, effect on blood pH when it speeds up)
FACTS = {"breath": ("lungs", "CO2", 1), "enzyme": ("red cell", None, 0), "acid_out": ("kidney", "H+", 1),
         "base_back": ("kidney", "HCO3-", 1)}


def solve(case="lungs", parts=("breath", "enzyme", "acid_out", "base_back")):
    return parts.index(STEP[case]) + 1


def check(case="lungs", parts=("breath", "enzyme", "acid_out", "base_back")):
    wanted = {"lungs": lambda f: f[0] == "lungs",
              "carbonic anhydrase": lambda f: f[1] is None,
              "acid to urine": lambda f: f[1] == "H+",
              "base to blood": lambda f: f[1] == "HCO3-"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "lungs", "parts": ("breath", "enzyme", "acid_out", "base_back")}
VARIANTS = [{"case": c, "parts": ("acid_out", "breath", "base_back", "enzyme")}
            for c in STEP if c != "lungs"]
ANSWER = solve(**PARAMS)
