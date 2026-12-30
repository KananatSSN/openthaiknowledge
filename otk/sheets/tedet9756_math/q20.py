"""ข้อ 20 — 7(2a + 5) = k² needs 2a + 5 = 7m² with m = 3.

``check`` tries every a; d is the 6."""
PARAMS = {'d': 6}
ANSWER = 50
VARIANTS = [{'d': 4}]


def solve(d=6):
    w = d + 1                                    # w(2a + d − 1) = k²
    m = 1
    while (w * m * m - d + 1) % 2 or (w * m * m - d + 1) // 2 <= 1:
        m += 1
    return (w * m * m - d + 1) // 2 + w * m


def check(d=6):
    return min(a + k for a in range(2, 200) for k in range(2, 200) if (a + d) ** 2 - (a - 1) ** 2 == k * k)

