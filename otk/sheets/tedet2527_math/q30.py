"""ข้อ 30 — The digits are 2, 4, 5 and 8: 85 + 24.

``check`` finds the digits by conditions on them; g is the 5 of 5,000."""
from itertools import combinations, permutations

PARAMS = {'g': 5}
ANSWER = 109
VARIANTS = [{'g': 4}]


def solve(g=5):
    ok = set()
    for s in combinations('123456789', 4):
        n = sorted(int(''.join(p)) for p in permutations(s))
        if n[1] % 5 == 0 and n[-3] % 2 == 0 and n[-3] % 8 and 1000 * g < n[19] - n[1] < 1000 * (g + 1):
            ok.add(n[-2] // 100 + n[-2] % 100)
    return ok.pop() if len(ok) == 1 else None


def check(g=5):
    # p < q < r < s: the second smallest is p q s r, so r = 5; the third largest is s q r p
    ok = set()
    for p in range(1, 5):
        for q in range(p + 1, 5):
            for s in range(6, 10):
                third = 1000 * s + 100 * q + 50 + p
                gap = (1000 * s + 100 * p + 50 + q) - (1000 * p + 100 * q + 10 * s + 5)
                if p % 2 == 0 and third % 8 and 1000 * g < gap < 1000 * (g + 1):
                    ok.add(10 * s + 5 + 10 * p + q)
    return ok.pop() if len(ok) == 1 else None
