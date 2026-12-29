"""Q43: not every haired animal bears live young; the platypus lays eggs, so ค is the false claim."""

PICTURE = {
    'hair': 'platypus',
    'feather': 'bird',
    'sand': 'turtle',
    'water': 'frog',
}
# animal: (body cover, where its eggs lie)
FACTS = {
    'platypus': ('hair', 'burrow'),
    'bird': ('feathers', 'nest'),
    'turtle': ('scales', 'sand'),
    'frog': ('moist skin', 'water'),
}
WANTED = {
    'hair': lambda f: f[0] == "hair",
    'feather': lambda f: f[0] == "feathers",
    'sand': lambda f: f[1] == "sand",
    'water': lambda f: f[1] == "water",
}


def solve(case='hair', parts=('platypus', 'bird', 'turtle', 'frog')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hair', parts=('platypus', 'bird', 'turtle', 'frog')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hair', "parts": ('platypus', 'bird', 'turtle', 'frog')}
VARIANTS = [{"case": c, "parts": ('turtle', 'platypus', 'frog', 'bird')} for c in PICTURE if c != 'hair']
ANSWER = solve(**PARAMS)
