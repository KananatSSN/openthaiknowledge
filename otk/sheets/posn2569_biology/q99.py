"""Q99: the fly has three pairs besides X and Y, so its gametes are 3 + X or 3 + Y (ข) and 2n = 8. The caption says
'oocyte', but a cell with a Y comes from a male."""

PICTURE = {
    'male': 'male',
    'female': 'female',
    'egg': 'x_gamete',
    'son': 'y_gamete',
}
# cell: (chromosomes that are not sex chromosomes, sex chromosomes)
FACTS = {
    'male': (6, 'XY'),
    'female': (6, 'XX'),
    'x_gamete': (3, 'X'),
    'y_gamete': (3, 'Y'),
}
WANTED = {
    'male': lambda f: f[1] == "XY",
    'female': lambda f: f[1] == "XX",
    'egg': lambda f: f[1] == "X",
    'son': lambda f: f[1] == "Y",
}


def solve(case='male', parts=('male', 'female', 'x_gamete', 'y_gamete')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='male', parts=('male', 'female', 'x_gamete', 'y_gamete')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Gametes and chromosome number of the photographed fly: three pairs, an X and a Y."""
    pairs, sexes = 3, "XY"
    gametes = {(pairs, sex) for sex in sexes}
    says = {"ก": sexes == "XX", "ข": gametes == {(3, "X"), (3, "Y")}, "ค": False, "ง": 2 * pairs + len(sexes) == 16}   # ค: all four sperm develop
    return [option for option, true in says.items() if true]


PARAMS = {"case": 'male', "parts": ('male', 'female', 'x_gamete', 'y_gamete')}
VARIANTS = [{"case": c, "parts": ('x_gamete', 'male', 'y_gamete', 'female')} for c in PICTURE if c != 'male']
ANSWER = solve(**PARAMS)
