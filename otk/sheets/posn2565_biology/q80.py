"""Q80: with two traits the young can look like neither parent, so ง is the false claim."""

from itertools import product

PICTURE = {
    'new': 'like_neither',
    'one': 'like_one',
    'split': 'mixed',
    'pure': 'all_alike',
}
# cross: (parents, young), each seed as (yellow, round)
FACTS = {
    'like_one': (((1, 1), (0, 0)), ((1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1))),
    'like_neither': (((1, 0), (0, 1)), ((1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1))),
    'mixed': (((1, 1), (1, 1)), ((1, 1), (1, 1), (1, 0), (0, 1), (1, 1), (0, 0))),
    'all_alike': (((0, 0), (0, 0)), ((0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0))),
}
WANTED = {
    'new': lambda f: not set(f[1]) & set(f[0]),
    'one': lambda f: len(set(f[0])) == 2 and len(set(f[1]) & set(f[0])) == 1,
    'split': lambda f: len(set(f[1])) > 1,
    'pure': lambda f: set(f[0]) == set(f[1]),
}


def solve(case='new', parts=('like_one', 'like_neither', 'mixed', 'all_alike')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='new', parts=('like_one', 'like_neither', 'mixed', 'all_alike')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Cross every pair of true-breeding plants and test the four claims."""
    looks = lambda plant: tuple(any(gene) for gene in plant)
    bred = {}
    for traits in (1, 2):
        pure = list(product(((0, 0), (1, 1)), repeat=traits))
        bred[traits] = [(looks(p), looks(q), {looks(tuple(zip(g, h))) for g in product(*p) for h in product(*q)}) for p in pure for q in pure]
    alike = lambda n: all(len(young) == 1 for _, _, young in bred[n])
    like_parent = lambda n: all(young <= {p, q} for p, q, young in bred[n])
    claims = {"ก": alike(1), "ข": like_parent(1), "ค": alike(2), "ง": like_parent(2)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'new', "parts": ('like_one', 'like_neither', 'mixed', 'all_alike')}
VARIANTS = [{"case": c, "parts": ('mixed', 'like_one', 'all_alike', 'like_neither')} for c in PICTURE if c != 'new']
ANSWER = solve(**PARAMS)
