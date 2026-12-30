"""Q82: Lucy walked on two legs, so ข is false."""

PICTURE = {
    'lucy': 'lucy',
    'chimp': 'chimp',
    'modern': 'modern',
    'erectus': 'erectus',
}
# skull: (brain in cubic centimetres, spine joins underneath)
FACTS = {
    'chimp': (390, False),
    'lucy': (430, True),
    'erectus': (950, True),
    'modern': (1350, True),
}
WANTED = {
    'lucy': lambda f: f[1] and f[0] < 600,
    'chimp': lambda f: not f[1],
    'modern': lambda f: f[0] > 1200,
    'erectus': lambda f: 700 < f[0] < 1100,
}


def solve(case='lucy', parts=('chimp', 'lucy', 'erectus', 'modern')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lucy', parts=('chimp', 'lucy', 'erectus', 'modern')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about the fossil called Lucy."""
    brain, upright = FACTS["lucy"]
    claims = {"ก": True, "ข": not upright, "ค": upright and brain < 1.5 * FACTS["chimp"][0], "ง": True}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'lucy', "parts": ('chimp', 'lucy', 'erectus', 'modern')}
VARIANTS = [{"case": c, "parts": ('erectus', 'chimp', 'modern', 'lucy')} for c in PICTURE if c != 'lucy']
ANSWER = solve(**PARAMS)
