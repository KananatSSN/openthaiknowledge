"""Q72: eating what a lion leaves is not a contest, unlike the other three (ข)."""

PICTURE = {
    'free': 'leftovers',
    'mates': 'peafowl',
    'food': 'snakes',
    'nest': 'hornbills',
}
# meeting: (same species, what is at stake)
FACTS = {
    'peafowl': (True, 'a mate'),
    'leftovers': (False, 'one gains, one unharmed'),
    'snakes': (False, 'the same food'),
    'hornbills': (True, 'a nest hole'),
}
WANTED = {
    'free': lambda f: "gains" in f[1],
    'mates': lambda f: "mate" in f[1],
    'food': lambda f: not f[0] and "food" in f[1],
    'nest': lambda f: "nest" in f[1],
}


def solve(case='free', parts=('peafowl', 'leftovers', 'snakes', 'hornbills')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free', parts=('peafowl', 'leftovers', 'snakes', 'hornbills')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'free', "parts": ('peafowl', 'leftovers', 'snakes', 'hornbills')}
VARIANTS = [{"case": c, "parts": ('snakes', 'peafowl', 'hornbills', 'leftovers')} for c in PICTURE if c != 'free']
ANSWER = solve(**PARAMS)
