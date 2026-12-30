"""Q3: glycolysis gives NADH only; the Krebs cycle gives both NADH and FADH2 (ง)."""

PICTURE = {
    'krebs': 'krebs',
    'glycolysis': 'glycolysis',
    'link': 'link',
    'ferment': 'ferment',
}
# stage, for one glucose: (NADH, FADH2, ATP made on the spot)
FACTS = {
    'glycolysis': (2, 0, 2),
    'link': (2, 0, 0),
    'krebs': (6, 2, 2),
    'ferment': (0, 0, 2),
}
WANTED = {
    'krebs': lambda f: f[1] > 0,
    'glycolysis': lambda f: f == (2, 0, 2),
    'link': lambda f: f[0] and not f[2],
    'ferment': lambda f: f[0] == 0,
}


def solve(case='krebs', parts=('glycolysis', 'link', 'krebs', 'ferment')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='krebs', parts=('glycolysis', 'link', 'krebs', 'ferment')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Letters A (NADH) and B (FADH2) from each stage."""
    letters = lambda stage: {name for name, n in zip("AB", FACTS[stage]) if n}
    rows = {"ก": ({"A"}, {"A"}), "ข": ({"B"}, {"A"}), "ค": ({"B"}, {"A", "B"}), "ง": ({"A"}, {"A", "B"})}
    return [mark for mark, row in rows.items() if row == (letters("glycolysis"), letters("krebs"))]


PARAMS = {"case": 'krebs', "parts": ('glycolysis', 'link', 'krebs', 'ferment')}
VARIANTS = [{"case": c, "parts": ('krebs', 'glycolysis', 'ferment', 'link')} for c in PICTURE if c != 'krebs']
ANSWER = solve(**PARAMS)
