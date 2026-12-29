"""Q75: the leg straightens when the extensor contracts and the flexor relaxes (ก)."""

PICTURE = {
    'kick': 'straight',
    'fold': 'bent',
    'load': 'locked',
    'loose': 'slack',
}
# leg: (extensor contracted, flexor contracted)
FACTS = {
    'straight': (True, False),
    'bent': (False, True),
    'locked': (True, True),
    'slack': (False, False),
}
WANTED = {
    'kick': lambda f: f == (True, False),
    'fold': lambda f: f == (False, True),
    'load': lambda f: f == (True, True),
    'loose': lambda f: f == (False, False),
}


def solve(case='kick', parts=('straight', 'bent', 'locked', 'slack')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='kick', parts=('straight', 'bent', 'locked', 'slack')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'kick', "parts": ('straight', 'bent', 'locked', 'slack')}
VARIANTS = [{"case": c, "parts": ('locked', 'straight', 'slack', 'bent')} for c in PICTURE if c != 'kick']
ANSWER = solve(**PARAMS)
