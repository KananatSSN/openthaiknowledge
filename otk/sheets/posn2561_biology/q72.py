"""Q72: rivals for nest space end up evenly spread (ข)."""

PICTURE = {
    'rivals': 'even',
    'food': 'bunch',
    'chance': 'chance',
    'bank': 'bank',
}
# map: (pattern, cause)
FACTS = {
    'even': ('uniform', 'each pair guards its own ground'),
    'bunch': ('clumped', 'food lies in patches'),
    'chance': ('random', 'seeds fall anywhere'),
    'bank': ('clumped', 'all need the stream bank'),
}
WANTED = {
    'rivals': lambda f: "guards" in f[1],
    'food': lambda f: "patches" in f[1],
    'chance': lambda f: f[0] == "random",
    'bank': lambda f: "stream" in f[1],
}


def solve(case='rivals', parts=('even', 'bunch', 'chance', 'bank')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rivals', parts=('even', 'bunch', 'chance', 'bank')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The spread made by fighting over nest space."""
    pattern = next(shape for shape, why in FACTS.values() if "guards" in why)
    options = {"ก": "clumped", "ข": "uniform", "ค": "clumped", "ง": "random"}
    return [mark for mark, name in options.items() if name == pattern]


PARAMS = {"case": 'rivals', "parts": ('even', 'bunch', 'chance', 'bank')}
VARIANTS = [{"case": c, "parts": ('chance', 'even', 'bank', 'bunch')} for c in PICTURE if c != 'rivals']
ANSWER = solve(**PARAMS)
