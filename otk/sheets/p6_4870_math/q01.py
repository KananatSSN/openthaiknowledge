"""ข้อ 1 — the 12 × 18 sheet is 216 cm² and the right triangle with legs 12 is 72 cm², so 144 cm² is cut off (option 4).

The answer is the waste for a w × l sheet and legs a, b. ``check`` counts unit squares under the hypotenuse."""

from fractions import Fraction

PARAMS = {'w': 12, 'ln': 18, 'a': 12, 'b': 12}
ANSWER = 144
VARIANTS = [{'ln': 20}, {'a': 10, 'b': 8}, {'w': 9, 'ln': 16, 'a': 9, 'b': 14}]
TOL = 1e-2


def solve(w=12, ln=18, a=12, b=12):
    v = w * ln - Fraction(a * b, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(w=12, ln=18, a=12, b=12):
    N = 400
    inside = 0
    for i in range(N):
        for j in range(N):
            x, y = (i + 0.5) / N * a, (j + 0.5) / N * b
            inside += x / a + y / b < 1
    return w * ln - inside * (a * b) / (N * N)
