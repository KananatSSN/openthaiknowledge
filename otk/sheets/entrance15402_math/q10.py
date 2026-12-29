"""ข้อ 10 — 0 is not odd and 4/0 has no value, so A is false. B holds at x = 1. Q(−1) is true (−4 is even) but not every x is odd: C is false.

``check`` works through the universe."""
PARAMS = {'U': (-2, -1, 0, 1, 2)}
ANSWER = '4'
VARIANTS = [{'U': (-2, -1, 1, 2)}, {'U': (-1, 1)}]


def solve(U=(-2, -1, 0, 1, 2)):
    a, c = 0 not in U, all(x % 2 for x in U)
    return {(False, False): '4', (True, True): 'ทุกประพจน์จริง', (True, False): '1'}[a, c]


def check(U=(-2, -1, 0, 1, 2)):
    def p(x):
        return x % 2 == 1

    def q(x):
        return x != 0 and (4 / x) % 2 == 0
    a = all(p(x) or q(x) for x in U)
    b = any(not p(x) or q(x) for x in U)
    c = all(not q(-1) or p(x) for x in U)
    if a and b and c:
        return 'ทุกประพจน์จริง'
    t = ((a, b, c) == (True, True, False), (a, b, c) == (False, False, True), (a, b, c) == (True, False, True),
         (a, b, c) == (False, True, False), (a, b, c) == (True, False, False))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
