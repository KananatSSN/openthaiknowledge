"""Q4: alpha-ketoglutarate has five carbon atoms (ก)."""

PICTURE = {
    'five': 'ketoglutarate',
    'six': 'citrate',
    'joins': 'oxaloacetate',
    'plain': 'succinate',
}
# acid: (carbon atoms, carboxyl groups, C=O inside the chain, OH group)
FACTS = {
    'ketoglutarate': (5, 2, True, False),
    'succinate': (4, 2, False, False),
    'citrate': (6, 3, False, True),
    'oxaloacetate': (4, 2, True, False),
}
WANTED = {
    'five': lambda f: f[0] == 5,
    'six': lambda f: f[1] == 3,
    'joins': lambda f: f[0] == 4 and f[2],
    'plain': lambda f: f[0] == 4 and not f[2],
}


def solve(case='five', parts=('ketoglutarate', 'succinate', 'citrate', 'oxaloacetate')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='five', parts=('ketoglutarate', 'succinate', 'citrate', 'oxaloacetate')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'five', "parts": ('ketoglutarate', 'succinate', 'citrate', 'oxaloacetate')}
VARIANTS = [{"case": c, "parts": ('citrate', 'ketoglutarate', 'oxaloacetate', 'succinate')} for c in PICTURE if c != 'five']
ANSWER = solve(**PARAMS)
