"""Q87: which part keeps the lining of the womb thick five months into pregnancy and helps the
placenta stay attached? The corpus luteum (ค), through progesterone.

Paper problem: by the fifth month the placenta makes nearly all the progesterone. The corpus
luteum matters most in the first ten weeks or so. ค is recorded, as the placenta is not a
choice. The generator shows both sources as curves."""

from otk.sets._support.reproduction_diagrams import PREGNANCY_HORMONES, hormone_level

CURVE = {"early progesterone": "luteal",
         "progesterone at month 5": "placental",
         "from the embryo": "hcg",
         "held down": "fsh"}
# hormone: level at weeks 1, 5, 10, 20 and 40, read from the curves
FACTS = {name: tuple(hormone_level(name, week) for week in (1, 5, 10, 20, 40)) for name in PREGNANCY_HORMONES}


def solve(case="early progesterone", parts=("hcg", "luteal", "placental", "fsh")):
    return parts.index(CURVE[case]) + 1


def check(case="early progesterone", parts=("hcg", "luteal", "placental", "fsh")):
    wanted = {"early progesterone": lambda f: f[1] == max(f),
              "progesterone at month 5": lambda f: f[4] == max(f),
              "from the embryo": lambda f: f[2] == max(f),
              "held down": lambda f: f[0] == max(f)}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "early progesterone", "parts": ("hcg", "luteal", "placental", "fsh")}
VARIANTS = [{"case": c, "parts": ("placental", "hcg", "fsh", "luteal")}
            for c in CURVE if c != "early progesterone"]
ANSWER = solve(**PARAMS)
