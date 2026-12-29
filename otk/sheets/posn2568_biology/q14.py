"""Q14: 40x to 100x magnifies 2.5 times more, with a darker field and better resolution (ก)."""

PICTURE = {
    'times2_5': 'forty',
    'times4': 'ten',
    'wide': 'four',
    'oil': 'hundred',
}
# objective: (power, numerical aperture, immersion oil)
FACTS = {
    'four': (4, 0.1, False),
    'ten': (10, 0.25, False),
    'forty': (40, 0.65, False),
    'hundred': (100, 1.25, True),
}
WANTED = {
    'times2_5': lambda f: 100 / f[0] == 2.5,
    'times4': lambda f: 40 / f[0] == 4,
    'wide': lambda f: 10 * f[0] == 40,
    'oil': lambda f: f[2],
}


def solve(case='times2_5', parts=('four', 'ten', 'forty', 'hundred')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='times2_5', parts=('four', 'ten', 'forty', 'hundred')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'times2_5', "parts": ('four', 'ten', 'forty', 'hundred')}
VARIANTS = [{"case": c, "parts": ('forty', 'four', 'hundred', 'ten')} for c in PICTURE if c != 'times2_5']
ANSWER = solve(**PARAMS)
