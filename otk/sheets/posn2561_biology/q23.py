"""Q23: bending the arm shortens the biceps while the triceps relaxes (ก)."""

PICTURE = {
    'bend': 'bend',
    'straight': 'straight',
    'false_bend': 'false_bend',
    'false_straight': 'false_straight',
}
# model: (biceps short?, triceps short?, elbow bent?)
FACTS = {
    'bend': (True, False, True),
    'straight': (False, True, False),
    'false_bend': (False, True, True),
    'false_straight': (True, False, False),
}
WANTED = {
    'bend': lambda f: f[0] and not f[1] and f[2],
    'straight': lambda f: f[1] and not f[0] and not f[2],
    'false_bend': lambda f: f[2] and not f[0],
    'false_straight': lambda f: f[0] and not f[2],
}


def solve(case='bend', parts=('bend', 'straight', 'false_bend', 'false_straight')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bend', parts=('bend', 'straight', 'false_bend', 'false_straight')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Rows (biceps short, triceps short, arm bent) that a real arm can show."""
    rows = {"ก": (True, False, True), "ข": (False, False, True), "ค": (True, False, False), "ง": (False, False, False)}
    real = {FACTS["bend"], FACTS["straight"]}
    return [mark for mark, row in rows.items() if row in real]


PARAMS = {"case": 'bend', "parts": ('bend', 'straight', 'false_bend', 'false_straight')}
VARIANTS = [{"case": c, "parts": ('false_bend', 'bend', 'false_straight', 'straight')} for c in PICTURE if c != 'bend']
ANSWER = solve(**PARAMS)
