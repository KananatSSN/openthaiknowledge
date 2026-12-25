"""ข้อ 4 — 1∗2 = 3/2 − ½ = 1 = 2²∗1 (rule 3), and 4∗1 = 1∗1 + 1, so 1∗1 = 0.

``v`` and ``step`` are the 3/2 and ½. ``check`` uses an operation built from log₂ that obeys the three rules."""
from fractions import Fraction

PARAMS = {'v': Fraction(3, 2), 'step': Fraction(1, 2)}
ANSWER = 0
VARIANTS = [{'v': 5}, {'step': 1}, {'v': 0, 'step': Fraction(1, 3)}]


def solve(v, step):
    one_two = v - step                                    # 2∗2 = 1∗2 + step
    return one_two - 2 * step                             # 4∗1 = 1∗1 + 2·step


def check(v, step):
    # on powers of 2, 2^i ∗ 2^j = step·i + p·j + q; rule 3 fixes p and rule 1 fixes q
    N = range(-4, 5)
    p = next(p for p in (k * step / 2 for k in range(-20, 21))
             if all(step * 2 * i + p * j == step * 2 * j + p * i for i in N for j in N))
    q = v - step - p
    star = lambda i, j: step * i + p * j + q
    assert star(1, 1) == v and all(star(i + 1, j) == star(i, j) + step for i in N for j in N)
    return star(0, 0)
