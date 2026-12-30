"""Q77: a civet eats figs and carries their seeds away, so both gain (ข)."""

PICTURE = {
    'both': 'bee',
    'one': 'orchid',
    'steal': 'dodder',
    'rival': 'crowd',
}
# pair: effect on the (first, second) living thing
FACTS = {
    'bee': ('+', '+'),
    'orchid': ('+', '0'),
    'dodder': ('+', '-'),
    'crowd': ('-', '-'),
}
WANTED = {
    'both': lambda f: f == ("+", "+"),
    'one': lambda f: f == ("+", "0"),
    'steal': lambda f: f == ("+", "-"),
    'rival': lambda f: f == ("-", "-"),
}


def solve(case='both', parts=('bee', 'orchid', 'dodder', 'crowd')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('bee', 'orchid', 'dodder', 'crowd')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The forest scene in which both sides gain."""
    scenes = {"ก": ("+", "-"), "ข": ("+", "+"), "ค": ("-", "-"), "ง": ("+", "-")}   # monkey and vine, civet and fig, two deer, tiger and deer
    return [mark for mark, pair in scenes.items() if pair == FACTS["bee"]]


PARAMS = {"case": 'both', "parts": ('bee', 'orchid', 'dodder', 'crowd')}
VARIANTS = [{"case": c, "parts": ('dodder', 'bee', 'crowd', 'orchid')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
