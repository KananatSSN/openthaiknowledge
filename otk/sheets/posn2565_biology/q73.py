"""Q73: (10 - 5) / 500 is 1.0 % (ค)."""

from fractions import Fraction

PICTURE = {
    'one': 'slow',
    'three': 'fast',
    'zero': 'steady',
    'minus': 'falling',
}
# herd: (counted at the start, born in the year, died in the year)
FACTS = {
    'slow': (500, 10, 5),
    'fast': (200, 10, 4),
    'steady': (1000, 8, 8),
    'falling': (400, 4, 12),
}
WANTED = {
    'one': lambda f: rate(f) == 1,
    'three': lambda f: rate(f) == 3,
    'zero': lambda f: rate(f) == 0,
    'minus': lambda f: rate(f) < 0,
}


def solve(case='one', parts=('slow', 'fast', 'steady', 'falling')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one', parts=('slow', 'fast', 'steady', 'falling')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def rate(herd):
    """Percent growth in the year."""
    start, born, died = herd
    return Fraction(100 * (born - died), start)


def paper():
    """Work the paper's herd out and match it to the options."""
    options = {"ก": Fraction(1, 10), "ข": Fraction(1, 5), "ค": Fraction(1), "ง": Fraction(2)}
    return [mark for mark, value in options.items() if value == rate((500, 10, 5))]


PARAMS = {"case": 'one', "parts": ('slow', 'fast', 'steady', 'falling')}
VARIANTS = [{"case": c, "parts": ('steady', 'slow', 'falling', 'fast')} for c in PICTURE if c != 'one']
ANSWER = solve(**PARAMS)
