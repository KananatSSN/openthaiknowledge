"""Q86: an A and a B parent can have young of four genotypes, not three, so ง is the false claim."""

from itertools import product

PICTURE = {
    'hidden': 'hidden',
    'all': 'four_kinds',
    'double': 'both_ab',
    'unlike': 'no_parent',
}
# family: (grandparents, parents, children)
FACTS = {
    'hidden': (('A', 'A', 'A', 'A'), ('A', 'A'), ('A', 'O')),
    'both_ab': (('A', 'B', 'A', 'B'), ('AB', 'AB'), ('A', 'AB', 'B')),
    'four_kinds': (('A', 'O', 'B', 'O'), ('A', 'B'), ('A', 'B', 'AB', 'O')),
    'no_parent': (('O', 'O', 'A', 'B'), ('O', 'AB'), ('A', 'B')),
}
WANTED = {
    'hidden': lambda f: set(f[0]) == {"A"} and "O" in f[2],
    'all': lambda f: len(set(f[2])) == 4,
    'double': lambda f: set(f[1]) == {"AB"},
    'unlike': lambda f: not set(f[2]) & set(f[1]),
}


def solve(case='hidden', parts=('hidden', 'both_ab', 'four_kinds', 'no_parent')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hidden', parts=('hidden', 'both_ab', 'four_kinds', 'no_parent')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Try every parent genotype for each claim."""
    kinds = {"A": ("AA", "AO"), "B": ("BB", "BO"), "AB": ("AB",), "O": ("OO",)}
    group = {frozenset(g): name for name, gs in kinds.items() for g in gs}
    young = lambda p, q: {frozenset((a, b)) for a in p for b in q}
    pairs = lambda one, two: list(product(kinds[one], kinds[two]))
    claims = {"ก": any(young(p, q) - {frozenset(p), frozenset(q)} for p, q in pairs("A", "A")),
              "ข": any(group[child] != "AB" for p, q in pairs("AB", "AB") for child in young(p, q)),
              "ค": any(frozenset("O") in young(p, q) for p, q in pairs("A", "A")),     # each AO parent can come from A x A
              "ง": max(len(young(p, q)) for p, q in pairs("A", "B")) == 3}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'hidden', "parts": ('hidden', 'both_ab', 'four_kinds', 'no_parent')}
VARIANTS = [{"case": c, "parts": ('four_kinds', 'hidden', 'no_parent', 'both_ab')} for c in PICTURE if c != 'hidden']
ANSWER = solve(**PARAMS)
