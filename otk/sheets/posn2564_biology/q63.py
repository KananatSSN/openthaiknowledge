"""Q63: in one plant a firm cell has a higher water potential than a limp one (ค)."""

from fractions import Fraction

PICTURE = {
    'firm': 'firm',
    'limp': 'limp',
    'highest': 'pure',
    'lowest': 'syrup',
}
# place: (solute potential, pressure potential) in megapascals
FACTS = {
    'pure': (0.0, 0.0),
    'firm': (-0.8, 0.6),
    'limp': (-0.8, 0.0),
    'syrup': (-2.0, 0.0),
}
WANTED = {
    'firm': lambda f: total(f) == Fraction(-1, 5),
    'limp': lambda f: total(f) == Fraction(-4, 5),
    'highest': lambda f: total(f) == max(total(g) for g in FACTS.values()),
    'lowest': lambda f: total(f) == min(total(g) for g in FACTS.values()),
}


def solve(case='firm', parts=('pure', 'firm', 'limp', 'syrup')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='firm', parts=('pure', 'firm', 'limp', 'syrup')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def total(place):
    """Water potential: solute part and pressure part added, kept exact."""
    return sum(Fraction(str(v)) for v in place)


def paper():
    """Water runs from high to low, so rank the places of each claim."""
    soil, root, leaf = 3, 2, 1                               # ranks while a plant draws water up
    claims = {"ก": leaf > root, "ข": total(FACTS["pure"]) < total(FACTS["syrup"]), "ค": total(FACTS["firm"]) > total(FACTS["limp"]), "ง": root > soil}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'firm', "parts": ('pure', 'firm', 'limp', 'syrup')}
VARIANTS = [{"case": c, "parts": ('limp', 'pure', 'syrup', 'firm')} for c in PICTURE if c != 'firm']
ANSWER = solve(**PARAMS)
