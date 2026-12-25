"""Q64: which hormones help the body make heat in the cold? Thyroxine, epinephrine and
norepinephrine, all three (ง).

The generator numbers four sources of signals and asks where one comes from."""

SOURCE = {"thyroxine": "thyroid",
          "TSH": "pituitary",
          "epinephrine": "adrenal",
          "norepinephrine at fat": "nerve"}
# source: (signal, travels in blood?, acts on)
FACTS = {"pituitary": ("TSH", True, "thyroid"), "thyroid": ("thyroxine", True, "most cells"),
         "adrenal": ("epinephrine", True, "liver and muscle"), "nerve": ("norepinephrine", False, "brown fat")}


def solve(case="thyroxine", parts=("pituitary", "thyroid", "adrenal", "nerve")):
    return parts.index(SOURCE[case]) + 1


def check(case="thyroxine", parts=("pituitary", "thyroid", "adrenal", "nerve")):
    wanted = {"thyroxine": lambda f: f[2] == "most cells",
              "TSH": lambda f: f[2] == "thyroid",
              "epinephrine": lambda f: f[0] == "epinephrine",
              "norepinephrine at fat": lambda f: not f[1]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "thyroxine", "parts": ("pituitary", "thyroid", "adrenal", "nerve")}
VARIANTS = [{"case": c, "parts": ("adrenal", "pituitary", "nerve", "thyroid")}
            for c in SOURCE if c != "thyroxine"]
ANSWER = solve(**PARAMS)
