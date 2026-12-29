"""Q85: young with the same genotype as the first parent can occur, so ง is the false claim."""

from itertools import product

PICTURE = {
    'six': 'six',
    'nine': 'nine',
    'four': 'four',
    'two': 'two',
}
# cross: for each gene, the two parents' plain alleles out of two
FACTS = {
    'two': ((1, 2), (2, 2), (2, 2)),
    'four': ((1, 2), (1, 2), (2, 2)),
    'six': ((1, 2), (1, 1), (2, 2)),
    'nine': ((1, 1), (1, 1), (2, 2)),
}
WANTED = {
    'six': lambda f: count(f) == 6,
    'nine': lambda f: count(f) == 9,
    'four': lambda f: count(f) == 4,
    'two': lambda f: count(f) == 2,
}


def solve(case='six', parts=('two', 'four', 'six', 'nine')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='six', parts=('two', 'four', 'six', 'nine')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def young(cross):
    """All genotypes of the young, as plain alleles for each gene."""
    gives = {2: (1,), 1: (0, 1), 0: (0,)}
    return set(product(*({a + b for a in gives[one] for b in gives[two]} for one, two in cross)))


def count(cross):
    """How many genotypes."""
    return len(young(cross))


def paper():
    """AA'BB'CCDD' x AABB'CC'DD, where every genotype has its own look."""
    cross = ((1, 2), (1, 1), (2, 1), (1, 2))
    parents = {tuple(pair[k] for pair in cross) for k in (0, 1)}
    claims = {"ก": count(cross) == 24, "ข": count(cross) == 24, "ค": bool(young(cross) & parents), "ง": not young(cross) & parents}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'six', "parts": ('two', 'four', 'six', 'nine')}
VARIANTS = [{"case": c, "parts": ('six', 'two', 'nine', 'four')} for c in PICTURE if c != 'six']
ANSWER = solve(**PARAMS)
