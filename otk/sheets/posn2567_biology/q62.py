"""Q62: guard cells of a transpiring plant are turgid (ก)."""

PICTURE = {
    'turgid': 'open',
    'pump': 'opening',
    'drought': 'dry',
    'dark': 'night',
}
# state: (pore open, where potassium goes, abscisic acid there)
FACTS = {
    'open': (True, 'stays in', False),
    'opening': (True, 'in', False),
    'dry': (False, 'out', True),
    'night': (False, 'stays out', False),
}
WANTED = {
    'turgid': lambda f: f[0] and f[1] == "stays in",
    'pump': lambda f: f[1] == "in",
    'drought': lambda f: f[2],
    'dark': lambda f: not f[0] and not f[2],
}


def solve(case='turgid', parts=('open', 'opening', 'dry', 'night')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='turgid', parts=('open', 'opening', 'dry', 'night')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'turgid', "parts": ('open', 'opening', 'dry', 'night')}
VARIANTS = [{"case": c, "parts": ('dry', 'open', 'night', 'opening')} for c in PICTURE if c != 'turgid']
ANSWER = solve(**PARAMS)
