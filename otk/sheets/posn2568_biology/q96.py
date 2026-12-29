"""Q96: the same number dies each year, the straight line the paper calls Type II (ข)."""

PICTURE = {
    'steady': 'paper',
    'old': 'late',
    'young': 'early',
    'half': 'halving',
}
# table: animals of 100 alive at ages 0 to 5
FACTS = {
    'paper': (100, 80, 60, 40, 20, 0),
    'late': (100, 98, 95, 88, 60, 0),
    'early': (100, 22, 14, 9, 5, 0),
    'halving': (100, 50, 25, 12, 6, 3),
}
WANTED = {
    'steady': lambda f: len({x - y for x, y in zip(f, f[1:])}) == 1,
    'old': lambda f: f[3] > 80,
    'young': lambda f: f[1] < 30,
    'half': lambda f: all(abs(2 * y - x) <= 1 for x, y in zip(f, f[1:])),
}


def solve(case='steady', parts=('paper', 'late', 'early', 'halving')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='steady', parts=('paper', 'late', 'early', 'halving')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'steady', "parts": ('paper', 'late', 'early', 'halving')}
VARIANTS = [{"case": c, "parts": ('early', 'paper', 'halving', 'late')} for c in PICTURE if c != 'steady']
ANSWER = solve(**PARAMS)
