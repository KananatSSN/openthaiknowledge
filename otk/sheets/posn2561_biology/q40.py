"""Q40: buds for every taste are spread over the tongue (ง)."""

PICTURE = {
    'true': 'whole',
    'old': 'zones',
    'front': 'front_lost',
    'back': 'back_lost',
}
# tongue: (does the front taste?, does the back taste?, are tastes in separate zones?)
FACTS = {
    'whole': (True, True, False),
    'zones': (True, True, True),
    'front_lost': (False, True, False),
    'back_lost': (True, False, False),
}
WANTED = {
    'true': lambda f: f[0] and f[1] and not f[2],
    'old': lambda f: f[2],
    'front': lambda f: not f[0],
    'back': lambda f: not f[1],
}


def solve(case='true', parts=('whole', 'zones', 'front_lost', 'back_lost')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='true', parts=('whole', 'zones', 'front_lost', 'back_lost')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about where tastes are sensed."""
    zoned = FACTS["whole"][2]
    claims = {"ก": zoned, "ข": zoned, "ค": zoned, "ง": not zoned}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'true', "parts": ('whole', 'zones', 'front_lost', 'back_lost')}
VARIANTS = [{"case": c, "parts": ('front_lost', 'whole', 'back_lost', 'zones')} for c in PICTURE if c != 'true']
ANSWER = solve(**PARAMS)
