"""Q123: whose removal leaves a person weak and swollen all over? The thyroid's (ก): without
thyroxine the body slows down and the skin swells (myxoedema)."""

GLAND = {"weak and swollen": "thyroid",
         "calcium falls": "parathyroid",
         "salt is lost": "adrenal",
         "sugar rises": "pancreas"}
# gland: its hormones
FACTS = {"thyroid": {"thyroxine", "calcitonin"}, "parathyroid": {"PTH"},
         "adrenal": {"cortisol", "aldosterone", "adrenaline"}, "pancreas": {"insulin", "glucagon"}}


def solve(case="weak and swollen", parts=("thyroid", "parathyroid", "adrenal", "pancreas")):
    return parts.index(GLAND[case]) + 1


def check(case="weak and swollen", parts=("thyroid", "parathyroid", "adrenal", "pancreas")):
    wanted = {"weak and swollen": lambda f: "thyroxine" in f,
              "calcium falls": lambda f: "PTH" in f,
              "salt is lost": lambda f: "aldosterone" in f,
              "sugar rises": lambda f: "insulin" in f}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "weak and swollen", "parts": ("thyroid", "parathyroid", "adrenal", "pancreas")}
VARIANTS = [{"case": c, "parts": ("adrenal", "thyroid", "pancreas", "parathyroid")}
            for c in GLAND if c != "weak and swollen"]
ANSWER = solve(**PARAMS)
