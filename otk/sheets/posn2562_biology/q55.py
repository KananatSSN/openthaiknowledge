"""Q55: with photosystem II stopped, electrons can still circle photosystem I (ข)."""

PICTURE = {
    'ring': 'ring',
    'whole': 'whole',
    'cut': 'cut',
    'leaky': 'leaky',
}
# membrane: (gives oxygen, gives ATP, gives NADPH)
FACTS = {
    'whole': (True, True, True),
    'ring': (False, True, False),
    'cut': (False, False, False),
    'leaky': (True, False, True),
}
WANTED = {
    'ring': lambda f: f == (False, True, False),
    'whole': lambda f: all(f),
    'cut': lambda f: not any(f),
    'leaky': lambda f: f[0] and not f[1],
}


def solve(case='ring', parts=('whole', 'ring', 'cut', 'leaky')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ring', parts=('whole', 'ring', 'cut', 'leaky')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What goes on when photosystem II passes no electrons."""
    needs_two = {"photolysis": True, "ring": False, "straight": True}
    runs = {name for name, need in needs_two.items() if not need}
    rows = {"ก": {"photolysis"}, "ข": {"ring"}, "ค": {"straight"}, "ง": set(needs_two)}
    return [mark for mark, row in rows.items() if row == runs]


PARAMS = {"case": 'ring', "parts": ('whole', 'ring', 'cut', 'leaky')}
VARIANTS = [{"case": c, "parts": ('cut', 'whole', 'leaky', 'ring')} for c in PICTURE if c != 'ring']
ANSWER = solve(**PARAMS)
