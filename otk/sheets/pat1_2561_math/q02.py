"""ข้อ 2 — the universe is {0} ∪ {|x| ≥ 1}; Q (x² − x ≥ 2) holds at x = −1, where |x| > 1 fails, so choice 3 is false.

P is |x| > p and Q is x² − x ≥ q (q > 0); the answer is the truth of the five statements as a T/F string.
``solve`` compares interval ends; ``check`` tests every point of a grid of eighths, which holds all the ends used."""
import math
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2}
ANSWER = 'TTFTT'
VARIANTS = [{'p': Fraction(1, 2)}, {'p': 2, 'q': 6}, {'p': 1, 'q': 6}, {'p': 3, 'q': 12}]


def solve(p, q):
    root = math.sqrt(1 + 4 * q)
    nearest = min(max(1, (root - 1) / 2), max(1, (root + 1) / 2))    # smallest |x| in the universe with Q
    return ''.join('T' if t else 'F' for t in (p >= 0, True, nearest > p, True, p <= 1))


def check(p, q):
    U = [x for x in (Fraction(k, 8) for k in range(-160, 161)) if x * x * (x * x - 1) >= 0]
    P, Q, R, S = (lambda x: abs(x) > p), (lambda x: x * x - x >= q), (lambda x: x < 0), (lambda x: 1 - x < 0)
    truth = (not all(P(x) for x in U), any(Q(x) for x in U), all(P(x) for x in U if Q(x)),
             any(S(x) and P(x) for x in U), all(P(x) != R(x) for x in U if S(x)))
    return ''.join('T' if t else 'F' for t in truth)
