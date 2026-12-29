"""Q74: curve A keeps most young alive: few offspring, long care (ก)."""

PICTURE = {
    'care': 'elephant',
    'steady': 'songbird',
    'many': 'oyster',
    'steps': 'moulting',
}
# animal: survivors of 1000 at a tenth, half and nine tenths of the longest life
FACTS = {
    'elephant': (970, 870, 190),
    'songbird': (631, 100, 16),
    'oyster': (60, 17, 11),
    'moulting': (960, 230, 14),
}
WANTED = {
    'care': lambda f: f[1] > 500,
    'steady': lambda f: 0.5 < f[0] / 1000 < 0.7,
    'many': lambda f: f[0] < 100,
    'steps': lambda f: f[0] > 900 and f[1] < 300,
}


def solve(case='care', parts=('elephant', 'songbird', 'oyster', 'moulting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='care', parts=('elephant', 'songbird', 'oyster', 'moulting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'care', "parts": ('elephant', 'songbird', 'oyster', 'moulting')}
VARIANTS = [{"case": c, "parts": ('oyster', 'elephant', 'moulting', 'songbird')} for c in PICTURE if c != 'care']
ANSWER = solve(**PARAMS)
