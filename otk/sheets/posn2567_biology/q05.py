"""Q5: glycolysis with alcohol fermentation makes 4 ATP and spends 2: 2 net (ก)."""

PICTURE = {
    'wine': 'yeast',
    'sprint': 'muscle',
    'nothing': 'arsenate',
    'air': 'oxygen',
}
# route from one glucose: (ATP spent, ATP made, what is left)
FACTS = {
    'yeast': (2, 4, 'ethanol'),
    'muscle': (2, 4, 'lactate'),
    'arsenate': (2, 2, 'pyruvate'),
    'oxygen': (2, 32, 'carbon dioxide'),
}
WANTED = {
    'wine': lambda f: f[1] - f[0] == 2 and f[2] == "ethanol",
    'sprint': lambda f: f[1] - f[0] == 2 and f[2] == "lactate",
    'nothing': lambda f: f[1] == f[0],
    'air': lambda f: f[1] - f[0] == 30,
}


def solve(case='wine', parts=('yeast', 'muscle', 'arsenate', 'oxygen')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wine', parts=('yeast', 'muscle', 'arsenate', 'oxygen')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Net ATP of glycolysis with alcohol fermentation."""
    spent, made, _ = FACTS["yeast"]
    return [mark for mark, net in {"ก": 2, "ข": 4, "ค": 30, "ง": 32}.items() if net == made - spent]


PARAMS = {"case": 'wine', "parts": ('yeast', 'muscle', 'arsenate', 'oxygen')}
VARIANTS = [{"case": c, "parts": ('arsenate', 'yeast', 'oxygen', 'muscle')} for c in PICTURE if c != 'wine']
ANSWER = solve(**PARAMS)
