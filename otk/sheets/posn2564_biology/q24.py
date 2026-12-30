"""Q24: auxin gathers on the shaded side, not the side nearer the light (ง is the false claim)."""

PICTURE = {
    'bend': 'side',
    'none': 'cut',
    'blind': 'capped',
    'even': 'top',
}
# shoot: auxin on the (left, right) side; side light comes from the right
FACTS = {
    'side': (14, 4),
    'top': (9, 9),
    'capped': (8, 8),
    'cut': (0, 0),
}
WANTED = {
    'bend': lambda f: f[0] > f[1],
    'none': lambda f: sum(f) == 0,
    'blind': lambda f: f == (8, 8),
    'even': lambda f: f == (9, 9),
}


def solve(case='bend', parts=('side', 'top', 'capped', 'cut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bend', parts=('side', 'top', 'capped', 'cut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Side light: compare auxin on the shaded and the lit side."""
    shaded, lit = FACTS["side"]
    bends_to_light = shaded > lit                            # the shaded side grows longer
    claims = {"ก": bends_to_light, "ข": True, "ค": bends_to_light, "ง": lit > shaded}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'bend', "parts": ('side', 'top', 'capped', 'cut')}
VARIANTS = [{"case": c, "parts": ('capped', 'side', 'cut', 'top')} for c in PICTURE if c != 'bend']
ANSWER = solve(**PARAMS)
