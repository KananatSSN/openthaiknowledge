"""ข้อ 2 — 1: y = x always works, so it is true, not false. 2: 3ˣ > x > log₃ x, so it is false. 3: the opposite of P ∧ (xy < 0) is
(xy < 0) ⇒ ∼P: right. 4: the opposite of an implication keeps x > 0, so it is wrong.

``said`` are the truth values that choices 1 and 2 give. The answer lists the right choices. ``check`` tests sample numbers."""
import math

PARAMS = {'said': (False, True)}
ANSWER = (3,)
VARIANTS = [{'said': (True, True)}, {'said': (False, False)}, {'said': (True, False)}]


def solve(said):
    right = (said[0] is True, said[1] is False, True, False)
    return tuple(i for i, r in enumerate(right, 1) if r)


def check(said):
    U = (-1, 0, 1)
    first = all(any(x * x + x == y * y + y for y in U) for x in U)
    xs = [k / 100 for k in range(1, 2000)]
    second = any((3 ** x - math.log(x, 3)) * (3 ** z - math.log(z, 3)) <= 0 for x, z in zip(xs, xs[1:]))
    R = (-2, -0.5, 0, 0.5, 2)
    third = all((not (x > 0 and y <= 0 and x * y < 0)) == (not x * y < 0 or (x <= 0 or y > 0)) for x in R for y in R)
    fourth = all((not (x <= 0 or x ** 3 >= x * x)) == (x <= 0 and x ** 3 < x) for x in range(-5, 6))
    return tuple(i for i, r in enumerate((first == said[0], second == said[1], third, fourth), 1) if r)
