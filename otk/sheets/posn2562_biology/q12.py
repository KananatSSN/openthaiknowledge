"""Q12: two rabbits with 20 cm ears can carry different genes and have longer-eared young (ก is false)."""

from collections import Counter
from itertools import product

PICTURE = {
    'three': 'three',
    'half': 'half',
    'none': 'none',
    'all': 'all',
}
# rabbit: dominant alleles held at each of five genes
FACTS = {
    'none': (0, 0, 0, 0, 0),
    'half': (1, 1, 1, 1, 1),
    'three': (2, 2, 2, 0, 0),
    'all': (2, 2, 2, 2, 2),
}
WANTED = {
    'three': lambda f: ears(f) == 24,
    'half': lambda f: ears(f) == 22.5,
    'none': lambda f: ears(f) == 15,
    'all': lambda f: ears(f) == 30,
}


def solve(case='three', parts=('none', 'half', 'three', 'all')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('none', 'half', 'three', 'all')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def ears(doses):
    """Centimetres of ear for the dominant alleles held."""
    return 15 + 1.5 * sum(doses)


def paper():
    """Try the claims by listing crosses."""
    def young(one, two):
        gametes = [[{0: (0,), 1: (0, 1), 2: (1,)}[d] for d in parent] for parent in (one, two)]
        return Counter(ears(tuple(map(sum, zip(g, h)))) for g in product(*gametes[0]) for h in product(*gametes[1]))
    short = [d for d in product((0, 1, 2), repeat=5) if sum(d) == 3]     # 19.5 cm, the length nearest 20
    het = young(FACTS["half"], FACTS["half"])
    claims = {"ก": all(max(young(short[0], other)) <= ears(other) for other in short), "ข": ears(FACTS["three"]) == 24,
              "ค": max(het, key=het.get) == 22.5, "ง": set(young(FACTS["none"], FACTS["all"])) == {22.5}}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'three', "parts": ('none', 'half', 'three', 'all')}
VARIANTS = [{"case": c, "parts": ('three', 'none', 'all', 'half')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
