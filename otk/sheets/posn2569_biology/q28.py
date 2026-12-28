"""Q28: one dominant allele of either gene makes the flower purple. AaBb x AaBb gives 1/16 white (ก)."""

from collections import Counter
from itertools import product

#: Sixteen offspring of AaBb x AaBb: (purple, pink, white).
GRIDS = {"either_gene": (15, 0, 1), "both_genes": (9, 0, 7), "aa_hides": (9, 3, 4), "a_hides": (12, 3, 1)}
PICTURE = {"either is enough": "either_gene", "both are needed": "both_genes", "aa is white": "aa_hides",
           "A is purple": "a_hides"}
#: The flower colour of a plant that has (a dominant A?, a dominant B?).
RULES = {
    "either is enough": lambda a, b: "purple" if a or b else "white",
    "both are needed": lambda a, b: "purple" if a and b else "white",
    "aa is white": lambda a, b: "white" if not a else "purple" if b else "pink",
    "A is purple": lambda a, b: "purple" if a else "pink" if b else "white",
}


def solve(case='either is enough', parts=('either_gene', 'both_genes', 'aa_hides', 'a_hides')):
    return "ABCD"[parts.index(PICTURE[case])]


def punnett(case):
    gametes = ["".join(g) for g in product("Aa", "Bb")]
    count = Counter(RULES[case]("A" in one[0] + two[0], "B" in one[1] + two[1]) for one, two in product(gametes, repeat=2))
    return count["purple"], count["pink"], count["white"]


def check(case="either is enough", parts=('either_gene', 'both_genes', 'aa_hides', 'a_hides')):
    found = [mark for mark, part in zip("ABCD", parts) if GRIDS[part] == punnett(case)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'either is enough', "parts": ('either_gene', 'both_genes', 'aa_hides', 'a_hides')}
VARIANTS = [{"case": c, "parts": ('aa_hides', 'either_gene', 'a_hides', 'both_genes')} for c in PICTURE if c != 'either is enough']
ANSWER = solve(**PARAMS)
