"""ข้อ 6 — z + w = 3 − i and z − w = 1 − 5i give z = 2 − 3i and w = 1 + 2i, whose product is 8 + i.

The answer is the product. The kku23631_math solver with this paper's numbers."""

from otk.sheets.kku23631_math.q07 import check, solve  # noqa: F401

PARAMS = {'s': (3, -1), 'd': (1, -5)}
ANSWER = complex(8, 1)
VARIANTS = [{'s': (2, 0)}, {'d': (0, 2)}, {'s': (6, -2), 'd': (2, 2)}]
