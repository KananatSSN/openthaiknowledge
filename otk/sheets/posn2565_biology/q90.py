"""Q90: a gene pool is all the alleles of a population (ก)."""

from fractions import Fraction

PICTURE = {
    'seventy': 'most',
    'equal': 'half',
    'ninety': 'nearly',
    'fixed': 'fixed',
}
# pool of 20 alleles: how many are A
FACTS = {
    'half': 10,
    'most': 14,
    'nearly': 18,
    'fixed': 20,
}
WANTED = {
    'seventy': lambda f: Fraction(f, 20) == Fraction(7, 10),
    'equal': lambda f: Fraction(f, 20) == Fraction(1, 2),
    'ninety': lambda f: Fraction(f, 20) == Fraction(9, 10),
    'fixed': lambda f: f == 20,
}


def solve(case='seventy', parts=('half', 'most', 'nearly', 'fixed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='seventy', parts=('half', 'most', 'nearly', 'fixed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'seventy', "parts": ('half', 'most', 'nearly', 'fixed')}
VARIANTS = [{"case": c, "parts": ('nearly', 'half', 'fixed', 'most')} for c in PICTURE if c != 'seventy']
ANSWER = solve(**PARAMS)
