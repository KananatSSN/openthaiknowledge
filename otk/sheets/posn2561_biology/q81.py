"""Q81: a plant hybrid for four genes makes 16 kinds of sex cell, not 8 (ก)."""

from fractions import Fraction
from itertools import product


PICTURE = {
    'two': 'two',
    'four': 'four',
    'eight': 'eight',
    'sixteen': 'sixteen',
}
# plant: (genotype, number of kinds of sex cell)
FACTS = {
    'two': ('TtPPRRYY', 2),
    'four': ('TtPpRRYY', 4),
    'eight': ('TtPpRrYY', 8),
    'sixteen': ('TtPpRrYy', 16),
}
WANTED = {
    'two': lambda f: f[0] == "TtPPRRYY",
    'four': lambda f: f[0] == "TtPpRRYY",
    'eight': lambda f: f[0] == "TtPpRrYY",
    'sixteen': lambda f: f[0] == "TtPpRrYy",
}


def solve(case='two', parts=('two', 'four', 'eight', 'sixteen')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='two', parts=('two', 'four', 'eight', 'sixteen')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def sex_cells(plant):
    """Every kind of sex cell of a plant written like 'TtPp'."""
    return {"".join(cell) for cell in product(*(plant[i:i + 2] for i in range(0, len(plant), 2)))}


def young(one, other):
    return {tuple("".join(sorted(a + b)) for a, b in zip(x, y)) for x in sex_cells(one) for y in sex_cells(other)}


def paper():
    """The false claim, using the table of question 80."""
    assert all(len(sex_cells(plant)) == n for plant, n in FACTS.values())
    like_parents = Fraction(3, 4) ** 3
    white = [plant for plant in young("TTPPRR", "TtPpRr") if plant[1] == "pp"]
    selfed = young("RrYy", "RrYy")
    claims = {"ก": len(sex_cells("TtPpRrYy")) == 8, "ข": like_parents < Fraction(1, 2), "ค": not white, "ง": len(selfed) == 9 and len({(r[0], y[0]) for r, y in selfed}) == 4}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'two', "parts": ('two', 'four', 'eight', 'sixteen')}
VARIANTS = [{"case": c, "parts": ('eight', 'two', 'sixteen', 'four')} for c in PICTURE if c != 'two']
ANSWER = solve(**PARAMS)
