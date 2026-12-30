"""Q84: each pair shows one of each with chance 1/2, so both pairs do with 1/4 (ข)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'both': 'both',
    'heads': 'heads',
    'small': 'small',
    'big': 'big',
}
# throw: (sides of the two small coins, sides of the two big ones)
FACTS = {
    'both': ('HT', 'HT'),
    'small': ('HT', 'TT'),
    'big': ('HH', 'HT'),
    'heads': ('HH', 'HH'),
}
WANTED = {
    'both': lambda f: chance(f) == Fraction(1, 4),
    'heads': lambda f: chance(f) == Fraction(1, 16),
    'small': lambda f: f[0] == "HT" and f[1] != "HT",
    'big': lambda f: f[1] == "HT" and f[0] != "HT",
}


def solve(case='both', parts=('both', 'small', 'big', 'heads')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('both', 'small', 'big', 'heads')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def chance(throw):
    """Count the throws of four coins that look like this one."""
    throws = list(product("HT", repeat=4))
    alike = [t for t in throws if (sorted(t[:2]), sorted(t[2:])) == (sorted(throw[0]), sorted(throw[1]))]
    return Fraction(len(alike), len(throws))


def paper():
    """One head and one tail in each kind of coin."""
    options = {"ก": Fraction(1, 8), "ข": Fraction(1, 4), "ค": Fraction(1, 2), "ง": Fraction(1)}
    return [mark for mark, value in options.items() if value == chance(FACTS["both"])]


PARAMS = {"case": 'both', "parts": ('both', 'small', 'big', 'heads')}
VARIANTS = [{"case": c, "parts": ('big', 'both', 'heads', 'small')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
