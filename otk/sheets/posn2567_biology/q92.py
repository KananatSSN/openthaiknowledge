"""Q92: 20 of 50,000 are aa, so a is 0.02 and A is 0.98 (ข)."""

PICTURE = {
    'q1': 'tenth',
    'q2': 'fifth',
    'p7': 'three_tenths',
    'p6': 'two_fifths',
}
# population: turtles of genotype aa among one hundred
FACTS = {
    'tenth': 1,
    'fifth': 4,
    'three_tenths': 9,
    'two_fifths': 16,
}
WANTED = {
    'q1': lambda f: f * 100 == 10 ** 2,
    'q2': lambda f: f * 100 == 20 ** 2,
    'p7': lambda f: f * 100 == (100 - 70) ** 2,
    'p6': lambda f: f * 100 == (100 - 60) ** 2,
}


def solve(case='q1', parts=('tenth', 'fifth', 'three_tenths', 'two_fifths')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='q1', parts=('tenth', 'fifth', 'three_tenths', 'two_fifths')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option equal to p and q from the share of aa."""
    q = (20 / 50_000) ** 0.5
    options = {"ก": (0.996, 0.004), "ข": (0.980, 0.020), "ค": (0.9996, 0.0004), "ง": (0.098, 0.002)}
    return [mark for mark, (big, small) in options.items() if abs(1 - q - big) < 1e-9 and abs(q - small) < 1e-9]


PARAMS = {"case": 'q1', "parts": ('tenth', 'fifth', 'three_tenths', 'two_fifths')}
VARIANTS = [{"case": c, "parts": ('three_tenths', 'tenth', 'two_fifths', 'fifth')} for c in PICTURE if c != 'q1']
ANSWER = solve(**PARAMS)
