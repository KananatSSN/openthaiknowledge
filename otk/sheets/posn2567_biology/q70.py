"""Q70: gastrulation depends most on cells moving (ค)."""

PICTURE = {
    'move': 'gastrula',
    'tube': 'neurula',
    'first': 'cleavage',
    'hollow': 'blastula',
}
# step: its place in the order
FACTS = {
    'cleavage': 1,
    'blastula': 2,
    'gastrula': 3,
    'neurula': 4,
}
WANTED = {
    'move': lambda f: f == 3,
    'tube': lambda f: f == 4,
    'first': lambda f: f == 1,
    'hollow': lambda f: f == 2,
}


def solve(case='move', parts=('cleavage', 'blastula', 'gastrula', 'neurula')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='move', parts=('cleavage', 'blastula', 'gastrula', 'neurula')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'move', "parts": ('cleavage', 'blastula', 'gastrula', 'neurula')}
VARIANTS = [{"case": c, "parts": ('gastrula', 'cleavage', 'neurula', 'blastula')} for c in PICTURE if c != 'move']
ANSWER = solve(**PARAMS)
