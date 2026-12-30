"""Q94: skeletal muscle is driven by the somatic nervous system (ก)."""

PICTURE = {
    'will': 'arm',
    'heart': 'heart',
    'smooth': 'gut',
    'gland': 'gland',
}
# organ: (nervous system, striped, moved at will); None for a part that is not muscle
FACTS = {
    'arm': ('somatic', True, True),
    'heart': ('autonomic', True, False),
    'gut': ('autonomic', False, False),
    'gland': ('autonomic', None, False),
}
WANTED = {
    'will': lambda f: f[0] == "somatic",
    'heart': lambda f: f[1] and not f[2],
    'smooth': lambda f: f[1] is False,
    'gland': lambda f: f[1] is None,
}


def solve(case='will', parts=('arm', 'heart', 'gut', 'gland')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='will', parts=('arm', 'heart', 'gut', 'gland')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The system that drives muscle on bones."""
    options = {"ก": "somatic", "ข": "autonomic", "ค": "sympathetic", "ง": "parasympathetic"}
    return [mark for mark, name in options.items() if name == FACTS["arm"][0]]


PARAMS = {"case": 'will', "parts": ('arm', 'heart', 'gut', 'gland')}
VARIANTS = [{"case": c, "parts": ('gut', 'arm', 'gland', 'heart')} for c in PICTURE if c != 'will']
ANSWER = solve(**PARAMS)
