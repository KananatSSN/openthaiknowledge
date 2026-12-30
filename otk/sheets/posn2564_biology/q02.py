"""Q2: lactate dehydrogenase makes NAD+ again, so glycolysis and its ATP go on (ง)."""

PICTURE = {
    'enzyme': 'lactate',
    'stuck': 'cytosol',
    'poison': 'blocked',
    'whole': 'mitochondria',
}
# tube at the end: (glucose, pyruvate, lactate), where 1 is the glucose put in
FACTS = {
    'cytosol': (0.6, 0.8, 0.0),
    'lactate': (0.0, 0.05, 1.95),
    'blocked': (1.0, 0.0, 0.0),
    'mitochondria': (0.0, 0.0, 0.0),
}
WANTED = {
    'enzyme': lambda f: f[2] > 1,
    'stuck': lambda f: f[0] > 0 and f[1] > 0.5,
    'poison': lambda f: f[0] == 1,
    'whole': lambda f: sum(f) == 0,
}


def solve(case='enzyme', parts=('cytosol', 'lactate', 'blocked', 'mitochondria')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='enzyme', parts=('cytosol', 'lactate', 'blocked', 'mitochondria')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Run glycolysis with a small stock of NAD+ and count the ATP under each option."""
    def run(glucose=20, nad=6, adp=99, regenerate=False):
        atp = 0
        while glucose and nad >= 2 and adp >= 2:
            glucose, nad, adp, atp = glucose - 1, nad - (0 if regenerate else 2), adp - 2, atp + 2
        return glucose, atp
    left, atp = run()
    claims = {"ก": run(adp=999)[0] == 0, "ข": False, "ค": atp == 0, "ง": run(regenerate=True)[1] > atp}     # NADH is a product
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'enzyme', "parts": ('cytosol', 'lactate', 'blocked', 'mitochondria')}
VARIANTS = [{"case": c, "parts": ('blocked', 'cytosol', 'mitochondria', 'lactate')} for c in PICTURE if c != 'enzyme']
ANSWER = solve(**PARAMS)
