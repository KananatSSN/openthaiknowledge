"""Q50: copying DNA in a tube uses a polymerase that stands heat (ข)."""

PICTURE = {
    'spring': 'spring',
    'human': 'human',
    'polar': 'polar',
    'compost': 'compost',
}
# enzyme: the warmth at which it works best, in degrees Celsius
FACTS = {
    'polar': 12,
    'human': 37,
    'compost': 55,
    'spring': 72,
}
WANTED = {
    'spring': lambda f: f > 70,
    'human': lambda f: 35 < f < 40,
    'polar': lambda f: f < 20,
    'compost': lambda f: 50 < f < 60,
}


def solve(case='spring', parts=('polar', 'human', 'compost', 'spring')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='spring', parts=('polar', 'human', 'compost', 'spring')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """One round heats to about 95, cools to 55 and builds at 72 degrees."""
    build_at = 72
    fit = min(FACTS, key=lambda name: abs(FACTS[name] - build_at))
    options = {"ก": "ligase", "ข": "polymerase from a hot spring", "ค": "phosphatase", "ง": "cutting enzyme"}
    return [mark for mark, enzyme in options.items() if "polymerase" in enzyme and fit in enzyme]


PARAMS = {"case": 'spring', "parts": ('polar', 'human', 'compost', 'spring')}
VARIANTS = [{"case": c, "parts": ('compost', 'polar', 'spring', 'human')} for c in PICTURE if c != 'spring']
ANSWER = solve(**PARAMS)
