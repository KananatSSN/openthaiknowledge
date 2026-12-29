"""Q77: calcitonin lowers blood calcium, so it does not raise its uptake in the kidney (ข is wrong)."""

PICTURE = {
    'down': 'thyroid',
    'up': 'parathyroid',
    'night': 'pineal',
    'stress': 'adrenal',
}
# gland: (hormone, effect)
FACTS = {
    'thyroid': ('calcitonin', 'calcium down'),
    'parathyroid': ('PTH', 'calcium up'),
    'pineal': ('melatonin', 'night signal'),
    'adrenal': ('epinephrine', 'glycogen broken down'),
}
WANTED = {
    'down': lambda f: f[1] == "calcium down",
    'up': lambda f: f[1] == "calcium up",
    'night': lambda f: f[1] == "night signal",
    'stress': lambda f: f[0] == "epinephrine",
}


def solve(case='down', parts=('thyroid', 'parathyroid', 'pineal', 'adrenal')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='down', parts=('thyroid', 'parathyroid', 'pineal', 'adrenal')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'down', "parts": ('thyroid', 'parathyroid', 'pineal', 'adrenal')}
VARIANTS = [{"case": c, "parts": ('pineal', 'thyroid', 'adrenal', 'parathyroid')} for c in PICTURE if c != 'down']
ANSWER = solve(**PARAMS)
