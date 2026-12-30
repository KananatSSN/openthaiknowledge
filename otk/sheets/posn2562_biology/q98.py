"""Q98: stretching the arm out shortens triceps and extensors, and rests biceps and flexors (ค)."""

PICTURE = {
    'reach': 'reach',
    'curl': 'curl',
    'stop': 'stop',
    'punch': 'punch',
}
# pose: (upper-arm muscle that shortens, forearm muscles that shorten)
FACTS = {
    'reach': ('triceps', 'extensors'),
    'curl': ('biceps', 'flexors'),
    'stop': ('biceps', 'extensors'),
    'punch': ('triceps', 'flexors'),
}
WANTED = {
    'reach': lambda f: f == ("triceps", "extensors"),
    'curl': lambda f: f == ("biceps", "flexors"),
    'stop': lambda f: f == ("biceps", "extensors"),
    'punch': lambda f: f == ("triceps", "flexors"),
}


def solve(case='reach', parts=('reach', 'curl', 'stop', 'punch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='reach', parts=('reach', 'curl', 'stop', 'punch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """States of the four muscles with elbow and fingers straight."""
    busy = set(FACTS["reach"])
    state = tuple(name in busy for name in ("biceps", "triceps", "flexors", "extensors"))
    rows = {"ก": (True, False, True, False), "ข": (True, False, False, True), "ค": (False, True, False, True), "ง": (False, True, True, False)}
    return [mark for mark, row in rows.items() if row == state]


PARAMS = {"case": 'reach', "parts": ('reach', 'curl', 'stop', 'punch')}
VARIANTS = [{"case": c, "parts": ('stop', 'reach', 'punch', 'curl')} for c in PICTURE if c != 'reach']
ANSWER = solve(**PARAMS)
