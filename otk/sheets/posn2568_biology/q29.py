"""Q29: PCR shows foreign DNA mixed into a product (ง); identical twins, hormone-treated fish and tissue-culture clones have the same DNA."""

PICTURE = {
    'foreign': 'mixed',
    'clone': 'same',
    'child': 'parent',
    'none': 'stranger',
}
# pair of samples: (bands of sample 1 also in sample 2, bands in sample 2)
FACTS = {
    'same': (6, 6),
    'parent': (3, 6),
    'stranger': (0, 6),
    'mixed': (6, 12),
}
WANTED = {
    'foreign': lambda f: f[1] > 6,
    'clone': lambda f: f == (6, 6),
    'child': lambda f: f[0] == 3,
    'none': lambda f: f[0] == 0,
}


def solve(case='foreign', parts=('same', 'parent', 'stranger', 'mixed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='foreign', parts=('same', 'parent', 'stranger', 'mixed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'foreign', "parts": ('same', 'parent', 'stranger', 'mixed')}
VARIANTS = [{"case": c, "parts": ('stranger', 'same', 'mixed', 'parent')} for c in PICTURE if c != 'foreign']
ANSWER = solve(**PARAMS)
