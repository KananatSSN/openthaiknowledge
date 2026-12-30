"""ข้อ 8 — 90 · 7 = 630.

``check`` writes the numbers; m is the 63."""
PARAMS = {'m': 63}
ANSWER = 92
VARIANTS = [{'m': 45}]


def solve(m=63):
    return max(10 * a + b for a in range(1, 10) for b in range(10) if 90 * (a - b) % m == 0 and 90 * (a - b) % 36)


def check(m=63):
    for n in range(99, 9, -1):
        a, b = str(n)
        d = abs(int('3' + a + b + '3') - int('3' + b + a + '3'))
        if d % m == 0 and d % 36 != 0:
            return n

