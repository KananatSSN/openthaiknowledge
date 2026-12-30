"""Q32: a thinner axon carries signals more slowly, not faster (ค is false)."""

PICTURE = {
    'thick_wrapped': 'thick_wrapped',
    'thin_bare': 'thin_bare',
    'thin_wrapped': 'thin_wrapped',
    'thick_bare': 'thick_bare',
}
# axon: (width in micrometres, wrapped in myelin)
FACTS = {
    'thin_bare': (1, False),
    'thick_bare': (16, False),
    'thin_wrapped': (2, True),
    'thick_wrapped': (8, True),
}
WANTED = {
    'thick_wrapped': lambda f: speed(*f) == max(speed(*g) for g in FACTS.values()),
    'thin_bare': lambda f: speed(*f) == min(speed(*g) for g in FACTS.values()),
    'thin_wrapped': lambda f: f[1] and f[0] < 5,
    'thick_bare': lambda f: not f[1] and f[0] > 5,
}


def solve(case='thick_wrapped', parts=('thin_bare', 'thick_bare', 'thin_wrapped', 'thick_wrapped')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='thick_wrapped', parts=('thin_bare', 'thick_bare', 'thin_wrapped', 'thick_wrapped')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def speed(width, wrapped):
    """Metres each second: with the width when wrapped, with its square root when bare."""
    return 6 * width if wrapped else 1.8 * width ** 0.5


def paper():
    """Test the claims about speed."""
    claims = {"ก": True, "ข": speed(8, True) > speed(2, True), "ค": speed(1, False) > speed(16, False), "ง": speed(2, True) > speed(16, False)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'thick_wrapped', "parts": ('thin_bare', 'thick_bare', 'thin_wrapped', 'thick_wrapped')}
VARIANTS = [{"case": c, "parts": ('thin_wrapped', 'thin_bare', 'thick_wrapped', 'thick_bare')} for c in PICTURE if c != 'thick_wrapped']
ANSWER = solve(**PARAMS)
