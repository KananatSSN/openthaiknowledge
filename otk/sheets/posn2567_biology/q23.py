"""Q23: rooting solutions hold auxin, not abscisic acid (ข is wrong)."""

PICTURE = {
    'rooted': 'rooting',
    'blocked': 'too_strong',
    'shoots': 'shooting',
    'control': 'plain',
}
# cutting: (auxin, cytokinin, roots, new shoots)
FACTS = {
    'plain': (0, 0, 3, 0),
    'rooting': (4, 0, 13, 0),
    'too_strong': (18, 0, 0, 0),
    'shooting': (1, 12, 0, 4),
}
WANTED = {
    'rooted': lambda f: f[2] > 10,
    'blocked': lambda f: f[0] > 10,
    'shoots': lambda f: f[3] > 0,
    'control': lambda f: f[0] + f[1] == 0,
}


def solve(case='rooted', parts=('plain', 'rooting', 'too_strong', 'shooting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rooted', parts=('plain', 'rooting', 'too_strong', 'shooting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rooted', "parts": ('plain', 'rooting', 'too_strong', 'shooting')}
VARIANTS = [{"case": c, "parts": ('too_strong', 'plain', 'shooting', 'rooting')} for c in PICTURE if c != 'rooted']
ANSWER = solve(**PARAMS)
