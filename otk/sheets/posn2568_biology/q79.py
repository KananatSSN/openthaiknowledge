"""Q79: LH receptors are on the interstitial cells between tubules, not on cells of the tubule wall (ง is wrong)."""

PICTURE = {
    'lh': 'leydig',
    'nurse': 'sertoli',
    'halve': 'spermatocyte',
    'tail': 'sperm',
}
# cell: (place, hormone it answers to)
FACTS = {
    'sperm': ('lumen', 'none'),
    'spermatocyte': ('wall', 'none'),
    'sertoli': ('wall', 'FSH'),
    'leydig': ('between tubules', 'LH'),
}
WANTED = {
    'lh': lambda f: f[1] == "LH",
    'nurse': lambda f: f[1] == "FSH",
    'halve': lambda f: f == ("wall", "none"),
    'tail': lambda f: f[0] == "lumen",
}


def solve(case='lh', parts=('sperm', 'spermatocyte', 'sertoli', 'leydig')):
    return parts.index(PICTURE[case]) + 1


def check(case='lh', parts=('sperm', 'spermatocyte', 'sertoli', 'leydig')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'lh', "parts": ('sperm', 'spermatocyte', 'sertoli', 'leydig')}
VARIANTS = [{"case": c, "parts": ('sertoli', 'sperm', 'leydig', 'spermatocyte')} for c in PICTURE if c != 'lh']
ANSWER = solve(**PARAMS)
