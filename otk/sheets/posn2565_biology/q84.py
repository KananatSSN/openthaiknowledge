"""Q84: with incomplete dominance the count of looks rises from 4 to 9 (ค); the chance in ง changes too."""

from collections import Counter
from itertools import product

PICTURE = {
    'nine': 'both',
    'four': 'neither',
    'six': 'colour',
    'same': 'first',
}
# grid: (colour blends in hybrids, petal width blends in hybrids); None when all young are alike
FACTS = {
    'neither': (False, False),
    'colour': (True, False),
    'both': (True, True),
    'first': (None, None),
}
WANTED = {
    'nine': lambda f: looks(f) == 9,
    'four': lambda f: looks(f) == 4,
    'six': lambda f: looks(f) == 6,
    'same': lambda f: looks(f) == 1,
}


def solve(case='nine', parts=('neither', 'colour', 'both', 'first')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nine', parts=('neither', 'colour', 'both', 'first')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def looks(blends):
    """Different looks among the F2 young."""
    kinds = 1
    for blend in blends:
        kinds *= 1 if blend is None else 3 if blend else 2
    return kinds


def paper():
    """Count one F2 under both rules and list every claim that fails."""
    young = Counter(tuple(a + b for a, b in zip(p, q)) for p in product((0, 1), repeat=2) for q in product((0, 1), repeat=2))
    full, blend = (lambda g: tuple(n > 0 for n in g)), (lambda g: g)
    seen = {rule: Counter() for rule in (full, blend)}
    for child, n in young.items():
        for rule in seen:
            seen[rule][rule(child)] += n
    parents = ((2, 2), (0, 0))
    like = {rule: sum(seen[rule][rule(p)] for p in parents) for rule in seen}
    claims = {"ก": True, "ข": True,                          # genotypes do not depend on the rule
              "ค": len(seen[full]) == len(seen[blend]), "ง": like[full] == like[blend]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'nine', "parts": ('neither', 'colour', 'both', 'first')}
VARIANTS = [{"case": c, "parts": ('both', 'neither', 'first', 'colour')} for c in PICTURE if c != 'nine']
ANSWER = solve(**PARAMS)
