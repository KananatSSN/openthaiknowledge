"""ข้อ 48 — near 1 on the right 1/(x − 1) has no bound; at 2 both sides are 1.

``check`` compares values close to both points."""
PARAMS = {'c': 3}                               # h(x) = c − x for x > 2
ANSWER = '1'
VARIANTS = [{'c': 4}]


def solve(c=3):
    return '1' if c - 2 == 1 else '2'


def check(c=3):
    def h(x):
        return 0 if x <= 1 else 1 / (x - 1) if x <= 2 else c - x
    ok = tuple(max(abs(h(p + 1e-7) - h(p)), abs(h(p - 1e-7) - h(p))) < 1e-3 for p in (1, 2))
    return {(False, True): '1', (False, False): '2', (True, True): '3', (True, False): '4'}[ok]
