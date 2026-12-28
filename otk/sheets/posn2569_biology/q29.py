"""Q29: when does selfing Aa give the same ratio of genotypes and phenotypes? With incomplete dominance and with
codominance (ข): Aa looks different from AA, so both ratios are 1 : 2 : 1."""

from collections import Counter
from itertools import product

#: Four offspring of a one-gene cross: (red, pink, white).
RATIOS = {"incomplete_self": (1, 2, 1), "complete_self": (3, 0, 1), "test_cross": (2, 0, 2), "back_cross": (2, 2, 0)}
PICTURE = {"incomplete, Aa x Aa": "incomplete_self", "complete, Aa x Aa": "complete_self",
           "complete, Aa x aa": "test_cross", "incomplete, Aa x AA": "back_cross"}
LOOKS = {"incomplete": {"AA": "red", "Aa": "pink", "aa": "white"}, "complete": {"AA": "red", "Aa": "red", "aa": "white"},
         "codominance": {"AA": "red", "Aa": "red and white", "aa": "white"}}


def solve(case='incomplete, Aa x Aa', parts=('incomplete_self', 'complete_self', 'test_cross', 'back_cross')):
    return "ABCD"[parts.index(PICTURE[case])]


def cross(one, two):
    return Counter("".join(sorted(pair)) for pair in product(one, two))


def check(case="incomplete, Aa x Aa", parts=('incomplete_self', 'complete_self', 'test_cross', 'back_cross')):
    kind, parents = case.split(", ")
    looks = Counter()
    for genotype, n in cross(*parents.split(" x ")).items():
        looks[LOOKS[kind][genotype]] += n
    wanted = looks["red"], looks["pink"], looks["white"]
    found = [mark for mark, part in zip("ABCD", parts) if RATIOS[part] == wanted]
    return found[0] if len(found) == 1 else None


def same_ratio(kind):
    """Does selfing Aa give one phenotype for each genotype?"""
    return len({LOOKS[kind][genotype] for genotype in cross("Aa", "Aa")}) == len(cross("Aa", "Aa"))


PARAMS = {"case": 'incomplete, Aa x Aa', "parts": ('incomplete_self', 'complete_self', 'test_cross', 'back_cross')}
VARIANTS = [{"case": c, "parts": ('test_cross', 'incomplete_self', 'back_cross', 'complete_self')} for c in PICTURE if c != 'incomplete, Aa x Aa']
ANSWER = solve(**PARAMS)
