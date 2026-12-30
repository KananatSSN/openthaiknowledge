"""ข้อ 4 — 1, 2, 2 is the smallest triangle that is not equilateral: 5. The printed key gives 7.

``check`` goes up with the perimeter; low is the smallest side allowed."""
PARAMS = {'low': 1}
ANSWER = 5
VARIANTS = [{'low': 2}]


def solve(low=1):
    return min(2 * low + low + 1 if 2 * low > low + 1 else 99, low + 2 * (low + 1))


def check(low=1):
    p = 3 * low
    while True:
        for a in range(low, p):
            for b in range(a, p - a):
                c = p - a - b
                if c >= b and a + b > c and not a == b == c:
                    return p
        p += 1

