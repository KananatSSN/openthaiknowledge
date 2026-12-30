"""Q92: q = 1/80, so about 2,469 carriers in 100,000, near 2,500 (ข)."""

from fractions import Fraction
from math import isqrt


PICTURE = {
    'half': 'half',
    'third': 'third',
    'fifth': 'fifth',
    'tenth': 'tenth',
}
# group: (share of allele a in tenths, people aa, people Aa) among 100
FACTS = {
    'half': (5, 25, 50),
    'third': (3, 9, 42),
    'fifth': (2, 4, 32),
    'tenth': (1, 1, 18),
}
WANTED = {
    'half': lambda f: f[0] == 5,
    'third': lambda f: f[0] == 3,
    'fifth': lambda f: f[0] == 2,
    'tenth': lambda f: f[0] == 1,
}


def solve(case='half', parts=('half', 'third', 'fifth', 'tenth')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='half', parts=('half', 'third', 'fifth', 'tenth')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def carriers(one_in, people):
    """Expected carriers when one person in a square number is affected."""
    root = isqrt(one_in)
    assert root * root == one_in
    q = Fraction(1, root)
    return 2 * q * (1 - q) * people


def paper():
    """The option nearest the expected number of carriers."""
    for tenths, sick, carry in FACTS.values():
        q = Fraction(tenths, 10)
        assert (100 * q * q, 200 * q * (1 - q)) == (sick, carry)
    options = {"ก": 1250, "ข": 2500, "ค": 5000, "ง": 12800}
    wanted = carriers(6400, 100000)
    return [min(options, key=lambda mark: abs(options[mark] - wanted))]


PARAMS = {"case": 'half', "parts": ('half', 'third', 'fifth', 'tenth')}
VARIANTS = [{"case": c, "parts": ('fifth', 'half', 'tenth', 'third')} for c in PICTURE if c != 'half']
ANSWER = solve(**PARAMS)
