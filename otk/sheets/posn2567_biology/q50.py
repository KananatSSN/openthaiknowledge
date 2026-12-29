"""Q50: cut the plasmid, join, move into cells, then select: 4, 1, 3, 2 (ง)."""

PICTURE = {
    'first': 'cut',
    'second': 'join',
    'third': 'enter',
    'last': 'select',
}
# step: its place in the order
FACTS = {
    'cut': 1,
    'join': 2,
    'enter': 3,
    'select': 4,
}
WANTED = {
    'first': lambda f: f == 1,
    'second': lambda f: f == 2,
    'third': lambda f: f == 3,
    'last': lambda f: f == 4,
}


def solve(case='first', parts=('cut', 'join', 'enter', 'select')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='first', parts=('cut', 'join', 'enter', 'select')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that lists the paper's steps in working order."""
    told = {1: "join", 2: "select", 3: "enter", 4: "cut"}
    options = {"ก": (1, 2, 3, 4), "ข": (2, 3, 4, 1), "ค": (3, 2, 4, 1), "ง": (4, 1, 3, 2)}
    return [mark for mark, order in options.items() if [FACTS[told[n]] for n in order] == [1, 2, 3, 4]]


PARAMS = {"case": 'first', "parts": ('cut', 'join', 'enter', 'select')}
VARIANTS = [{"case": c, "parts": ('enter', 'cut', 'select', 'join')} for c in PICTURE if c != 'first']
ANSWER = solve(**PARAMS)
