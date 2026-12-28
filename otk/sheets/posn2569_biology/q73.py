"""Q73: D has two full circuits and a divided ventricle, as in birds and mammals (ง). A is a fish (gills), B an amphibian
(lungs and skin) and C a reptile, not a bird."""

PICTURE = {
    'divided': 'bird',
    'one loop': 'fish',
    'one ventricle': 'frog',
    'part wall': 'lizard',
}
# animal: (atria, ventricles, wall between ventricles complete?)
FACTS = {
    'fish': (1, 1, False),
    'frog': (2, 1, False),
    'lizard': (2, 2, False),
    'bird': (2, 2, True),
}
WANTED = {
    'divided': lambda f: f[2],
    'one loop': lambda f: f[0] == 1,
    'one ventricle': lambda f: f[:2] == (2, 1),
    'part wall': lambda f: f[1] == 2 and not f[2],
}


def solve(case='divided', parts=('fish', 'frog', 'lizard', 'bird')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='divided', parts=('fish', 'frog', 'lizard', 'bird')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'divided', "parts": ('fish', 'frog', 'lizard', 'bird')}
VARIANTS = [{"case": c, "parts": ('lizard', 'fish', 'bird', 'frog')} for c in PICTURE if c != 'divided']
ANSWER = solve(**PARAMS)
