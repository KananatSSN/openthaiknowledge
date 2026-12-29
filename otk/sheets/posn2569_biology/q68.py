"""Q68: A moves (500 - 150) x 12 = 4,200 mL of fresh air into the alveoli each minute and B (250 - 150) x 24 = 2,400 (ข)."""

PICTURE = {
    '4200': 'normal',
    '2400': 'shallow',
    'most': 'deep',
    'none': 'panting',
}
# breathing: (tidal volume in mL, breaths a minute); the dead space is 150 mL
FACTS = {
    'normal': (500, 12),
    'shallow': (250, 24),
    'deep': (1000, 6),
    'panting': (150, 40),
}
WANTED = {
    '4200': lambda f: (f[0] - 150) * f[1] == 4200,
    '2400': lambda f: (f[0] - 150) * f[1] == 2400,
    'most': lambda f: (f[0] - 150) * f[1] == max((g[0] - 150) * g[1] for g in FACTS.values()),
    'none': lambda f: (f[0] - 150) * f[1] == 0,
}


def solve(case='4200', parts=('normal', 'shallow', 'deep', 'panting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='4200', parts=('normal', 'shallow', 'deep', 'panting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Fresh air for persons A and B, compared."""
    a, b = ((tidal - 150) * rate for tidal, rate in ((500, 12), (250, 24)))
    return ["ก" if a == b else "ข" if a > b else "ค"]


PARAMS = {"case": '4200', "parts": ('normal', 'shallow', 'deep', 'panting')}
VARIANTS = [{"case": c, "parts": ('deep', 'normal', 'panting', 'shallow')} for c in PICTURE if c != '4200']
ANSWER = solve(**PARAMS)
