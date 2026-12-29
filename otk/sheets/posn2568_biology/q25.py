"""Q25: the buck is C c(ch), so half the young are agouti; two agouti females and one chinchilla male: 3 x (1/4)^3 = 3/64 (ข)."""

PICTURE = {
    'paper': 'chinchilla',
    'white': 'albino',
    'top': 'agouti',
    'points': 'himalayan',
}
# coat: place in the order of dominance
FACTS = {
    'agouti': 0,
    'chinchilla': 1,
    'himalayan': 2,
    'albino': 3,
}
WANTED = {
    'paper': lambda f: f in (0, 1) and f != 0,
    'white': lambda f: f in (2, 3) and f != 2,
    'top': lambda f: f in (0, 3) and f != 3,
    'points': lambda f: f in (1, 2) and f != 1,
}


def solve(case='paper', parts=('agouti', 'chinchilla', 'himalayan', 'albino')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='paper', parts=('agouti', 'chinchilla', 'himalayan', 'albino')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Two agouti females and one chinchilla male among three young of C c1 x c2 c2."""
    from fractions import Fraction
    from itertools import product
    young = [(coat, sex) for coat in (0, 1) for sex in "FM"]          # equally likely
    hits = sum(sorted(litter) == [(0, "F"), (0, "F"), (1, "M")] for litter in product(young, repeat=3))
    chance = Fraction(hits, len(young) ** 3)
    return [mark for mark, top in zip("กขคง", (1, 3, 9, 27)) if Fraction(top, 64) == chance]


PARAMS = {"case": 'paper', "parts": ('agouti', 'chinchilla', 'himalayan', 'albino')}
VARIANTS = [{"case": c, "parts": ('himalayan', 'agouti', 'albino', 'chinchilla')} for c in PICTURE if c != 'paper']
ANSWER = solve(**PARAMS)
