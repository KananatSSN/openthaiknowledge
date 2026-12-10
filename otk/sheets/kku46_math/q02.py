"""ข้อ 2 — f(x/2 − 1) = x + 2 gives f(t) = 2t + 4, so f(−1) = 2; f(g(x)) = 6x + 14 gives g(x) = 3x + 5 and g(2) = 11.

The answer is g(f(−1)). The kku23631_math solver (f(x/p + q) = ax + b) with this paper's numbers."""

from otk.sheets.kku23631_math.q03 import check, solve  # noqa: F401

PARAMS = {'inner': (2, -1), 'outer': (1, 2), 'fg': (6, 14), 'at': -1}
ANSWER = 11
VARIANTS = [{'fg': (4, 2)}, {'at': 3}, {'inner': (3, 1), 'outer': (2, 1)}]
