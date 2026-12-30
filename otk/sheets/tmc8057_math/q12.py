"""ข้อ 12 — 2 · 2²⁰ = 2²¹, 0 = 0²⁰, 2²⁰⁺²⁰ = 2⁴⁰ and 1 = 20⁰: all four hold.

``check`` evaluates the numbers; e is the exponent on the right side of (1)."""
PARAMS = {'e': 21}
ANSWER = 4
VARIANTS = [{'e': 40}]


def solve(e=21):
    return 3 + (e == 21)


def check(e=21):
    a = 1048576
    zero = 1
    for _ in range(20):
        zero *= 0
    return sum((a + a == 2 ** e, a - a == zero, a * a == 2 ** 40, a // a == 20 ** 0))
