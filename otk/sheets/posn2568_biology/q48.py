"""Q48: distilled water is the control and does not stimulate ABA, so ง is wrong."""

PICTURE = {
    'stop': 'aba',
    'go': 'ga',
    'mixed': 'both',
    'control': 'water',
}
# dish: per cent sprouted
FACTS = {
    'water': 85,
    'aba': 20,
    'ga': 95,
    'both': 60,
}
WANTED = {
    'stop': lambda f: f == 20,
    'go': lambda f: f == 95,
    'mixed': lambda f: 20 < f < 85,
    'control': lambda f: 60 < f < 95,
}


def solve(case='stop', parts=('water', 'aba', 'ga', 'both')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='stop', parts=('water', 'aba', 'ga', 'both')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'stop', "parts": ('water', 'aba', 'ga', 'both')}
VARIANTS = [{"case": c, "parts": ('ga', 'water', 'both', 'aba')} for c in PICTURE if c != 'stop']
ANSWER = solve(**PARAMS)
