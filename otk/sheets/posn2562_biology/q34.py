"""Q34: gray matter holds cell bodies (ก); spinal nerves are mixed (ค) is true as well."""

PICTURE = {
    'back': 'back',
    'front': 'front',
    'mixed': 'mixed',
    'whole': 'whole',
}
# cut: (feeling from that patch of skin, moving of that muscle)
FACTS = {
    'back': (False, True),
    'front': (True, False),
    'mixed': (False, False),
    'whole': (True, True),
}
WANTED = {
    'back': lambda f: f == (False, True),
    'front': lambda f: f == (True, False),
    'mixed': lambda f: not any(f),
    'whole': lambda f: all(f),
}


def solve(case='back', parts=('back', 'front', 'mixed', 'whole')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='back', parts=('back', 'front', 'mixed', 'whole')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about the spinal cord."""
    both_in_one = not any(FACTS["mixed"])                   # one cut through the nerve loses both
    claims = {"ก": True, "ข": False, "ค": both_in_one, "ง": False}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'back', "parts": ('back', 'front', 'mixed', 'whole')}
VARIANTS = [{"case": c, "parts": ('mixed', 'back', 'whole', 'front')} for c in PICTURE if c != 'back']
ANSWER = solve(**PARAMS)
