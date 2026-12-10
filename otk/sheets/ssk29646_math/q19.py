"""ข้อ 1.19 — (a + b)² − (a − b)² = 4ab = 160, so ab = 40; a² − ab = 24 gives a² = 64: 8 and 5.

The answer is (larger, smaller). ``check`` tries every pair."""

PARAMS = {'gap': 160, 'd': 24}
ANSWER = (8, 5)
VARIANTS = [{'gap': 96, 'd': 40}, {'gap': 120, 'd': 6}, {'gap': 192, 'd': 16}]


def solve(gap=160, d=24):
    import math
    ab = gap // 4
    a = math.isqrt(d + ab)
    assert a * a == d + ab and ab % a == 0
    return (a, ab // a)


def check(gap=160, d=24):
    for a in range(1, 200):
        for b in range(1, a + 1):
            if (a + b) ** 2 - (a - b) ** 2 == gap and a * a - a * b == d:
                return (a, b)
    return None
