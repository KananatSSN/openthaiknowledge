"""ข้อ 6 — grandma is 5A + 5: (5A + 5)² = 25A² + 50A + 25.

The answer is the coefficients (A², A, 1). The kku30593_math solver for (kx − c)² with k = 5, c = −5."""

from otk.sheets.kku30593_math.q04 import check, solve  # noqa: F401

PARAMS = {'k': 5, 'less': -5}
ANSWER = (25, 50, 25)
VARIANTS = [{'less': 3}, {'k': 3}, {'k': 2, 'less': -1}]
