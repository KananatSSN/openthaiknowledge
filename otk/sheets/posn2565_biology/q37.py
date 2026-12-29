"""Q37: the fovea holds cones alone (ก)."""

PICTURE = {
    'sharp': 'fovea',
    'blind': 'blind',
    'dim': 'edge',
    'mixed': 'near',
}
# patch: (cones, rods)
FACTS = {
    'fovea': (9, 0),
    'blind': (0, 0),
    'near': (4, 5),
    'edge': (1, 8),
}
WANTED = {
    'sharp': lambda f: f[0] and not f[1],
    'blind': lambda f: f == (0, 0),
    'dim': lambda f: f[1] > 2 * f[0] > 0,
    'mixed': lambda f: f[0] and f[0] <= f[1] <= 2 * f[0],
}


def solve(case='sharp', parts=('fovea', 'blind', 'near', 'edge')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sharp', parts=('fovea', 'blind', 'near', 'edge')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Check the four claims against the patches."""
    claims = {"ก": FACTS["fovea"][1] == 0 < FACTS["fovea"][0], "ข": FACTS["blind"][1] > 0,
              "ค": FACTS["fovea"] == (0, 0), "ง": False}   # rods, not cones, serve in dim light
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'sharp', "parts": ('fovea', 'blind', 'near', 'edge')}
VARIANTS = [{"case": c, "parts": ('near', 'fovea', 'edge', 'blind')} for c in PICTURE if c != 'sharp']
ANSWER = solve(**PARAMS)
