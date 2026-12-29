"""ข้อ 12 — 7²⁵⁴⁶ ends in 9 and 5²⁰⁰³ ends in 25: 2 · 9 + 2 = 20.

``check`` multiplies out modulo 100."""
PARAMS = {'e': 2546}
ANSWER = 20
VARIANTS = [{'e': 2545}]


def solve(e=2546):
    return 2 * (1, 7, 9, 3)[e % 4] + 2


def check(e=2546):
    a = b = 1
    for _ in range(e):
        a = a * 7 % 10
    for _ in range(2003):
        b = b * 5 % 100
    return 2 * a + b // 10
