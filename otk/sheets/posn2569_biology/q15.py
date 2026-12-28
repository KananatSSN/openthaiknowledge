"""Q15: which acid of the Krebs cycle is the direct substrate of an oxidative decarboxylation?
alpha-Ketoglutaric acid (ข), 5 carbons to 4. Pyruvic acid is too, but outside the cycle."""

PICTURE = {
    'in the cycle': 'ketoglutarate',
    'before the cycle': 'pyruvate',
    'takes acetyl CoA': 'oxaloacetate',
    'gives FADH2': 'succinate',
}
# acid: (carbons, carbons of its product, in the cycle?, what the step makes)
FACTS = {
    'pyruvate': (3, 2, False, 'NADH'),
    'ketoglutarate': (5, 4, True, 'NADH'),
    'succinate': (4, 4, True, 'FADH2'),
    'oxaloacetate': (4, 6, True, None),
}
WANTED = {
    'in the cycle': lambda f: f[1] < f[0] and f[2],
    'before the cycle': lambda f: f[1] < f[0] and not f[2],
    'takes acetyl CoA': lambda f: f[1] == f[0] + 2,
    'gives FADH2': lambda f: f[3] == "FADH2",
}


def solve(case='in the cycle', parts=('pyruvate', 'ketoglutarate', 'succinate', 'oxaloacetate')):
    return parts.index(PICTURE[case]) + 1


def check(case='in the cycle', parts=('pyruvate', 'ketoglutarate', 'succinate', 'oxaloacetate')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'in the cycle', "parts": ('pyruvate', 'ketoglutarate', 'succinate', 'oxaloacetate')}
VARIANTS = [{"case": c, "parts": ('succinate', 'pyruvate', 'oxaloacetate', 'ketoglutarate')} for c in PICTURE if c != 'in the cycle']
ANSWER = solve(**PARAMS)
