"""ข้อ 16 — on the grid A(2, 5), B(5, 0), O(6, 5), Q(9, 0): OQ has the same direction (3, −5) as AB, so OQ is parallel to AB (option 2).

The points are grid positions read from the figure. The answer is the name of the segment from a candidate point to Q that is parallel to AB. ``check`` compares slopes as fractions."""

from fractions import Fraction

PARAMS = {'A': (2, 5), 'B': (5, 0), 'Q': (9, 0), 'cands': {'P': (9, 5), 'O': (6, 5), 'N': (5, 5), 'M': (0, 2)}}
ANSWER = "OQ"
VARIANTS = [{'A': (1, 5)}, {'B': (6, 0)}, {'A': (3, 5), 'B': (6, 0)}]


def solve(A=(2, 5), B=(5, 0), Q=(9, 0), cands={'P': (9, 5), 'O': (6, 5), 'N': (5, 5), 'M': (0, 2)}):
    dx, dy = B[0] - A[0], B[1] - A[1]
    hits = [k + 'Q' for k, (x, y) in cands.items() if dx * (Q[1] - y) - dy * (Q[0] - x) == 0]
    return hits[0] if len(hits) == 1 else None


def check(A=(2, 5), B=(5, 0), Q=(9, 0), cands={'P': (9, 5), 'O': (6, 5), 'N': (5, 5), 'M': (0, 2)}):
    s = Fraction(B[1] - A[1], B[0] - A[0])
    hits = [k + "Q" for k, (x, y) in cands.items() if x != Q[0] and Fraction(Q[1] - y, Q[0] - x) == s]
    return hits[0] if len(hits) == 1 else None
