"""Q43: the hormone works on the collecting duct and brings water back; it leaves the back lobe (ก)."""

PICTURE = {
    'thirsty': 'thirsty',
    'full': 'full',
    'deaf': 'deaf',
    'washed': 'washed',
}
# cell: (hormone outside, water channels in its skin, salty tissue around it)
FACTS = {
    'thirsty': (True, True, True),
    'full': (False, False, True),
    'deaf': (True, False, True),
    'washed': (True, True, False),
}
WANTED = {
    'thirsty': lambda f: all(f),
    'full': lambda f: not f[0],
    'deaf': lambda f: f[0] and not f[1],
    'washed': lambda f: not f[2],
}


def solve(case='thirsty', parts=('thirsty', 'full', 'deaf', 'washed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='thirsty', parts=('thirsty', 'full', 'deaf', 'washed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the three claims about the hormone."""
    true = {1: FACTS["thirsty"][1] and not FACTS["full"][1], 2: all(FACTS["thirsty"]), 3: False}    # it leaves the back lobe
    rows = {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'thirsty', "parts": ('thirsty', 'full', 'deaf', 'washed')}
VARIANTS = [{"case": c, "parts": ('deaf', 'thirsty', 'washed', 'full')} for c in PICTURE if c != 'thirsty']
ANSWER = solve(**PARAMS)
