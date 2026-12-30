"""Q98: an Rh-negative mother harms her second Rh-positive child (ค)."""

PICTURE = {
    'harmed': 'second',
    'first': 'first',
    'reverse': 'reverse',
    'match': 'match',
}
# pair: (mother's Rh, child's Rh, which such child, does antibody attack the child?)
FACTS = {
    'first': ('-', '+', 1, False),
    'second': ('-', '+', 2, True),
    'reverse': ('+', '-', 2, False),
    'match': ('-', '-', 2, False),
}
WANTED = {
    'harmed': lambda f: f[3],
    'first': lambda f: f[:3] == ("-", "+", 1),
    'reverse': lambda f: f[:2] == ("+", "-"),
    'match': lambda f: f[0] == f[1] == "-",
}


def solve(case='harmed', parts=('first', 'second', 'reverse', 'match')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='harmed', parts=('first', 'second', 'reverse', 'match')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def harmed(mother, child, number):
    """A mother without Rh who already met it attacks a later child that has it."""
    return mother == "-" and child == "+" and number > 1


def paper():
    """The case in which the unborn child's red cells are destroyed."""
    assert all(harmed(*pair) == hurt for *pair, hurt in FACTS.values())
    options = {"ก": ("+", "-", 2), "ข": ("+", "-", 1), "ค": ("-", "+", 2), "ง": ("-", "+", 1)}
    return [mark for mark, pair in options.items() if harmed(*pair)]


PARAMS = {"case": 'harmed', "parts": ('first', 'second', 'reverse', 'match')}
VARIANTS = [{"case": c, "parts": ('reverse', 'first', 'match', 'second')} for c in PICTURE if c != 'harmed']
ANSWER = solve(**PARAMS)
