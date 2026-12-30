"""Q100: steroids cut the making of stomach mucus (ค)."""

PICTURE = {
    'steroid': 'steroid',
    'healthy': 'healthy',
    'gastrin': 'gastrin',
    'blocker': 'blocker',
}
# person: (mucus, acid, cause)
FACTS = {
    'healthy': ('thick', 'usual', 'no drug'),
    'steroid': ('thin', 'usual', 'steroid drug'),
    'gastrin': ('thick', 'more', 'too much gastrin'),
    'blocker': ('thick', 'less', 'acid-blocking drug'),
}
WANTED = {
    'steroid': lambda f: f[0] == "thin",
    'healthy': lambda f: f[:2] == ("thick", "usual"),
    'gastrin': lambda f: f[1] == "more",
    'blocker': lambda f: f[1] == "less",
}


def solve(case='steroid', parts=('healthy', 'steroid', 'gastrin', 'blocker')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='steroid', parts=('healthy', 'steroid', 'gastrin', 'blocker')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What a steroid drug does to the stomach."""
    usual, steroid = FACTS["healthy"], FACTS["steroid"]
    claims = {"ก": steroid[1] == "more", "ข": False, "ค": (usual[0], steroid[0]) == ("thick", "thin"), "ง": False}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'steroid', "parts": ('healthy', 'steroid', 'gastrin', 'blocker')}
VARIANTS = [{"case": c, "parts": ('gastrin', 'healthy', 'blocker', 'steroid')} for c in PICTURE if c != 'steroid']
ANSWER = solve(**PARAMS)
