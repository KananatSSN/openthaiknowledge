"""Q85: none of the opaque-tile trials gives nine to three to three to one (ง)."""

from itertools import product

PICTURE = {
    'free': 'free',
    'equal': 'equal',
    'half': 'half',
    'tied': 'tied',
}
# cross: seeds of 1600 (yellow round, yellow wrinkled, green round, green wrinkled)
FACTS = {
    'free': (900, 300, 300, 100),
    'equal': (400, 400, 400, 400),
    'tied': (1200, 0, 0, 400),
    'half': (600, 200, 600, 200),
}
WANTED = {
    'free': lambda f: f == expected("YyRr", "YyRr"),
    'equal': lambda f: f == expected("YyRr", "yyrr"),
    'half': lambda f: f == expected("YyRr", "yyRr"),
    'tied': lambda f: f[1] == f[2] == 0,
}


def solve(case='free', parts=('free', 'equal', 'tied', 'half')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free', parts=('free', 'equal', 'tied', 'half')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def expected(one, other, total=1600):
    """Seeds of each look when both gene pairs part freely."""
    sperm, eggs = ([a + b for a, b in product(p[:2], p[2:])] for p in (one, other))
    looks = [("Y" in s + e, "R" in s + e) for s, e in product(sperm, eggs)]
    return tuple(looks.count(kind) * total // len(looks) for kind in ((True, True), (True, False), (False, True), (False, False)))


def trials():
    """Counts out of 1600 for the three trials; opaque tiles show only the upper one."""
    # A and B draw one tile a bag, so each shape and colour comes up alone; C stacks two alike in shape.
    top = [first for first, _ in product("rw", repeat=2)]
    square = {k: top.count(k) / len(top) for k in "rw"}
    return {"ก": (400,) * 4, "ข": (400,) * 4, "ค": tuple(int(1600 * a * b) for a, b in product(square.values(), square.values()))}


def paper():
    """Any trial that matches the nine to three to three to one?"""
    return [mark for mark, counts in trials().items() if counts == FACTS["free"]] or ["ง"]


PARAMS = {"case": 'free', "parts": ('free', 'equal', 'tied', 'half')}
VARIANTS = [{"case": c, "parts": ('tied', 'free', 'half', 'equal')} for c in PICTURE if c != 'free']
ANSWER = solve(**PARAMS)
