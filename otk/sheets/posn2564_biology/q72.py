"""Q72: marking and recapture suits animals that stay put, such as fish in a pond (ข)."""

from fractions import Fraction

PICTURE = {
    'hundred': 'hundred',
    'fifty': 'fifty',
    'many': 'many',
    'seventy': 'seventy',
}
# pond: (marked and set free, caught later, marked among those)
FACTS = {
    'hundred': (20, 10, 2),
    'fifty': (20, 10, 4),
    'many': (30, 10, 2),
    'seventy': (24, 9, 3),
}
WANTED = {
    'hundred': lambda f: estimate(f) == 100,
    'fifty': lambda f: estimate(f) == 50,
    'many': lambda f: estimate(f) == max(estimate(g) for g in FACTS.values()),
    'seventy': lambda f: estimate(f) == 72,
}


def solve(case='hundred', parts=('hundred', 'fifty', 'many', 'seventy')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hundred', parts=('hundred', 'fifty', 'many', 'seventy')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def estimate(catch):
    """Animals in the pond, from equal shares of marked ones."""
    marked, caught, again = catch
    return Fraction(marked * caught, again)


def paper():
    """The place whose animals neither leave nor arrive between the two catches."""
    closed = {"ก": False, "ข": True, "ค": False, "ง": False}       # orchard birds, pond fish, field rats, stream frogs
    return [mark for mark, holds in closed.items() if holds]


PARAMS = {"case": 'hundred', "parts": ('hundred', 'fifty', 'many', 'seventy')}
VARIANTS = [{"case": c, "parts": ('many', 'hundred', 'seventy', 'fifty')} for c in PICTURE if c != 'hundred']
ANSWER = solve(**PARAMS)
