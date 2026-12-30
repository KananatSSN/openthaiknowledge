"""Q79: the open sea makes the most in a year because it is so wide (ก)."""

PICTURE = {
    'ocean': 'ocean',
    'reef': 'reef',
    'forest': 'forest',
    'savanna': 'savanna',
}
# ecosystem: (million square kilometres, grams on each square metre in a year)
FACTS = {
    'ocean': (332.0, 125),
    'forest': (17.0, 2200),
    'reef': (0.6, 2500),
    'savanna': (15.0, 900),
}
WANTED = {
    'ocean': lambda f: f[0] * f[1] == max(a * b for a, b in FACTS.values()),
    'reef': lambda f: f[0] * f[1] == min(a * b for a, b in FACTS.values()),
    'forest': lambda f: f[0] * f[1] == sorted(a * b for a, b in FACTS.values())[2],
    'savanna': lambda f: f[0] * f[1] == 13500,
}


def solve(case='ocean', parts=('ocean', 'forest', 'reef', 'savanna')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ocean', parts=('ocean', 'forest', 'reef', 'savanna')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Area times rate, in millions of tonnes a year."""
    total = {name: area * rate for name, (area, rate) in FACTS.items()}
    best = max(total, key=total.get)
    options = {"ก": "ocean", "ข": "reef", "ค": "forest", "ง": "savanna"}
    return [mark for mark, name in options.items() if name == best]


PARAMS = {"case": 'ocean', "parts": ('ocean', 'forest', 'reef', 'savanna')}
VARIANTS = [{"case": c, "parts": ('reef', 'ocean', 'savanna', 'forest')} for c in PICTURE if c != 'ocean']
ANSWER = solve(**PARAMS)
