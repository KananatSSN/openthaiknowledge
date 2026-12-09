"""ข้อ 7 — grandpa is 6A − 5: (6A − 5)² = 36A² − 60A + 25.

The answer is the coefficients (A², A, 1). The kku30593_math solver for (kx − c)² with k = 6, c = 5."""

from otk.sheets.kku30593_math.q04 import check, solve  # noqa: F401

PARAMS = {'k': 6, 'less': 5}
ANSWER = (36, -60, 25)
VARIANTS = [{'less': 3}, {'k': 3}, {'k': 2, 'less': 1}]
