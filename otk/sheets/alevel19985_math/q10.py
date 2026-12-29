"""ข้อ 10 — The angles are 30°, 45° and 105°, whose sines are as √2 : 2 : √3 + 1.

The answer is scaled so that the middle side is 2. ``check`` drops a height in the triangle."""
import math

PARAMS = {'parts': (2, 3, 7)}
ANSWER = (math.sqrt(2), 2, math.sqrt(3) + 1)
VARIANTS = [{'parts': (1, 2, 3)}, {'parts': (3, 4, 5)}, {'parts': (1, 1, 2)}]


def solve(parts=(2, 3, 7)):
    s = [math.sin(math.pi * p / sum(parts)) for p in parts]
    return tuple(2 * v / s[1] for v in s)


def check(parts=(2, 3, 7)):
    A, B, _ = (math.pi * p / sum(parts) for p in parts)
    c = math.cos(A) / math.sin(A) + math.cos(B) / math.sin(B)  # height 1 from C onto AB
    a, b = 1 / math.sin(B), 1 / math.sin(A)
    return (2 * a / b, 2, 2 * c / b)
