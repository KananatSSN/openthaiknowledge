"""Q111: how many kinds of pollen does an AABbCcDdEE plant make? Three gene pairs are mixed, so
2 x 2 x 2 = 8 (ค)."""

from otk.sets._support.inheritance_diagrams import POLLEN_PLANTS
from otk.sets._support.mendel_diagrams import gametes

PLANT = {"8 kinds": "three_mixed",
         "4 kinds": "two_mixed",
         "2 kinds": "one_mixed",
         "1 kind": "none_mixed"}
# plant: kinds of pollen, by listing every gamete
FACTS = {name: len(gametes(genotype)) for name, genotype in POLLEN_PLANTS.items()}


def solve(case="8 kinds", parts=("three_mixed", "two_mixed", "one_mixed", "none_mixed")):
    return "ABCD"[parts.index(PLANT[case])]


def check(case="8 kinds", parts=("three_mixed", "two_mixed", "one_mixed", "none_mixed")):
    wanted = {"8 kinds": lambda f: f == 8,
              "4 kinds": lambda f: f == 4,
              "2 kinds": lambda f: f == 2,
              "1 kind": lambda f: f == 1}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "8 kinds", "parts": ("three_mixed", "two_mixed", "one_mixed", "none_mixed")}
VARIANTS = [{"case": c, "parts": ("one_mixed", "three_mixed", "none_mixed", "two_mixed")}
            for c in PLANT if c != "8 kinds"]
ANSWER = solve(**PARAMS)
