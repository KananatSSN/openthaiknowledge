"""Q19: inflammation is a nonspecific defence (ข)."""

PICTURE = {
    'general': 'general',
    'specific': 'specific',
    'forgetful': 'forgetful',
    'absent': 'absent',
}
# answer: (size at the first meeting, size at the second, days before it rises)
FACTS = {
    'general': (3, 3, 0),
    'specific': (3, 9, 6),
    'forgetful': (3, 3, 6),
    'absent': (0, 0, None),
}
WANTED = {
    'general': lambda f: f[2] == 0,
    'specific': lambda f: f[1] > f[0],
    'forgetful': lambda f: f[0] == f[1] and f[2],
    'absent': lambda f: f[0] == 0,
}


def solve(case='general', parts=('general', 'specific', 'forgetful', 'absent')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='general', parts=('general', 'specific', 'forgetful', 'absent')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A nonspecific defence neither picks its germ nor gains from meeting it before."""
    improves = {"ก": True, "ข": FACTS["general"][1] > FACTS["general"][0], "ค": FACTS["specific"][1] > FACTS["specific"][0], "ง": True}
    return [mark for mark, better in improves.items() if not better]


PARAMS = {"case": 'general', "parts": ('general', 'specific', 'forgetful', 'absent')}
VARIANTS = [{"case": c, "parts": ('forgetful', 'general', 'absent', 'specific')} for c in PICTURE if c != 'general']
ANSWER = solve(**PARAMS)
