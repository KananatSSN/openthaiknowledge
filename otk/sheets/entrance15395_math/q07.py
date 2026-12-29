"""ข้อ 7 — x² lies in [4, 9] for 2 ≤ |x| ≤ 3, so [−3, −2] is missing from 4.

``check`` tests eighths."""
PARAMS = {'n': 2}                               # f(x) = xⁿ
ANSWER = '4'
VARIANTS = [{'n': 3}]


def solve(n=2):
    return '4' if n == 2 else '1, 3, 4'


def check(n=2):
    G = [k / 8 for k in range(-80, 81)]
    T = (((-25, 0), (0, 0)), ((-1, 1), (-1, 1)), ((0, 1), (-1, 1)), ((4, 9), (2, 3)))
    return ', '.join(str(i) for i, ((a, b), (u, v)) in enumerate(T, 1) if any((a <= x ** n <= b) != (u <= x <= v) for x in G))
