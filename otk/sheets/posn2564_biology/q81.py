"""Q81: clear tiles let red show from either place, giving Mendel's 3 to 1; two opaque ones give 1 to 1 (ข)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'hidden': 'hidden',
    'test': 'test',
    'blend': 'blend',
    'pure': 'pure',
}
# cross: offspring of 400 (purple, pink, white)
FACTS = {
    'hidden': (300, 0, 100),
    'test': (200, 0, 200),
    'blend': (100, 200, 100),
    'pure': (400, 0, 0),
}
WANTED = {
    'hidden': lambda f: f == expected("Pp", "Pp", False),
    'test': lambda f: f == expected("Pp", "pp", False),
    'blend': lambda f: f == expected("Pp", "Pp", True),
    'pure': lambda f: f == expected("PP", "pp", False),
}


def solve(case='hidden', parts=('hidden', 'test', 'blend', 'pure')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hidden', parts=('hidden', 'test', 'blend', 'pure')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def expected(one, other, blends, total=400):
    """Offspring by flower colour from every pairing of the parents' alleles."""
    young = [a + b for a, b in product(one, other)]
    pink = sum(set(g) == {"P", "p"} for g in young) if blends else 0
    white = young.count("pp")
    return tuple(n * total // len(young) for n in (len(young) - pink - white, pink, white))


def seen(red_clear, other_clear):
    """Share of draws that look red when two tiles are stacked in random order."""
    share = Fraction(0)
    for top, below in product(("red", "other"), repeat=2):
        clear = red_clear if top == "red" else other_clear
        looks = "red" if top == "red" or (clear and below == "red") else "other"
        share += Fraction(looks == "red", 4)
    return share


def paper():
    """The trials whose colours come out three to one."""
    trials = {"A": seen(False, False), "B": seen(True, True), "C": seen(False, True)}
    good = {name for name, share in trials.items() if share == Fraction(3, 4)}
    rows = {"ก": {"A", "B"}, "ข": {"B", "C"}, "ค": {"A", "C"}, "ง": {"A", "B", "C"}}
    return [mark for mark, row in rows.items() if row == good]


PARAMS = {"case": 'hidden', "parts": ('hidden', 'test', 'blend', 'pure')}
VARIANTS = [{"case": c, "parts": ('blend', 'hidden', 'pure', 'test')} for c in PICTURE if c != 'hidden']
ANSWER = solve(**PARAMS)
