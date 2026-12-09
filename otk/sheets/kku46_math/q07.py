"""ข้อ 7 — a = 6³⁶ = 216¹², b = 4⁴⁸ = 256¹², c = 15²⁴ = 225¹²: a < c < b.

The answer is the order, smallest first (A = a, B = b, C = c). The kku23631_math solver with this paper's numbers."""

from otk.sheets.kku23631_math.q08 import check, solve  # noqa: F401

PARAMS = {'A': (6, 36), 'B': (4, 48), 'C': (15, 24)}
ANSWER = "ACB"
VARIANTS = [{'A': (2, 90)}, {'C': (13, 30)}, {'B': (2, 100)}]
