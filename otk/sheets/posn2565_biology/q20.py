"""Q20: blood loss raises sympathetic drive to heart and vessels: faster beat, narrower vessels (ค)."""

PICTURE = {
    'loss': 'bleeding',
    'run': 'running',
    'dive': 'diving',
    'calm': 'resting',
}
# state: (heart beats fast, vessel is narrow)
FACTS = {
    'bleeding': (True, True),
    'running': (True, False),
    'diving': (False, True),
    'resting': (False, False),
}
WANTED = {
    'loss': lambda f: f == (True, True),
    'run': lambda f: f == (True, False),
    'dive': lambda f: f == (False, True),
    'calm': lambda f: f == (False, False),
}


def solve(case='loss', parts=('bleeding', 'running', 'diving', 'resting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='loss', parts=('bleeding', 'running', 'diving', 'resting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that raises pressure at both the heart and the vessels."""
    # (nerve, change, reaches the heart); sympathetic nerves raise rate and narrow vessels
    options = {"ก": ("sympathetic", -1, False), "ข": ("parasympathetic", -1, False), "ค": ("sympathetic", 1, True), "ง": ("parasympathetic", 1, True)}
    return [mark for mark, (nerve, change, heart) in options.items() if nerve == "sympathetic" and change > 0 and heart]


PARAMS = {"case": 'loss', "parts": ('bleeding', 'running', 'diving', 'resting')}
VARIANTS = [{"case": c, "parts": ('diving', 'bleeding', 'resting', 'running')} for c in PICTURE if c != 'loss']
ANSWER = solve(**PARAMS)
