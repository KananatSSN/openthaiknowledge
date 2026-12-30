"""Q21: on a second meeting memory cells soon become plasma cells that make antibody (ง)."""

PICTURE = {
    'memory': 'second',
    'primary': 'first',
    'lag': 'wait',
    'rest': 'between',
}
# place on the curve: (day, antibody level); the germ comes on days 0 and 40
FACTS = {
    'wait': (4, 2),
    'first': (14, 22),
    'between': (36, 6),
    'second': (48, 90),
}
WANTED = {
    'memory': lambda f: f[1] == max(v for _, v in FACTS.values()),
    'primary': lambda f: f[0] < 40 and f[1] == max(v for d, v in FACTS.values() if d < 40),
    'lag': lambda f: f[1] == min(v for _, v in FACTS.values()),
    'rest': lambda f: 30 < f[0] < 40,
}


def solve(case='memory', parts=('wait', 'first', 'between', 'second')):
    return parts.index(PICTURE[case]) + 1


def check(case='memory', parts=('wait', 'first', 'between', 'second')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the four claims on antibodies."""
    organ, place, sites = "bone marrow", "outside cells", 2
    faster = FACTS["second"][0] - 40 < FACTS["first"][0] and FACTS["second"][1] > FACTS["first"][1]
    claims = {"ก": organ == "thymus", "ข": place == "inside cells", "ค": sites == 1, "ง": faster}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'memory', "parts": ('wait', 'first', 'between', 'second')}
VARIANTS = [{"case": c, "parts": ('between', 'wait', 'second', 'first')} for c in PICTURE if c != 'memory']
ANSWER = solve(**PARAMS)
