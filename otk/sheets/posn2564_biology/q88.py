"""Q88: two looks times three looks make six, and 3/4 of 1/2 is 0.375 (ง)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'parent': 'parent',
    'red': 'red',
    'shortpink': 'shortpink',
    'rare': 'rare',
}
# young plant: (height, flower)
FACTS = {
    'parent': ('tall', 'pink'),
    'red': ('tall', 'red'),
    'shortpink': ('short', 'pink'),
    'rare': ('short', 'white'),
}
WANTED = {
    'parent': lambda f: chance(f) == Fraction(3, 8),
    'red': lambda f: chance(f) == Fraction(3, 16),
    'shortpink': lambda f: chance(f) == Fraction(1, 8),
    'rare': lambda f: chance(f) == Fraction(1, 16),
}


def solve(case='parent', parts=('parent', 'red', 'shortpink', 'rare')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='parent', parts=('parent', 'red', 'shortpink', 'rare')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def young():
    """The looks of all sixteen equally likely young of two Tt Rr plants."""
    colour = {0: "white", 1: "pink", 2: "red"}
    return [("tall" if "T" in t else "short", colour[r.count("R")]) for t in map("".join, product("Tt", repeat=2)) for r in map("".join, product("Rr", repeat=2))]


def chance(look):
    """Share of the young with this look."""
    return Fraction(young().count(look), len(young()))


def paper():
    """How many looks there are, and how often the parents' own look comes back."""
    found = len(set(young())), chance(FACTS["parent"])
    rows = {"ก": (4, Fraction(1, 4)), "ข": (4, Fraction(3, 8)), "ค": (6, Fraction(1, 4)), "ง": (6, Fraction(3, 8))}
    return [mark for mark, row in rows.items() if row == found]


PARAMS = {"case": 'parent', "parts": ('parent', 'red', 'shortpink', 'rare')}
VARIANTS = [{"case": c, "parts": ('shortpink', 'parent', 'rare', 'red')} for c in PICTURE if c != 'parent']
ANSWER = solve(**PARAMS)
