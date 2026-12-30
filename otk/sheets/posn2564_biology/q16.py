"""Q16: a third child is a bald, colour-blind son with chance 3/4 x 1/4 = 3/16 (ข)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'bald_man': 'bald_man',
    'blind_man': 'blind_man',
    'bald_woman': 'bald_woman',
    'carrier': 'carrier_woman',
}
# person: (hair alleles, sex chromosomes with the sight allele on each X)
FACTS = {
    'bald_man': ('12', '+Y'),
    'blind_man': ('22', 'cY'),
    'bald_woman': ('11', '++'),
    'carrier_woman': ('12', '+c'),
}
WANTED = {
    'bald_man': lambda f: looks(*f) == (True, True, False),
    'blind_man': lambda f: looks(*f) == (True, False, True),
    'bald_woman': lambda f: looks(*f) == (False, True, False),
    'carrier': lambda f: "Y" not in f[1] and set(f[1]) == set("+c"),
}


def solve(case='bald_man', parts=('bald_man', 'blind_man', 'bald_woman', 'carrier_woman')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bald_man', parts=('bald_man', 'blind_man', 'bald_woman', 'carrier_woman')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def looks(hair, sex):
    """(is a man, is bald, is colour blind)."""
    man = "Y" in sex
    return man, hair.count("1") >= (1 if man else 2), "+" not in sex


def paper():
    """Find the only parents that fit the family, then test each claim."""
    def young(dad, mum):
        return [("".join(sorted(a + b)), "".join(sorted(x + y))) for a, b, x, y in product(dad[0], mum[0], dad[1], mum[1])]
    men = [(h, x + "Y") for h in ("11", "12", "22") for x in "+c"]
    women = [(h, x) for h in ("11", "12", "22") for x in ("++", "+c", "cc")]
    fits = [(d, w) for d, w in product(men, women) if looks(*d) == (True, True, False) and looks(*w) == (False, False, False)
            and {(True, False, True), (False, True, False)} <= {looks(*c) for c in young(d, w)}]
    (dad, mum), = fits
    share = lambda d, w: Fraction(sum(looks(*c) == (True, True, True) for c in young(d, w)), 16)
    girls = [("11", "++"), ("11", "+c")]
    sons = [looks(*c) for w in women if looks(*w) == (False, False, False) for c in young(("22", "cY"), w)]
    claims = {"ก": (dad, mum) == (("12", "+Y"), ("12", "++")), "ข": share(dad, mum) == Fraction(3, 16),
              "ค": sum(share(("22", "+Y"), w) for w in girls) / 2 == Fraction(1, 4), "ง": all(s == (True, False, False) for s in sons if s[0])}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'bald_man', "parts": ('bald_man', 'blind_man', 'bald_woman', 'carrier_woman')}
VARIANTS = [{"case": c, "parts": ('bald_woman', 'bald_man', 'carrier_woman', 'blind_man')} for c in PICTURE if c != 'bald_man']
ANSWER = solve(**PARAMS)
