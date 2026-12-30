"""Q26: the pulvinus at the base of the mimosa's leaf stalk makes a nastic movement (ค)."""

PICTURE = {
    'joint': 'joint',
    'lower': 'lower',
    'upper': 'upper',
    'leaflet': 'leaflet',
}
# part: what it is or does
FACTS = {
    'joint': 'swollen base that bends the leaf stalk',
    'lower': 'cells that lost water and went soft',
    'upper': 'cells still full of water',
    'leaflet': 'folded blades',
}
WANTED = {
    'joint': lambda f: "base" in f,
    'lower': lambda f: "lost" in f,
    'upper': lambda f: "full" in f,
    'leaflet': lambda f: "blades" in f,
}


def solve(case='joint', parts=('joint', 'lower', 'upper', 'leaflet')):
    return parts.index(PICTURE[case]) + 1


def check(case='joint', parts=('joint', 'lower', 'upper', 'leaflet')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Sort movements: a tropism follows the side of the signal, a nasty does not."""
    follows = {"pollen tube": True, "tendril": True, "mimosa": False, "flytrap": False}
    claims = {"ก": False,                                   # the pollen tube follows chemicals, not gravity
              "ข": not follows["tendril"], "ค": not follows["mimosa"], "ง": follows["flytrap"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'joint', "parts": ('joint', 'lower', 'upper', 'leaflet')}
VARIANTS = [{"case": c, "parts": ('upper', 'joint', 'leaflet', 'lower')} for c in PICTURE if c != 'joint']
ANSWER = solve(**PARAMS)
