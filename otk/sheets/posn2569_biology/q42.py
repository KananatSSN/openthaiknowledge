"""Q42: a multiple fruit comes from many flowers of one inflorescence whose ovaries join (ง), as in a pineapple.
ข describes an aggregate fruit and ก a simple one."""

PICTURE = {
    'multiple': 'multiple',
    'aggregate': 'aggregate',
    'simple': 'simple',
    'many simple': 'bunch',
}
# fruit: (flowers, pistils in each flower, joined into one?)
FACTS = {
    'simple': (1, 1, False),
    'aggregate': (1, 12, True),
    'multiple': (30, 1, True),
    'bunch': (30, 1, False),
}
WANTED = {
    'multiple': lambda f: f[0] > 1 and f[2],
    'aggregate': lambda f: f[0] == 1 and f[1] > 1,
    'simple': lambda f: f[0] == f[1] == 1,
    'many simple': lambda f: f[0] > 1 and not f[2],
}


def solve(case='multiple', parts=('simple', 'aggregate', 'multiple', 'bunch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='multiple', parts=('simple', 'aggregate', 'multiple', 'bunch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'multiple', "parts": ('simple', 'aggregate', 'multiple', 'bunch')}
VARIANTS = [{"case": c, "parts": ('multiple', 'simple', 'bunch', 'aggregate')} for c in PICTURE if c != 'multiple']
ANSWER = solve(**PARAMS)
