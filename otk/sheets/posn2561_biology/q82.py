"""Q82: the cross gives 72 genotypes, not 108 (ข)."""

from itertools import product
from math import prod


PICTURE = {
    'three': 'cc',
    'one': 'bb',
    'hidden': 'aa',
    'half': 'ff',
}
# cross: (parent, parent, kinds of genotype, kinds of look)
FACTS = {
    'aa': ('Aa', 'AA', 2, 1),
    'bb': ('BB', 'bb', 1, 1),
    'cc': ('Cc', 'Cc', 3, 2),
    'ff': ('Ff', 'ff', 2, 2),
}
WANTED = {
    'three': lambda f: f[2] == 3,
    'one': lambda f: f[2] == 1,
    'hidden': lambda f: f[2:] == (2, 1),
    'half': lambda f: f[2:] == (2, 2),
}


def solve(case='three', parts=('aa', 'bb', 'cc', 'ff')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('aa', 'bb', 'cc', 'ff')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def options(one, other):
    """Kinds of genotype and of look from one gene of each parent."""
    kinds = {"".join(sorted(a + b)) for a, b in product(one, other)}
    return len(kinds), len({kind[0].isupper() for kind in kinds})


def paper():
    """The false claim about AaBBCcDdFfGG with AAbbCcDdffGg."""
    assert all(options(one, other) == (kinds, looks) for one, other, kinds, looks in FACTS.values())
    one, other = ([plant[i:i + 2] for i in range(0, 12, 2)] for plant in ("AaBBCcDdFfGG", "AAbbCcDdffGg"))
    each = [options(a, b) for a, b in zip(one, other)]
    recessive = sum(a[1].islower() and b[1].islower() for a, b in zip(one, other))
    cells = [2 ** sum(pair[0] != pair[1] for pair in plant) for plant in (one, other)]
    claims = {"ก": prod(looks for _, looks in each) == 8, "ข": prod(kinds for kinds, _ in each) == 108, "ค": recessive == 3, "ง": cells[0] > cells[1]}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'three', "parts": ('aa', 'bb', 'cc', 'ff')}
VARIANTS = [{"case": c, "parts": ('cc', 'aa', 'ff', 'bb')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
