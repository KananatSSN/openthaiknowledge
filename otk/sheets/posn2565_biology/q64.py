"""Q64: the second polar body forms when a sperm enters (ง)."""

PICTURE = {
    'second': 'zygote',
    'ovulated': 'released',
    'entering': 'entered',
    'waiting': 'first',
}
# egg: (polar bodies, sperm inside)
FACTS = {
    'first': (0, False),
    'released': (1, False),
    'entered': (1, True),
    'zygote': (2, True),
}
WANTED = {
    'second': lambda f: f[0] == 2,
    'ovulated': lambda f: f == (1, False),
    'entering': lambda f: f == (1, True),
    'waiting': lambda f: f[0] == 0,
}


def solve(case='second', parts=('first', 'released', 'entered', 'zygote')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='second', parts=('first', 'released', 'entered', 'zygote')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'second', "parts": ('first', 'released', 'entered', 'zygote')}
VARIANTS = [{"case": c, "parts": ('entered', 'first', 'zygote', 'released')} for c in PICTURE if c != 'second']
ANSWER = solve(**PARAMS)
