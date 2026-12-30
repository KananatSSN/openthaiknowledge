"""Q20: deep vessels at high pressure are arteries, where blood runs fast (ค)."""

PICTURE = {
    'speed': 'speed',
    'pressure': 'pressure',
    'area': 'area',
    'volume': 'volume',
}
# measured: aorta, arteries, arterioles, capillaries, venules, veins, great veins
FACTS = {
    'pressure': (100, 92, 58, 27, 14, 8, 3),
    'speed': (100, 72, 24, 3, 12, 38, 56),
    'area': (2, 5, 22, 100, 70, 16, 4),
    'volume': (12, 24, 9, 18, 40, 100, 30),
}
WANTED = {
    'speed': lambda f: min(f) == f[3],
    'pressure': lambda f: list(f) == sorted(f, reverse=True),
    'area': lambda f: max(f) == f[3],
    'volume': lambda f: max(f) == f[5],
}


def solve(case='speed', parts=('pressure', 'speed', 'area', 'volume')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='speed', parts=('pressure', 'speed', 'area', 'volume')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """High pressure means the arteries; see what else is high there."""
    artery = max(range(1, 7), key=lambda k: FACTS["pressure"][k])
    top = lambda name: max(range(1, 7), key=lambda k: FACTS[name][k]) == artery
    claims = {"ก": artery > 3, "ข": top("volume"), "ค": top("speed"), "ง": top("area")}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'speed', "parts": ('pressure', 'speed', 'area', 'volume')}
VARIANTS = [{"case": c, "parts": ('area', 'pressure', 'volume', 'speed')} for c in PICTURE if c != 'speed']
ANSWER = solve(**PARAMS)
