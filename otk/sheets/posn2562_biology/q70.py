"""Q70: the egg waits in metaphase of the second division, two doubled chromosomes on one spindle (ก)."""

PICTURE = {
    'second': 'second',
    'first': 'first',
    'done': 'done',
    'joined': 'joined',
}
# cell: (chromosomes, each doubled, polar bodies)
FACTS = {
    'second': (2, True, 1),
    'first': (4, True, 0),
    'done': (2, False, 2),
    'joined': (4, False, 2),
}
WANTED = {
    'second': lambda f: f == (2, True, 1),
    'first': lambda f: f[0] == 4 and f[1],
    'done': lambda f: f[0] == 2 and not f[1],
    'joined': lambda f: f[0] == 4 and not f[1],
}


def solve(case='second', parts=('second', 'first', 'done', 'joined')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='second', parts=('second', 'first', 'done', 'joined')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Describe the paper's four drawings and match the waiting egg."""
    waiting = {"chromosomes": FACTS["second"][0], "doubled": FACTS["second"][1], "spindle": True}
    drawings = {"ก": (2, True, True), "ข": (2, True, False), "ค": (4, True, True), "ง": (2, False, False)}
    return [mark for mark, drawing in drawings.items() if drawing == tuple(waiting.values())]


PARAMS = {"case": 'second', "parts": ('second', 'first', 'done', 'joined')}
VARIANTS = [{"case": c, "parts": ('done', 'second', 'joined', 'first')} for c in PICTURE if c != 'second']
ANSWER = solve(**PARAMS)
