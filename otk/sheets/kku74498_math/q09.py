"""ข้อ 9 — f(x) = 6x³ + 9x²: f′(x) = 18x² + 18x.

The answer is f′'s coefficients (x², x, 1). The kku30593_math solver with a = 6, b = 9."""

from otk.sheets.kku30593_math.q31 import check, solve  # noqa: F401

PARAMS = {'a': 6, 'b': 9}
ANSWER = (18, 18, 0)
VARIANTS = [{'a': 2}, {'b': -3}, {'a': 1, 'b': 1}]
